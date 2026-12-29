using OpenClaw.Llm.Extended.Quantization;

namespace OpenClaw.Llm.Extended.Refactoring;

public sealed record WeightPartition(string Name, int RowCount, int ColumnCount, float[] Values);
public sealed record RefactoredWeightPartition(string Name, int RowCount, int ColumnCount, float[] Values, bool Transposed);

public sealed class WeightRefactorPipeline
{
    public RefactoredWeightPartition NormalizeAndTranspose(WeightPartition source, bool transpose)
    {
        if (source.Values.Length != checked(source.RowCount * source.ColumnCount)) throw new ArgumentException("Shape inválido.");
        var rms = MathF.Sqrt(source.Values.Select(x => x * x).Average() + 1e-6f);
        var normalized = source.Values.Select(x => x / rms).ToArray();
        if (!transpose) return new(source.Name, source.RowCount, source.ColumnCount, normalized, false);
        var result = new float[normalized.Length];
        Parallel.For(0, source.RowCount, row =>
        {
            for (var col = 0; col < source.ColumnCount; col++) result[col * source.RowCount + row] = normalized[row * source.ColumnCount + col];
        });
        return new(source.Name, source.ColumnCount, source.RowCount, result, true);
    }

    public PostRefactorTensor QuantizeAfterRefactor(RefactoredWeightPartition source, PostRefactorQuantizationOptions? options = null) =>
        PostRefactorQuantizer.Quantize(source.Values, options);
}
