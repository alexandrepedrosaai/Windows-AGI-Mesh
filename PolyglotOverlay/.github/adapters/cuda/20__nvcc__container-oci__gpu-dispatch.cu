// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:container-oci:gpu-dispatch:20
// capability: gpu-dispatch
// runtime: nvcc
// platform: container-oci
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_20_gpu_dispatch(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"gpu-dispatch\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
