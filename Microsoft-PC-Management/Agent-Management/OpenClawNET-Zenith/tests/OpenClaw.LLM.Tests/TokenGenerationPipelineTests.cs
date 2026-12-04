using OpenClaw.Llm.Abstractions;
using OpenClaw.Llm.Generation;

namespace OpenClaw.Llm.Tests;

public sealed class TokenGenerationPipelineTests
{
    [Fact]
    public async Task StreamsOneTokenAtATimeUntilEos()
    {
        await using var backend = new SequenceBackend();
        var pipeline = new TokenGenerationPipeline(backend, new NumericTokenizer());
        var result = new List<GeneratedToken>();
        await foreach (var token in pipeline.GenerateAsync("1", new GenerationOptions { MaxNewTokens = 8, Temperature = 0, TopK = 2 })) result.Add(token);
        Assert.Equal(new long[] { 2, 3, 4 }, result.Select(x => x.TokenId));
        Assert.Equal(3, backend.Calls);
    }

    [Fact]
    public async Task HonorsCancellation()
    {
        await using var backend = new SequenceBackend();
        var pipeline = new TokenGenerationPipeline(backend, new NumericTokenizer());
        using var cts = new CancellationTokenSource();
        cts.Cancel();
        await Assert.ThrowsAsync<OperationCanceledException>(async () =>
        {
            await foreach (var _ in pipeline.GenerateAsync("1", new GenerationOptions(), cts.Token)) { }
        });
    }

    private sealed class SequenceBackend : ILanguageModelBackend
    {
        public int Calls { get; private set; }
        public int VocabularySize => 5;
        public ValueTask<ModelStep> ForwardAsync(ReadOnlyMemory<long> inputIds, CancellationToken cancellationToken)
        {
            Calls++;
            int next = Math.Min(4, Calls + 1);
            var logits = Enumerable.Repeat(-10f, 5).ToArray();
            logits[next] = 10;
            return ValueTask.FromResult(new ModelStep(logits, inputIds.Length, 5));
        }
        public ValueTask DisposeAsync() => ValueTask.CompletedTask;
    }

    private sealed class NumericTokenizer : ITokenizer
    {
        public long? EndOfSequenceTokenId => 4;
        public IReadOnlyList<long> Encode(string text) => new long[] { 1 };
        public string DecodeToken(long tokenId) => tokenId.ToString();
    }
}
