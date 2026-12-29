namespace OpenClaw.Llm.Abstractions;

public interface ILanguageModelBackend : IAsyncDisposable
{
    int VocabularySize { get; }
    ValueTask<ModelStep> ForwardAsync(ReadOnlyMemory<long> inputIds, CancellationToken cancellationToken);
}

public sealed record ModelStep(float[] Logits, int SequenceLength, int VocabularySize)
{
    public ReadOnlySpan<float> LastTokenLogits
    {
        get
        {
            if (VocabularySize <= 0 || Logits.Length < VocabularySize)
                throw new InvalidOperationException("Saida de logits invalida.");
            return Logits.AsSpan(Logits.Length - VocabularySize, VocabularySize);
        }
    }
}
