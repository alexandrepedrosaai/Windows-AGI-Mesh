namespace OpenClaw.Llm.Extended.Quantization;

public sealed record QuantizedBlockTensor(sbyte[] Values, Half[] Scales, int BlockSize, int OriginalLength)
{
    public int StoredBytes => Values.Length + Scales.Length * sizeof(ushort);
}

public static class BlockQuantization
{
    public static QuantizedBlockTensor QuantizeInt8(ReadOnlySpan<float> source, int blockSize = 64)
    {
        if (source.IsEmpty) throw new ArgumentException("Tensor vazio.", nameof(source));
        if (blockSize < 16 || blockSize > 4096) throw new ArgumentOutOfRangeException(nameof(blockSize));
        var values = new sbyte[source.Length];
        var scales = new Half[(source.Length + blockSize - 1) / blockSize];
        for (var block = 0; block < scales.Length; block++)
        {
            var start = block * blockSize;
            var length = Math.Min(blockSize, source.Length - start);
            var max = 0f;
            for (var i = 0; i < length; i++) max = Math.Max(max, Math.Abs(source[start + i]));
            var scale = max == 0 ? 1f : max / sbyte.MaxValue;
            scales[block] = (Half)scale;
            for (var i = 0; i < length; i++)
                values[start + i] = (sbyte)Math.Clamp(MathF.Round(source[start + i] / scale), sbyte.MinValue, sbyte.MaxValue);
        }
        return new(values, scales, blockSize, source.Length);
    }

    public static float[] Dequantize(QuantizedBlockTensor tensor)
    {
        var output = new float[tensor.OriginalLength];
        Parallel.For(0, tensor.Scales.Length, block =>
        {
            var start = block * tensor.BlockSize;
            var length = Math.Min(tensor.BlockSize, output.Length - start);
            var scale = (float)tensor.Scales[block];
            for (var i = 0; i < length; i++) output[start + i] = tensor.Values[start + i] * scale;
        });
        return output;
    }
}
