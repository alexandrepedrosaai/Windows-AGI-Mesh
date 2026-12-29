using System.Buffers;

namespace OpenClaw.Llm.Extended.Inference;

public sealed class  : IDisposable
{
    private readonly IMemoryOwner<float>[] _keys;
    private readonly IMemoryOwner<float>[] _values;
    private readonly int _layerStride;
    private int _tokens;
    private int _disposed;

    public KvCacheArena(int layers, int maxTokens, int keyValueHeads, int headDimension)
    {
        if (layers < 1 || maxTokens < 1 || keyValueHeads < 1 || headDimension < 1)
            throw new ArgumentOutOfRangeException(nameof(layers));
        Layers = layers;
        MaxTokens = maxTokens;
        _layerStride = checked(maxTokens * keyValueHeads * headDimension);
        _keys = new IMemoryOwner<float>[layers];
        _values = new IMemoryOwner<float>[layers];
        for (var i = 0; i < layers; i++)
        {
            _keys[i] = MemoryPool<float>.Shared.Rent(_layerStride);
            _values[i] = MemoryPool<float>.Shared.Rent(_layerStride);
        }
    }

    public int Layers { get; }
    public int MaxTokens { get; }
    public int TokenCount => Volatile.Read(ref _tokens);

    public void Append(int layer, ReadOnlySpan<float> key, ReadOnlySpan<float> value)
    {
        ThrowIfDisposed();
        if ((uint)layer >= (uint)Layers || key.Length != value.Length) throw new ArgumentOutOfRangeException(nameof(layer));
        var token = TokenCount;
        if (token >= MaxTokens || (token + 1) * key.Length > _layerStride) throw new InvalidOperationException("KV-cache cheio.");
        key.CopyTo(_keys[layer].Memory.Span.Slice(token * key.Length, key.Length));
        value.CopyTo(_values[layer].Memory.Span.Slice(token * value.Length, value.Length));
    }

    public void CommitToken() => Interlocked.Increment(ref _tokens);

    public (ReadOnlyMemory<float> Keys, ReadOnlyMemory<float> Values) ReadLayer(int layer, int width)
    {
        ThrowIfDisposed();
        var length = checked(TokenCount * width);
        return (_keys[layer].Memory[..length], _values[layer].Memory[..length]);
    }

    public void Reset()
    {
        ThrowIfDisposed();
        Volatile.Write(ref _tokens, 0);
    }

    public void Dispose()
    {
        if (Interlocked.Exchange(ref _disposed, 1) != 0) return;
        foreach (var owner in _keys) owner.Dispose();
        foreach (var owner in _values) owner.Dispose();
    }

    private void ThrowIfDisposed() => ObjectDisposedException.ThrowIf(_disposed != 0, this);
}
