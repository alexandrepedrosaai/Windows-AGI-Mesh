namespace OpenClaw.Llm.Abstractions;

public interface ITokenizer
{
    IReadOnlyList<long> Encode(string text);
    string DecodeToken(long tokenId);
    long? EndOfSequenceTokenId { get; }
}
