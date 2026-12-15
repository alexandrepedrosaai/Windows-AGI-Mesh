using Zenith.Core;

namespace Zenith.IR;

public enum ObligationKind { Static, Artifact, Differential, RuntimeMonitor, HumanApproval }

public sealed record ProofObligation(
    string Id,
    ObligationKind Kind,
    string Predicate,
    bool Blocking);

public sealed record CostVector(
    decimal? LatencyP95Ms,
    decimal? MemoryPeakBytes,
    decimal? EnergyJoules,
    int BoundaryCrossings,
    decimal? AccuracyLoss,
    decimal? PrivacyRisk);

public sealed record MirVariant(
    string Id,
    string Guard,
    IReadOnlyList<string> Regions,
    EffectSet Effects,
    CostVector Cost,
    IReadOnlyList<ProofObligation> Obligations,
    string? Fallback,
    TimeSpan Cooldown);

public sealed record MirVariantSet(string Id, IReadOnlyList<MirVariant> Variants);
public sealed record MirModule(string HirDigest, IReadOnlyList<MirVariantSet> VariantSets);
