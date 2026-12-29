namespace OpenClaw.Llm.Extended.Quantization;

public sealed record DoubleQuantizedInt4(
    byte[] PackedValues, byte[] QuantizedScales, float ScaleOfScales, int GroupSize, int OriginalLength)
{
    public int CompressedBytes => PackedValues.Length + QuantizedScales.Length + sizeof(float) + sizeof(int) * 2;
}
