namespace OpenClaw.Llm.Extended.Inference;

public sealed record RefactoredTransformerPlan(
    int VocabularySize,
    int HiddenSize,
    int LayerCount,
    int AttentionHeads,
    int KeyValueHeads,
    int IntermediateSize,
    int ContextLength)
{
    public void Validate()
    {
        if (VocabularySize < 256 || HiddenSize < 64 || LayerCount < 1 || ContextLength < 1)
            throw new ArgumentOutOfRangeException(nameof(VocabularySize));
        if (HiddenSize % AttentionHeads != 0 || AttentionHeads % KeyValueHeads != 0)
            throw new ArgumentException("A geometria GQA deve dividir hidden size e attention heads.");
    }

    public long ApproximateParameterCount()
    {
        Validate();
        long embedding = (long)VocabularySize * HiddenSize;
        long headDim = HiddenSize / AttentionHeads;
        long attention = (long)LayerCount * (
            (long)HiddenSize * HiddenSize * 2 +
            (long)HiddenSize * headDim * KeyValueHeads * 2);
        long mlp = (long)LayerCount * HiddenSize * IntermediateSize * 3;
        long norms = (long)LayerCount * HiddenSize * 2 + HiddenSize;
        return embedding * 2 + attention + mlp + norms;
    }
}
