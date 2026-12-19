// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:wasm-wasi:model-route:06
// capability: model-route
// runtime: nvcc
// platform: wasm-wasi
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_06_model_route(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"model-route\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
