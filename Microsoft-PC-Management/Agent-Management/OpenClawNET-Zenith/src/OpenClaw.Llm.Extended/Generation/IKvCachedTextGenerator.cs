namespace OpenClaw.Llm.Extended.Generation;

public sealed record CachedGenerationOptions(int MaxNewTokens = 128, double Temperature = 0.8, int TopK = 40, bool DoSample = true)
{
    public void Validate()
    {
        if (MaxNewTokens <= 0) throw new ArgumentOutOfRangeException(nameof(MaxNewTokens));
        if (Temperature < 0 || double.IsNaN(Temperature)) throw new ArgumentOutOfRangeException(nameof(Temperature));
        if (TopK < 0) throw new ArgumentOutOfRangeException(nameof(TopK));
    }
}

public interface IKvCachedTextGenerator : IDisposable
{
    IAsyncEnumerable<string> GenerateAsync(string prompt, CachedGenerationOptions options, CancellationToken cancellationToken);
    GenerationMetrics? LastMetrics { get; }
}
