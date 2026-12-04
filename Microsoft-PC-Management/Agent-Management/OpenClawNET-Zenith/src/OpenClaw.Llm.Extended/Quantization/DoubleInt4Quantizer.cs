namespace OpenClaw.Llm.Extended.Quantization;

public static class DoubleInt4Quantizer
{
    public static DoubleQuantizedInt4 Quantize(ReadOnlySpan<float> source, int groupSize = 64)
    {
        if (source.IsEmpty) throw new ArgumentException("Pesos vazios.", nameof(source));
        if (groupSize <= 0) throw new ArgumentOutOfRangeException(nameof(groupSize));
        int groups = (source.Length + groupSize - 1) / groupSize;
        var scales = new float[groups];
        for (int g = 0; g < groups; g++)
        {
            int start = g * groupSize, count = Math.Min(groupSize, source.Length - start);
            float max = 0;
            for (int i = 0; i < count; i++)
            {
                float value = source[start + i];
                if (!float.IsFinite(value)) throw new ArgumentException("Peso nao finito.", nameof(source));
                max = Math.Max(max, Math.Abs(value));
            }
            scales[g] = max == 0 ? 1f : max / 7f;
        }

        float maxScale = scales.Max();
        float scaleOfScales = maxScale == 0 ? 1f : maxScale / byte.MaxValue;
        var quantizedScales = new byte[groups];
        for (int g = 0; g < groups; g++) quantizedScales[g] = (byte)Math.Clamp(MathF.Round(scales[g] / scaleOfScales), 1, 255);

        var packed = new byte[(source.Length + 1) / 2];
        for (int i = 0; i < source.Length; i++)
        {
            int group = i / groupSize;
            float restoredScale = quantizedScales[group] * scaleOfScales;
            int signed = Math.Clamp((int)MathF.Round(source[i] / restoredScale), -8, 7);
            int nibble = signed & 0xF;
            if ((i & 1) == 0) packed[i / 2] = (byte)nibble;
            else packed[i / 2] |= (byte)(nibble << 4);
        }
        return new DoubleQuantizedInt4(packed, quantizedScales, scaleOfScales, groupSize, source.Length);
    }

    public static float[] Dequantize(DoubleQuantizedInt4 value)
    {
        ArgumentNullException.ThrowIfNull(value);
        var result = new float[value.OriginalLength];
        for (int i = 0; i < result.Length; i++)
        {
            int nibble = (value.PackedValues[i / 2] >> ((i & 1) * 4)) & 0xF;
            int signed = nibble >= 8 ? nibble - 16 : nibble;
            float scale = value.QuantizedScales[i / value.GroupSize] * value.ScaleOfScales;
            result[i] = signed * scale;
        }
        return result;
    }
}
