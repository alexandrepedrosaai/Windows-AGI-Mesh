// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:azure:benchmark-score:05
// capability: benchmark-score
// runtime: ptx
// platform: azure
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_05_benchmark_score(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"benchmark-score\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
