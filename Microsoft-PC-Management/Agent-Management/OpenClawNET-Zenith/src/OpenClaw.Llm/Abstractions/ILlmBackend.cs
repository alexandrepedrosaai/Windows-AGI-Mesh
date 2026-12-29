namespace OpenClaw.Llm.Abstractions;
public interface ILlmBackend { string Name { get; } bool IsAvailable { get; } ValueTask<InferenceResult> InferAsync(InferenceRequest request, CancellationToken cancellationToken); }
public sealed record InferenceRequest(ReadOnlyMemory<int> Tokens, int MaxNewTokens, float Temperature=0.8f, int Seed=42);
public sealed record InferenceResult(int[] Tokens, TimeSpan Elapsed, string Backend);
