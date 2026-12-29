using OpenClaw.Llm.Extended.Generation;
using Xunit;

namespace OpenClaw.Llm.Tests;

public sealed class KvCacheContractTests
{
    [Fact]
    public void CachedGenerationOptions_RejectsInvalidLimits()
    {
        Assert.ThrowsAny<ArgumentOutOfRangeException>(() => new CachedGenerationOptions(0, 0.8, 40, true).Validate());
        Assert.ThrowsAny<ArgumentOutOfRangeException>(() => new CachedGenerationOptions(8, 0, 40, true).Validate());
        Assert.ThrowsAny<ArgumentOutOfRangeException>(() => new CachedGenerationOptions(8, 0.8, -1, true).Validate());
    }

    [Fact]
    public void GenerationMetrics_ComputesDecodeRateAndManagedDelta()
    {
        var metrics = new GenerationMetrics(12, 20, TimeSpan.FromMilliseconds(45), TimeSpan.FromSeconds(2), 1000, 1450);
        Assert.Equal(10, metrics.DecodeTokensPerSecond, 8);
        Assert.Equal(45, metrics.TimeToFirstTokenMilliseconds, 8);
        Assert.Equal(450, metrics.ManagedBytesDelta);
    }

    [Fact]
    public void GenerationMetrics_ZeroDecodeDuration_HasFiniteZeroRate()
    {
        var metrics = new GenerationMetrics(1, 1, TimeSpan.Zero, TimeSpan.Zero, 0, 0);
        Assert.Equal(0, metrics.DecodeTokensPerSecond);
        Assert.True(double.IsFinite(metrics.DecodeTokensPerSecond));
    }
}
