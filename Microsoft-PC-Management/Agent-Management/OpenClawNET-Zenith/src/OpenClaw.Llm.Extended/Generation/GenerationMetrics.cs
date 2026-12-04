namespace OpenClaw.Llm.Extended.Generation;

public sealed record (
    int PromptTokens, int GeneratedTokens, TimeSpan PrefillElapsed, TimeSpan DecodeElapsed,
    long ManagedBytesBefore, long ManagedBytesAfter)
{
    public double TimeToFirstTokenMilliseconds => PrefillElapsed.TotalMilliseconds;
    public double DecodeTokensPerSecond => DecodeElapsed.TotalSeconds <= 0 ? 0 : GeneratedTokens / DecodeElapsed.TotalSeconds;
    public long ManagedBytesDelta => ManagedBytesAfter - ManagedBytesBefore;
}

public sealed record GenerationResult(IReadOnlyList<int> TokenIds, string Text, GenerationMetrics Metrics);
