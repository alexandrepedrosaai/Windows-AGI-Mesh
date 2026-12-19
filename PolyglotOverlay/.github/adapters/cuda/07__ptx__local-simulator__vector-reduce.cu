// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:local-simulator:vector-reduce:07
// capability: vector-reduce
// runtime: ptx
// platform: local-simulator
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_07_vector_reduce(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"vector-reduce\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
