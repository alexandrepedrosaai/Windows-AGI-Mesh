// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:dxc-dxil:windows-x64:edge-inference:24
// capability: edge-inference
// runtime: dxc-dxil
// platform: windows-x64
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
