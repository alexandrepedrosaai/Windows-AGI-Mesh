using System.Collections.Concurrent;
using System.Diagnostics;
using OpenClaw.Llm.Extended.Metrics;
using OpenClaw.Llm.Extended.Quantization;
using OpenClaw.Llm.Extended.Refactoring;

var concurrency = ReadInt(args, "--concurrency", Math.Max(2, Environment.ProcessorCount));
var requests = ReadInt(args, "--requests", concurrency * 16);
var width = ReadInt(args, "--width", 262_144);
var output = ReadString(args, "--output", "artifacts/metrics/load.jsonl");
var latencies = new ConcurrentBag<double>();
var failures = 0;
using var gate = new SemaphoreSlim(concurrency);
await using var sink = new ConcurrentJsonlMetricSink(output);
var wall = Stopwatch.StartNew();
await Parallel.ForEachAsync(Enumerable.Range(0, requests), new ParallelOptions { MaxDegreeOfParallelism = concurrency }, async (id, ct) =>
{
    await gate.WaitAsync(ct);
    var sw = Stopwatch.StartNew();
    try
    {
        var random = new Random(id + 991);
        var weights = new float[width];
        for (var i = 0; i < weights.Length; i++) weights[i] = (float)(random.NextDouble() * 2 - 1);
        var pipeline = new WeightRefactorPipeline();
        var side = (int)Math.Sqrt(width);
        var partition = new WeightPartition($"request-{id}", side, side, weights.AsSpan(0, side * side).ToArray());
        var refactored = pipeline.NormalizeAndTranspose(partition, true);
        var quantized = pipeline.QuantizeAfterRefactor(refactored, new(64, concurrency, 5f));
        var restored = PostRefactorQuantizer.Dequantize(quantized);
        if (restored.Length != refactored.Values.Length) Interlocked.Increment(ref failures);
    }
    catch { Interlocked.Increment(ref failures); }
    finally
    {
        sw.Stop(); latencies.Add(sw.Elapsed.TotalMilliseconds); gate.Release();
        await sink.WriteAsync(new(DateTimeOffset.UtcNow, "load", "llm.request.latency_ms", sw.Elapsed.TotalMilliseconds, "ms", new Dictionary<string,string>{{"worker", id.ToString()}}), ct);
    }
});
wall.Stop();
var ordered = latencies.Order().ToArray();
var summary = new
{
    concurrency, requests, width, failures,
    elapsedSeconds = wall.Elapsed.TotalSeconds,
    requestsPerSecond = requests / wall.Elapsed.TotalSeconds,
    p50Ms = Percentile(ordered, .50), p95Ms = Percentile(ordered, .95), p99Ms = Percentile(ordered, .99)
};
Console.WriteLine(System.Text.Json.JsonSerializer.Serialize(summary, new System.Text.Json.JsonSerializerOptions { WriteIndented = true }));
await sink.WriteAsync(new(DateTimeOffset.UtcNow, "load", "llm.load.requests_per_second", summary.requestsPerSecond, "req/s", new Dictionary<string,string>{{"concurrency", concurrency.ToString()}}));
return failures == 0 ? 0 : 1;

static int ReadInt(string[] a, string key, int fallback) { var i = Array.IndexOf(a,key); return i >= 0 && i + 1 < a.Length && int.TryParse(a[i+1], out var v) ? v : fallback; }
static string ReadString(string[] a, string key, string fallback) { var i = Array.IndexOf(a,key); return i >= 0 && i + 1 < a.Length ? a[i+1] : fallback; }
static double Percentile(double[] a, double p) => a.Length == 0 ? 0 : a[(int)Math.Clamp(Math.Ceiling(p*a.Length)-1,0,a.Length-1)];
