// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:directml-graph:linux-arm64-wsl:conformance-report:27
// capability: conformance-report
// runtime: directml-graph
// platform: linux-arm64-wsl
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
