using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;
using OpenClaw.Llm.Abstractions;

namespace OpenClaw.Llm.Onnx;

public sealed class ZenithOnnxBackend : ILanguageModelBackend
{
    private readonly InferenceSession _session;
    private readonly ZenithOnnxOptions _options;
    private bool _disposed;

    public ZenithOnnxBackend(ZenithOnnxOptions options)
    {
        ArgumentNullException.ThrowIfNull(options);
        if (!File.Exists(options.ModelPath)) throw new FileNotFoundException("Modelo ONNX nao encontrado.", options.ModelPath);
        _options = options;
        using var sessionOptions = new SessionOptions
        {
            IntraOpNumThreads = options.IntraOpThreads,
            InterOpNumThreads = options.InterOpThreads,
            EnableCpuMemArena = options.EnableCpuMemoryArena,
            GraphOptimizationLevel = GraphOptimizationLevel.ORT_ENABLE_ALL,
            ExecutionMode = ExecutionMode.ORT_SEQUENTIAL
        };
        _session = new InferenceSession(options.ModelPath, sessionOptions);
        ValidateContract();
        VocabularySize = ResolveVocabularySize();
    }

    public int VocabularySize { get; }

    public ValueTask<ModelStep> ForwardAsync(ReadOnlyMemory<long> inputIds, CancellationToken cancellationToken)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);
        cancellationToken.ThrowIfCancellationRequested();
        if (inputIds.IsEmpty) throw new ArgumentException("input_ids vazio.", nameof(inputIds));

        int sequence = inputIds.Length;
        var ids = new DenseTensor<long>(inputIds.ToArray(), new[] { 1, sequence });
        var mask = new DenseTensor<long>(Enumerable.Repeat(1L, sequence).ToArray(), new[] { 1, sequence });
        var inputs = new List<NamedOnnxValue>
        {
            NamedOnnxValue.CreateFromTensor(_options.InputIdsName, ids),
            NamedOnnxValue.CreateFromTensor(_options.AttentionMaskName, mask)
        };
        using IDisposableReadOnlyCollection<DisposableNamedOnnxValue> outputs =
            _session.Run(inputs, new[] { _options.LogitsName });
        Tensor<float> logits = outputs.Single().AsTensor<float>();
        float[] values = logits.ToArray();
        int vocab = logits.Dimensions[^1];
        return ValueTask.FromResult(new ModelStep(values, sequence, vocab));
    }

    private void ValidateContract()
    {
        if (!_session.InputMetadata.ContainsKey(_options.InputIdsName)) throw new InvalidDataException($"Entrada ausente: {_options.InputIdsName}");
        if (!_session.InputMetadata.ContainsKey(_options.AttentionMaskName)) throw new InvalidDataException($"Entrada ausente: {_options.AttentionMaskName}");
        if (!_session.OutputMetadata.ContainsKey(_options.LogitsName)) throw new InvalidDataException($"Saida ausente: {_options.LogitsName}");
    }

    private int ResolveVocabularySize()
    {
        int[] dims = _session.OutputMetadata[_options.LogitsName].Dimensions;
        return dims.Length > 0 && dims[^1] > 0 ? dims[^1] : 0;
    }

    public ValueTask DisposeAsync()
    {
        if (!_disposed) { _session.Dispose(); _disposed = true; }
        return ValueTask.CompletedTask;
    }
}
