namespace OpenClaw.Llm.Generation;

public sealed class TopKSampler
{
    private readonly Random _random;
    public TopKSampler(int seed) => _random = new Random(seed);

    public int Sample(ReadOnlySpan<float> logits, float temperature, int topK)
    {
        if (logits.IsEmpty) throw new ArgumentException("Logits vazios.", nameof(logits));
        if (temperature == 0) return ArgMax(logits);

        int k = Math.Min(topK, logits.Length);
        var candidates = new (int Id, float Logit)[logits.Length];
        for (int i = 0; i < logits.Length; i++)
        {
            float value = logits[i];
            if (!float.IsFinite(value)) value = float.NegativeInfinity;
            candidates[i] = (i, value);
        }
        Array.Sort(candidates, static (a, b) => b.Logit.CompareTo(a.Logit));

        float max = candidates[0].Logit / temperature;
        double sum = 0;
        var weights = new double[k];
        for (int i = 0; i < k; i++)
        {
            weights[i] = Math.Exp((candidates[i].Logit / temperature) - max);
            sum += weights[i];
        }
        if (!(sum > 0) || double.IsNaN(sum)) return candidates[0].Id;

        double target = _random.NextDouble() * sum;
        for (int i = 0; i < k; i++)
        {
            target -= weights[i];
            if (target <= 0) return candidates[i].Id;
        }
        return candidates[k - 1].Id;
    }

    private static int ArgMax(ReadOnlySpan<float> values)
    {
        int best = 0;
        for (int i = 1; i < values.Length; i++) if (values[i] > values[best]) best = i;
        return best;
    }
}
