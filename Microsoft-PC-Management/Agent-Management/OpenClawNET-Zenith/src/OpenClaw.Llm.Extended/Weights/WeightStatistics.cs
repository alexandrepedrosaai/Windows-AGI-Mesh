namespace OpenClaw.Llm.Extended.Weights;

public sealed record WeightStatistics(
    string Name, long Count, double Mean, double StandardDeviation, float Minimum, float Maximum,
    double L1Norm, double L2Norm, long ZeroCount, long NonFiniteCount, long StoredBytes)
{
    public double Sparsity => Count == 0 ? 0 : (double)ZeroCount / Count;
}

public static class WeightStatisticsCalculator
{
    public static WeightStatistics Calculate(string name, ReadOnlySpan<float> values, long storedBytes = 0)
    {
        if (string.IsNullOrWhiteSpace(name)) throw new ArgumentException("Nome obrigatorio.", nameof(name));
        if (values.IsEmpty) return new(name, 0, 0, 0, 0, 0, 0, 0, 0, 0, storedBytes);
        double sum = 0, sumSquares = 0, l1 = 0;
        long zeros = 0, nonFinite = 0, finite = 0;
        float min = float.PositiveInfinity, max = float.NegativeInfinity;
        foreach (float value in values)
        {
            if (!float.IsFinite(value)) { nonFinite++; continue; }
            finite++; sum += value; sumSquares += (double)value * value; l1 += Math.Abs(value);
            if (value == 0) zeros++;
            min = Math.Min(min, value); max = Math.Max(max, value);
        }
        if (finite == 0) return new(name, values.Length, 0, 0, 0, 0, 0, 0, zeros, nonFinite, storedBytes);
        double mean = sum / finite;
        double variance = Math.Max(0, sumSquares / finite - mean * mean);
        return new(name, values.Length, mean, Math.Sqrt(variance), min, max, l1, Math.Sqrt(sumSquares), zeros, nonFinite, storedBytes);
    }
}
