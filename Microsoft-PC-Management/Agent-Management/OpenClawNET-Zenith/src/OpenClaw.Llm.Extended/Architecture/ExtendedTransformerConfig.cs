namespace OpenClaw.Llm.Extended.Architecture;

public sealed record ExtendedTransformerConfig(
    int VocabularySize, int HiddenSize, int IntermediateSize, int LayerCount,
    int AttentionHeadCount, int KeyValueHeadCount, int MaximumSequenceLength)
{
    public int HeadDimension => HiddenSize / AttentionHeadCount;
    public long EmbeddingParameters => (long)VocabularySize * HiddenSize;
    public long AttentionParametersPerLayer =>
        (long)HiddenSize * HiddenSize * 2 +
        (long)HiddenSize * HeadDimension * KeyValueHeadCount * 2;
    public long FeedForwardParametersPerLayer => (long)HiddenSize * IntermediateSize * 3;
    public long NormalizationParameters => (long)(LayerCount * 2 + 1) * HiddenSize;
    public long TotalParameters => EmbeddingParameters * 2 +
        LayerCount * (AttentionParametersPerLayer + FeedForwardParametersPerLayer) +
        NormalizationParameters;

    public void Validate()
    {
        if (VocabularySize <= 0 || HiddenSize <= 0 || IntermediateSize <= 0 || LayerCount <= 0)
            throw new ArgumentOutOfRangeException(nameof(VocabularySize));
        if (AttentionHeadCount <= 0 || HiddenSize % AttentionHeadCount != 0)
            throw new ArgumentException("HiddenSize deve ser divisivel por AttentionHeadCount.");
        if (KeyValueHeadCount <= 0 || AttentionHeadCount % KeyValueHeadCount != 0)
            throw new ArgumentException("AttentionHeadCount deve ser divisivel por KeyValueHeadCount.");
        if (MaximumSequenceLength <= 0) throw new ArgumentOutOfRangeException(nameof(MaximumSequenceLength));
    }
}
