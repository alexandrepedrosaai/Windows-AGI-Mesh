// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:windows-x64:matrix-tile:08
// capability: matrix-tile
// runtime: nvcc
// platform: windows-x64
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_08_matrix_tile(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"matrix-tile\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
