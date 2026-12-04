using System.Text.Json;
using OpenClaw.Llm.Extended.Metrics;
using Xunit;

namespace OpenClaw.Llm.Tests;

public sealed class JsonlMetricRegistryTests
{
    [Fact]
    public async Task RecordAsync_WritesOneValidJsonObjectPerLine()
    {
        string path = Path.Combine(Path.GetTempPath(), $"openclaw-{Guid.NewGuid():N}.jsonl");
        try
        {
            await using (var registry = new JsonlMetricRegistry(path))
                await registry.RecordAsync("llm.generated_tokens", 7, new Dictionary<string,string> { ["backend"] = "onnx-genai" });
            string[] lines = await File.ReadAllLinesAsync(path);
            Assert.Single(lines);
            using var json = JsonDocument.Parse(lines[0]);
            Assert.Equal("llm.generated_tokens", json.RootElement.GetProperty("name").GetString(), StringComparer.OrdinalIgnoreCase);
            Assert.Equal(7, json.RootElement.GetProperty("value").GetDouble());
        }
        finally { if (File.Exists(path)) File.Delete(path); }
    }
}
