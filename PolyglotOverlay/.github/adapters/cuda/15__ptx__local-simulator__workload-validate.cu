// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:local-simulator:workload-validate:15
// capability: workload-validate
// runtime: ptx
// platform: local-simulator
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_15_workload_validate(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"workload-validate\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
