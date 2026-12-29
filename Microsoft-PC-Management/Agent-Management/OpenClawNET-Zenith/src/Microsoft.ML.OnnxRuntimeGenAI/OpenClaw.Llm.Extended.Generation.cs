using System.Diagnostics;
using Microsoft.ML.OnnxRuntimeGenAI;
using OpenClaw.Llm.Extended.Generation;

namespace OpenClaw.Llm.Onnx;

public sealed class OnnxGenAiKvCacheGenerator : IKvCachedTextGenerator
{
    private readonly Model _model;
    private readonly Tokenizer _tokenizer;
    private bool _disposed;
    public GenerationMetrics? LastMetrics { get; private set; }

    public OnnxGenAiKvCacheGenerator(string modelDirectory)
    {
        if (!Directory.Exists(modelDirectory)) throw new DirectoryNotFoundException(modelDirectory);
        _model = new Model(modelDirectory);
        _tokenizer = new Tokenizer(_model);
    }

    public async IAsyncEnumerable<string> GenerateAsync(string prompt, CachedGenerationOptions options,
        [System.Runtime.CompilerServices.EnumeratorCancellation] CancellationToken cancellationToken)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        ArgumentException.ThrowIfNullOrWhiteSpace(prompt);
        options.Validate();
        long memoryBefore = GC.GetTotalMemory(false);
        var encoded = _tokenizer.Encode(prompt);
        using var parameters = new GeneratorParams(_model);
                parameters.SetSearchOption("max_length", encoded[0].Length + options.MaxNewTokens);
        parameters.SetSearchOption("do_sample", options.DoSample);
        parameters.SetSearchOption("temperature", options.Temperature);
        if (options.TopK > 0) parameters.SetSearchOption("top_k", options.TopK);
        using var generator = new Generator(_model, parameters);
        using TokenizerStream stream = _tokenizer.CreateStream();
        var prefill = Stopwatch.StartNew();
        generator.AppendTokenSequences(encoded);
        prefill.Stop();
        var decode = Stopwatch.StartNew();
        int generated = 0;
        while (!generator.IsDone() && generated < options.MaxNewTokens)
        {
            cancellationToken.ThrowIfCancellationRequested();
            generator.GenerateNextToken();
            ReadOnlySpan<int> sequence = generator.GetSequence(0);
            int token = sequence[^1];
            generated++;
            yield return stream.Decode(token);
            await Task.Yield();
        }
        decode.Stop();
        LastMetrics = new(encoded[0].Length, generated, prefill.Elapsed, decode.Elapsed, memoryBefore, GC.GetTotalMemory(false));
    }

    public void Dispose()
    {
        if (_disposed) return;
        _tokenizer.Dispose(); _model.Dispose(); _disposed = true;
    }
}
