// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:azure:runtime-stop:13
// capability: runtime-stop
// runtime: ptx
// platform: azure
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_13_runtime_stop(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"runtime-stop\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
