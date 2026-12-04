using System.Diagnostics;
using System.Runtime.Intrinsics.X86;
using OpenClaw.Llm.Generation;

namespace OpenClaw.RyzenHalo.PerformanceTests;

public sealed class RyzenHaloPerformanceTests
{
    [Fact]
    [Trait("Hardware", "RyzenHalo")]
    public void CpuExposesExpectedVectorPathWhenStrictModeEnabled()
    {
        if (!StrictMode()) return;
        Assert.True(Avx2.IsSupported, "AVX2 nao esta disponivel.");
        Assert.True(Avx512F.IsSupported, "AVX-512F nao esta disponivel.");
        Assert.True(Environment.ProcessorCount >= 16, "Menos de 16 processadores logicos expostos ao processo.");
    }

    [Fact]
    [Trait("Hardware", "RyzenHalo")]
    public void TopKSamplerMeetsConfiguredThroughputFloor()
    {
        const int vocab = 32_768;
        const int iterations = 500;
        var random = new Random(42);
        var logits = Enumerable.Range(0, vocab).Select(_ => random.NextSingle() * 20 - 10).ToArray();
        var sampler = new TopKSampler(42);
        for (int i = 0; i < 20; i++) sampler.Sample(logits, 0.8f, 40);
        var sw = Stopwatch.StartNew();
        for (int i = 0; i < iterations; i++) sampler.Sample(logits, 0.8f, 40);
        sw.Stop();
        double samplesPerSecond = iterations / sw.Elapsed.TotalSeconds;
        double floor = double.TryParse(Environment.GetEnvironmentVariable("OPENCLAW_MIN_SAMPLER_OPS"), out var value) ? value : 1;
        Assert.True(samplesPerSecond >= floor, $"{samplesPerSecond:F2} ops/s abaixo de {floor:F2} ops/s.");
    }

    private static bool StrictMode() => Environment.GetEnvironmentVariable("OPENCLAW_RYZEN_HALO_STRICT") == "1";
}
