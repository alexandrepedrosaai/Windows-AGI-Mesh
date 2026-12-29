using BenchmarkDotNet.Attributes;
using BenchmarkDotNet.Running;
using OpenClaw.Llm.Generation;

BenchmarkRunner.Run<RyzenHaloSamplingBenchmarks>();

[MemoryDiagnoser]
public class RyzenHaloSamplingBenchmarks
{
    private float[] _logits = null!;
    private TopKSampler _sampler = null!;
    [Params(32_768, 65_536, 131_072)] public int VocabularySize { get; set; }
    [Params(1, 16, 40)] public int TopK { get; set; }

    [GlobalSetup]
    public void Setup()
    {
        var random = new Random(42);
        _logits = Enumerable.Range(0, VocabularySize).Select(_ => random.NextSingle() * 20 - 10).ToArray();
        _sampler = new TopKSampler(42);
    }

    [Benchmark]
    public int SampleToken() => _sampler.Sample(_logits, 0.8f, TopK);
}
