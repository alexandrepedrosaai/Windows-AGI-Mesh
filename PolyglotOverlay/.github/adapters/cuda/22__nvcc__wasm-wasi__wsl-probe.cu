// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:wasm-wasi:wsl-probe:22
// capability: wsl-probe
// runtime: nvcc
// platform: wasm-wasi
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_22_wsl_probe(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"wsl-probe\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
