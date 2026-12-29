// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:dxc-dxil:wasm-wasi:capability-list:14
// capability: capability-list
// runtime: dxc-dxil
// platform: wasm-wasi
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
