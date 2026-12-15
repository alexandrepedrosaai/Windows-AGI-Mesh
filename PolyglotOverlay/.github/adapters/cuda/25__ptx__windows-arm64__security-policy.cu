// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:ptx:windows-arm64:security-policy:25
// capability: security-policy
// runtime: ptx
// platform: windows-arm64
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_25_security_policy(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"security-policy\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
