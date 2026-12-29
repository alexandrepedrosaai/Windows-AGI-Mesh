using System.Text.Json;
using System.Threading.Channels;

namespace ;

public sealed class ConcurrentJsonlMetricSink : IAsyncDisposable
{
    private readonly Channel<InferenceMetric> _channel;
    private readonly StreamWriter _writer;
    private readonly Task _pump;

    public ConcurrentJsonlMetricSink(string path, int capacity = 8192)
    {
        Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(path))!);
        _writer = new StreamWriter(new FileStream(path, FileMode.Append, FileAccess.Write, FileShare.Read, 65536, true));
        _channel = Channel.CreateBounded<InferenceMetric>(new BoundedChannelOptions(capacity) { FullMode = BoundedChannelFullMode.Wait, SingleReader = true, SingleWriter = false });
        _pump = PumpAsync();
    }

    public ValueTask WriteAsync(InferenceMetric metric, CancellationToken cancellationToken = default) => _channel.Writer.WriteAsync(metric, cancellationToken);

    private async Task PumpAsync()
    {
        await foreach (var metric in _channel.Reader.ReadAllAsync())
        {
            await _writer.WriteLineAsync(JsonSerializer.Serialize(metric));
        }
        await _writer.FlushAsync();
    }

    public async ValueTask DisposeAsync()
    {
        _channel.Writer.TryComplete();
        await _pump;
        await _writer.DisposeAsync();
    }
}
