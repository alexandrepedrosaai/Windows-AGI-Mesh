// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:directml-graph:linux-arm64-wsl:photonic-simulate:19
// capability: photonic-simulate
// runtime: directml-graph
// platform: linux-arm64-wsl
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
