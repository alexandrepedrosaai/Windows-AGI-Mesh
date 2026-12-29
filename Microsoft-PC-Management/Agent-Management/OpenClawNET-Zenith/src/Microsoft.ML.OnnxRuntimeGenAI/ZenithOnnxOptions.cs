namespace OpenClaw.Llm.Onnx;

public sealed record ZenithOnnxOptions
{
    public required string ModelPath { get; init; }
    public string InputIdsName { get; init; } = "input_ids";
    public string AttentionMaskName { get; init; } = "attention_mask";
    public string LogitsName { get; init; } = "logits";
    public int IntraOpThreads { get; init; } = Math.Max(1, Environment.ProcessorCount);
    public int InterOpThreads { get; init; } = 1;
    public bool EnableCpuMemoryArena { get; init; } = true;
}
