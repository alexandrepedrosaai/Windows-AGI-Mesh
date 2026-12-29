namespace OpenClaw.Llm.Generation;

public sealed record GenerationOptions
{
    public int MaxNewTokens { get; init; } = 128;
    public float Temperature { get; init; } = 0.8f;
    public int TopK { get; init; } = 40;
    public int Seed { get; init; } = 42;

    public void Validate()
    {
        if (MaxNewTokens is < 1 or > 1_000_000) throw new ArgumentOutOfRangeException(nameof(MaxNewTokens));
        if (!float.IsFinite(Temperature) || Temperature < 0) throw new ArgumentOutOfRangeException(nameof(Temperature));
        if (TopK < 1) throw new ArgumentOutOfRangeException(nameof(TopK));
    }
}

public sealed record GeneratedToken(long TokenId, string Text, int Index, TimeSpan Elapsed);
