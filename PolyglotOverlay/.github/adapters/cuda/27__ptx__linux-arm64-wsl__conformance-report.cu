// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:linux-arm64-wsl:conformance-report:27
// capability: conformance-report
// runtime: ptx
// platform: linux-arm64-wsl
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_27_conformance_report(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"conformance-report\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
