using Zenith.Core;

namespace Zenith.IR;

public sealed record LirValue(string Id, string Type);

public sealed record LirOperation(
    string Id,
    string Opcode,
    string Target,
    IReadOnlyList<LirValue> Inputs,
    IReadOnlyList<LirValue> Outputs,
    EffectSet Effects,
    IReadOnlyDictionary<string, string> Attributes,
    SourceSpan Source);

public sealed record LirModule(
    string MirDigest,
    string CapabilitySnapshotDigest,
    IReadOnlyList<LirOperation> Operations);
