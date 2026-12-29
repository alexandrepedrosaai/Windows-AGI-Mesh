namespace OpenClaw.Llm.Extended.Metrics;

public sealed record InferenceMetric(
    DateTimeOffset Timestamp,
    string RunId,
    string Name,
    double Value,
    string Unit,
    IReadOnlyDictionary<string, string> Tags);
