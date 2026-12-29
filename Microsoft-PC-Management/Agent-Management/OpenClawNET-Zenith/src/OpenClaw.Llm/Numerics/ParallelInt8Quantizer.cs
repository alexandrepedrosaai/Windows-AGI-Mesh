namespace OpenClaw.Llm.Numerics;
public sealed record QuantizedTensor(sbyte[] Values,float Scale);
public static class ParallelInt8Quantizer {
 public static QuantizedTensor Quantize(ReadOnlySpan<float> source,int? degree=null){var input=source.ToArray();if(input.Any(float.IsNaN))throw new ArgumentException("NaN",nameof(source));float max=0;for(int i=0;i<input.Length;i++)max=Math.Max(max,Math.Abs(input[i]));var scale=max==0?1:max/127f;var output=new sbyte[input.Length];var options=new ParallelOptions{MaxDegreeOfParallelism=degree??Environment.ProcessorCount};Parallel.For(0,input.Length,options,i=>output[i]=(sbyte)Math.Clamp((int)MathF.Round(input[i]/scale),-127,127));return new(output,scale);}
 public static float[] Dequantize(QuantizedTensor tensor,int? degree=null){var output=new float[tensor.Values.Length];Parallel.For(0,output.Length,new ParallelOptions{MaxDegreeOfParallelism=degree??Environment.ProcessorCount},i=>output[i]=tensor.Values[i]*tensor.Scale);return output;}
}
