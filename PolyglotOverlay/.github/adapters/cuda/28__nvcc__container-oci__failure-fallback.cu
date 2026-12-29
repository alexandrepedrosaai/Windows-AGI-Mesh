// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:container-oci:failure-fallback:28
// capability: failure-fallback
// runtime: nvcc
// platform: container-oci
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_28_failure_fallback(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"failure-fallback\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
