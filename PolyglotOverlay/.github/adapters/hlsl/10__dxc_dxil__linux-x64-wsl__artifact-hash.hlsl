// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:dxc-dxil:linux-x64-wsl:artifact-hash:10
// capability: artifact-hash
// runtime: dxc-dxil
// platform: linux-x64-wsl
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
