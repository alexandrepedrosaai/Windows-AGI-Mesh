// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:local-simulator:azure-target:23
// capability: azure-target
// runtime: ptx
// platform: local-simulator
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_23_azure_target(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"azure-target\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
