using OpenClaw.Llm.Extended.Generation;
using OpenClaw.Llm.Onnx;
using Xunit;

namespace OpenClaw.Llm.Tests;

public sealed class OnnxGenAiKvCacheIntegrationTests
{
    // Defina OPENCLAW_ONNX_GENAI_MODEL para executar contra um modelo ONNX Runtime GenAI real.
    private static string? ModelPath => Environment.GetEnvironmentVariable("OPENCLAW_ONNX_GENAI_MODEL");

    [Fact]
    public async Task GenerateAsync_WithRealModel_StreamsAndPublishesMetrics()
    {
        if (string.IsNullOrWhiteSpace(ModelPath) || !Directory.Exists(ModelPath)) return;
        using var generator = new OnnxGenAiKvCacheGenerator(ModelPath);
        var chunks = new List<string>();
        await foreach (var chunk in generator.GenerateAsync("Hello", new CachedGenerationOptions(8, 1.0, 1, false), CancellationToken.None))
            chunks.Add(chunk);
        Assert.NotNull(generator.LastMetrics);
        Assert.InRange(generator.LastMetrics!.GeneratedTokens, 0, 8);
        Assert.True(generator.LastMetrics.PromptTokens > 0);
        Assert.True(generator.LastMetrics.DecodeTokensPerSecond >= 0);
    }

    [Fact]
    public async Task GenerateAsync_WithRealModel_ObservesCancellation()
    {
        if (string.IsNullOrWhiteSpace(ModelPath) || !Directory.Exists(ModelPath)) return;
        using var generator = new OnnxGenAiKvCacheGenerator(ModelPath);
        using var cts = new CancellationTokenSource();
        cts.Cancel();
        await Assert.ThrowsAnyAsync<OperationCanceledException>(async () =>
        {
            await foreach (var _ in generator.GenerateAsync("Hello", new CachedGenerationOptions(32, 1.0, 1, false), cts.Token)) { }
        });
    }
}
