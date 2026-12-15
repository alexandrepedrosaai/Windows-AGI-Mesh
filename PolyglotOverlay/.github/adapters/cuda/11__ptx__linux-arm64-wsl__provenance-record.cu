// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:linux-arm64-wsl:provenance-record:11
// capability: provenance-record
// runtime: ptx
// platform: linux-arm64-wsl
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_11_provenance_record(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"provenance-record\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
