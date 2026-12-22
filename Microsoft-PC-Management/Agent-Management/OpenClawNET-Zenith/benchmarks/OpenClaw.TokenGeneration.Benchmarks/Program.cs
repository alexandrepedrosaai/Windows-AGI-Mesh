using BenchmarkDotNet.Attributes;
using BenchmarkDotNet.Running;
using OpenClaw.Llm.Generation;

BenchmarkRunner.Run<TokenGenerationBenchmarks>();

[MemoryDiagnoser]
public class TokenGenerationBenchmarks
{
    private float[] _logits = null!;
    private TopKSampler _sampler = null!;
    [Params(32_768, 65_536, 131_072)] public int VocabularySize { get; set; }
    [Params(1, 40)] public int TopK { get; set; }
    [GlobalSetup] public void Setup()
    {
        _logits = new float[VocabularySize];
        var random = new Random(42);
        for (int i = 0; i < _logits.Length; i++) _logits[i] = (float)(random.NextDouble() * 20 - 10);
        _sampler = new TopKSampler(42);
    }
    [Benchmark] public int SelectNextToken() => _sampler.Sample(_logits, 0.8f, TopK);
    [Benchmark(OperationsPerInvoke = 128)] public int Decode128Tokens()
    {
        int token = 0;
        for (int i = 0; i < 128; i++) token ^= _sampler.Sample(_logits, 0.8f, TopK);
        return token;
    }
}
