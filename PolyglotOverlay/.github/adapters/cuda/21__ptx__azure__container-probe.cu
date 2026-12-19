// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:azure:container-probe:21
// capability: container-probe
// runtime: ptx
// platform: azure
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_21_container_probe(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"container-probe\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
