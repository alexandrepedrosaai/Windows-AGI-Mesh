// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:windows-x64:edge-inference:24
// capability: edge-inference
// runtime: nvcc
// platform: windows-x64
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_24_edge_inference(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"edge-inference\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
