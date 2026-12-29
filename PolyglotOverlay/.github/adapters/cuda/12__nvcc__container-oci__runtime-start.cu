// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:container-oci:runtime-start:12
// capability: runtime-start
// runtime: nvcc
// platform: container-oci
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_12_runtime_start(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"runtime-start\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
