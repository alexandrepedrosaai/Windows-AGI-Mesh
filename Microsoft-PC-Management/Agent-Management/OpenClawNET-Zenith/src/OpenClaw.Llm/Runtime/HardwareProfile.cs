using System.Runtime.Intrinsics.X86; namespace OpenClaw.Llm.Runtime;
public sealed record HardwareProfile(string Name,int LogicalCores,bool Avx2,bool Avx512,long MemoryBytes){
 public static HardwareProfile Detect(string? name=null)=>new(name??Environment.GetEnvironmentVariable("OPENCLAW_HARDWARE")??"local",Environment.ProcessorCount,Avx2.IsSupported,Avx512F.IsSupported,GC.GetGCMemoryInfo().TotalAvailableMemoryBytes);
}
