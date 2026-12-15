namespace Zenith.Runtime.Abstractions;

public sealed record CapabilityFact(
    string Key,
    string Value,
    string Source,
    double Confidence);

public sealed record CapabilitySnapshot(
    string Digest,
    DateTimeOffset CapturedAt,
    TimeSpan TimeToLive,
    IReadOnlyDictionary<string, CapabilityFact> Facts)
{
    public bool IsFresh(DateTimeOffset now) => now - CapturedAt <= TimeToLive;
    public bool TryGet(string key, out CapabilityFact? fact) => Facts.TryGetValue(key, out fact);
}

public interface ICapabilityProvider
{
    string Name { get; }
    Task<IReadOnlyList<CapabilityFact>> DiscoverAsync(CancellationToken cancellationToken);
}
