using Zenith.Core;

namespace Zenith.IR;

public sealed record HirModule(
    string Id,
    string SourceDigest,
    IReadOnlyList<HirWorkload> Workloads);

public sealed record HirWorkload(
    string Id,
    string Task,
    IReadOnlyDictionary<string, Quantity> Constraints,
    EffectSet AllowedEffects,
    IReadOnlyList<HirModel> Models,
    IReadOnlyList<string> VariantSets,
    SourceSpan Source);

public sealed record HirModel(
    string Id,
    string Format,
    string ArtifactDigest,
    IReadOnlyDictionary<string, string> Attributes);
