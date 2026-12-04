using System.Collections.Concurrent;
using System.Text.Json;

namespace OpenClaw.Llm.Extended.Metrics;

public sealed record MetricRecord(DateTimeOffset Timestamp, string Name, double Value, IReadOnlyDictionary<string, string> Tags);

public sealed class JsonlMetricRegistry : IAsyncDisposable
{
    private readonly ConcurrentDictionary<string, double> _latest = new(StringComparer.Ordinal);
    private readonly StreamWriter _writer;
    private readonly SemaphoreSlim _gate = new(1, 1);
    public JsonlMetricRegistry(string path)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(path);
        Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(path))!);
        _writer = new StreamWriter(new FileStream(path, FileMode.Append, FileAccess.Write, FileShare.Read, 4096, true));
    }
    public IReadOnlyDictionary<string, double> Snapshot() => new Dictionary<string, double>(_latest);
    public async ValueTask RecordAsync(string name, double value, IReadOnlyDictionary<string, string>? tags = null, CancellationToken cancellationToken = default)
    {
        if (string.IsNullOrWhiteSpace(name) || !double.IsFinite(value)) throw new ArgumentException("Metrica invalida.");
        _latest[name] = value;
        var record = new MetricRecord(DateTimeOffset.UtcNow, name, value, tags ?? new Dictionary<string, string>());
        await _gate.WaitAsync(cancellationToken).ConfigureAwait(false);
        try { await _writer.WriteLineAsync(JsonSerializer.Serialize(record).AsMemory(), cancellationToken); await _writer.FlushAsync(cancellationToken); }
        finally { _gate.Release(); }
    }
    public async ValueTask DisposeAsync() { await _writer.DisposeAsync(); _gate.Dispose(); }
}
