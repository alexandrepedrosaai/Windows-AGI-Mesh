namespace OpenClaw.Llm.Extended.Quantization;

public sealed record PostRefactorQuantizationOptions(int BlockSize = 64, int MaxDegreeOfParallelism = 0, float OutlierSigma = 6f);
public sealed record PostRefactorTensor(sbyte[] Core, Half[] Scales, int[] OutlierIndices, Half[] OutlierValues, int BlockSize, int OriginalLength);

public static class PostRefactorQuantizer
{
    public static PostRefactorTensor Quantize(ReadOnlySpan<float> source, PostRefactorQuantizationOptions? options = null)
    {
        options ??= new();
        var snapshot = source.ToArray();
        if (snapshot.Length == 0 || snapshot.Any(v => !float.IsFinite(v))) throw new ArgumentException("Pesos inválidos.", nameof(source));
        var mean = snapshot.Average();
        var variance = snapshot.Select(v => (v - mean) * (v - mean)).Average();
        var threshold = MathF.Sqrt(variance) * options.OutlierSigma;
        var outliers = new List<(int Index, Half Value)>();
        var residual = (float[])snapshot.Clone();
        for (var i = 0; i < residual.Length; i++)
            if (Math.Abs(residual[i] - mean) > threshold) { outliers.Add((i, (Half)residual[i])); residual[i] = 0; }
        var firstPass = BlockQuantization.QuantizeInt8(residual, options.BlockSize);
        return new(firstPass.Values, firstPass.Scales, outliers.Select(x => x.Index).ToArray(), outliers.Select(x => x.Value).ToArray(), options.BlockSize, source.Length);
    }

    public static float[] Dequantize(PostRefactorTensor tensor)
    {
        var core = BlockQuantization.Dequantize(new(tensor.Core, tensor.Scales, tensor.BlockSize, tensor.OriginalLength));
        for (var i = 0; i < tensor.OutlierIndices.Length; i++) core[tensor.OutlierIndices[i]] = (float)tensor.OutlierValues[i];
        return core;
    }
}
