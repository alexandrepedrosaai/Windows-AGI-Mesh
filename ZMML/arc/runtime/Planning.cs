using Zenith.IR;

namespace Zenith.Runtime.Abstractions;

public sealed record Rejection(string VariantId, string Code, string Explanation);
public sealed record DecisionEvidence(string Kind, string Reference, string Digest);

public sealed record ExecutionDecision(
    string VariantId,
    string SnapshotDigest,
    IReadOnlyList<DecisionEvidence> Evidence,
    IReadOnlyList<Rejection> Rejections);

public interface IMetamorphicPlanner
{
    ExecutionDecision Select(
        MirVariantSet variants,
        CapabilitySnapshot snapshot,
        DateTimeOffset now);
}

public interface IExecutionBackend
{
    string Target { get; }
    Task ExecuteAsync(LirOperation operation, CancellationToken cancellationToken);
}
