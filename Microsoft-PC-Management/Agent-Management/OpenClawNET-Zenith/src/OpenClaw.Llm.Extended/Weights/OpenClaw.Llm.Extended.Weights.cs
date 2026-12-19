using System.Collections.Concurrent;
using System.Security.Cryptography;
using System.Runtime.InteropServices;

namespace ;

public sealed record WeightRegistration(string Name, int[] Shape, long Elements, string Sha256, double Mean, double StandardDeviation, double Sparsity, long Bytes);

public sealed class WeightRegistry
{
    private readonly ConcurrentDictionary<string, WeightRegistration> _registrations = new(StringComparer.Ordinal);

    public WeightRegistration Register(string name, ReadOnlySpan<float> weights, params int[] shape)
    {
        if (shape.Aggregate(1L, (a, b) => a * b) != weights.Length) throw new ArgumentException("Shape incompatível.");
        var copy = weights.ToArray();
        var mean = copy.Average();
        var sd = Math.Sqrt(copy.Select(v => (v - mean) * (v - mean)).Average());
        var hash = Convert.ToHexString(SHA256.HashData(MemoryMarshal.AsBytes(copy.AsSpan())));
        var item = new WeightRegistration(name, shape, copy.Length, hash, mean, sd, copy.Count(v => v == 0) / (double)copy.Length, copy.LongLength * sizeof(float));
        _registrations[name] = item;
        return item;
    }

    public IReadOnlyCollection<WeightRegistration> Snapshot() => _registrations.Values.OrderBy(x => x.Name).ToArray();
}
