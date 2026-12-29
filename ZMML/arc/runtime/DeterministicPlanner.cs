using Zenith.IR;
using Zenith.Runtime.Abstractions;

namespace Zenith.Runtime.Scheduler;

public sealed class DeterministicPlanner : IMetamorphicPlanner
{
    public ExecutionDecision Select(
        MirVariantSet variants,
        CapabilitySnapshot snapshot,
        DateTimeOffset now)
    {
        if (!snapshot.IsFresh(now))
            throw new InvalidOperationException("Capability snapshot is stale.");

        var rejected = new List<Rejection>();
        foreach (var variant in variants.Variants.OrderBy(v => v.Id, StringComparer.Ordinal))
        {
            if (!GuardsMatch(variant.Guard, snapshot))
            {
                rejected.Add(new(variant.Id, "ZEN-R100", "Capability guard was not satisfied."));
                continue;
            }

            var unresolved = variant.Obligations.Where(o => o.Blocking).ToArray();
            if (unresolved.Length > 0)
            {
                rejected.Add(new(variant.Id, "ZEN-R101", "Blocking proof obligations remain unresolved."));
                continue;
            }

            return new(
                variant.Id,
                snapshot.Digest,
                [new("capability-snapshot", snapshot.CapturedAt.ToString("O"), snapshot.Digest)],
                rejected);
        }

        throw new InvalidOperationException("No executable metamorphic variant was found.");
    }

    private static bool GuardsMatch(string guard, CapabilitySnapshot snapshot)
    {
        // The production implementation consumes a typed guard AST.
        // This scaffold deliberately accepts only the literal true.
        return string.Equals(guard.Trim(), "true", StringComparison.Ordinal);
    }
}
