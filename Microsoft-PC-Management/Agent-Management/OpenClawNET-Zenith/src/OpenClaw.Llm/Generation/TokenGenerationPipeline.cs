using System.Diagnostics;
using System.Runtime.CompilerServices;
using OpenClaw.Llm.Abstractions;

namespace OpenClaw.Llm.Generation;

public sealed class TokenGenerationPipeline
{
    private readonly ILanguageModelBackend _backend;
    private readonly ITokenizer _tokenizer;

    public TokenGenerationPipeline(ILanguageModelBackend backend, ITokenizer tokenizer)
        => (_backend, _tokenizer) = (backend, tokenizer);

    public async IAsyncEnumerable<GeneratedToken> GenerateAsync(
        string prompt,
        GenerationOptions options,
        [EnumeratorCancellation] CancellationToken cancellationToken = default)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(prompt);
        options.Validate();
        var context = new List<long>(_tokenizer.Encode(prompt));
        if (context.Count == 0) throw new InvalidOperationException("O tokenizer nao produziu tokens.");

        var sampler = new TopKSampler(options.Seed);
        var timer = Stopwatch.StartNew();
        for (int index = 0; index < options.MaxNewTokens; index++)
        {
            cancellationToken.ThrowIfCancellationRequested();
            ModelStep step = await _backend.ForwardAsync(context.ToArray(), cancellationToken).ConfigureAwait(false);
            int token = sampler.Sample(step.LastTokenLogits, options.Temperature, options.TopK);
            context.Add(token);
            yield return new GeneratedToken(token, _tokenizer.DecodeToken(token), index, timer.Elapsed);
            if (_tokenizer.EndOfSequenceTokenId == token) yield break;
        }
    }
}
