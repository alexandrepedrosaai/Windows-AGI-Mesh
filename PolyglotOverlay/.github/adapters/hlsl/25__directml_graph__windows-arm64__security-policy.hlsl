// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:directml-graph:windows-arm64:security-policy:25
// capability: security-policy
// runtime: directml-graph
// platform: windows-arm64
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
