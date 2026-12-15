// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:wasm-wasi:capability-list:14
// capability: capability-list
// runtime: nvcc
// platform: wasm-wasi
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_14_capability_list(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"capability-list\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
