// Generated Windows-AGI-Mesh polyglot adapter
// adapter: hlsl:directml-graph:local-simulator:workload-validate:15
// capability: workload-validate
// runtime: directml-graph
// platform: local-simulator
// status: experimental-compile-target
RWStructuredBuffer<float> Output : register(u0);
[numthreads(1,1,1)] void main(uint3 id : SV_DispatchThreadID) { Output[id.x] = (float)id.x + 1.0; }
