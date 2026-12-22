namespace OpenClaw.Llm.Model;
public sealed class ModelWeights { private readonly Dictionary<string,float[]> _values=new(StringComparer.Ordinal); public IEnumerable<string> Names=>_values.Keys; public void Add(string name,float[] values)=>_values.Add(name,values); public ReadOnlyMemory<float> Get(string name)=>_values.TryGetValue(name,out var v)?v:throw new KeyNotFoundException(name); }
