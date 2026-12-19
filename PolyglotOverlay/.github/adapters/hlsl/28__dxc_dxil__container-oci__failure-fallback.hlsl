// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:dxc-dxil:container-oci:failure-fallback:28
// capability: failure-fallback
// runtime: dxc-dxil
// platform: container-oci
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
