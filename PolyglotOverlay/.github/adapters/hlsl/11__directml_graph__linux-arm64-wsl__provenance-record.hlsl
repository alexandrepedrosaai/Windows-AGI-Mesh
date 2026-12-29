// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:directml-graph:linux-arm64-wsl:provenance-record:11
// capability: provenance-record
// runtime: directml-graph
// platform: linux-arm64-wsl
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
