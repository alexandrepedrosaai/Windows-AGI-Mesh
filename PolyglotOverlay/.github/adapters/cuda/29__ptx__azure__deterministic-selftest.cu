// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:azure:deterministic-selftest:29
// capability: deterministic-selftest
// runtime: ptx
// platform: azure
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_29_deterministic_selftest(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"deterministic-selftest\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
