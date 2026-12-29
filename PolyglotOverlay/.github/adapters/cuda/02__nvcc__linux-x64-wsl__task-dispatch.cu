// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:linux-x64-wsl:task-dispatch:02
// capability: task-dispatch
// runtime: nvcc
// platform: linux-x64-wsl
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_02_task_dispatch(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"task-dispatch\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
