// Generated Windows-AGI-Mesh polyglot adapter
// adapter: cuda:nvcc:container-oci:telemetry-emit:04
// capability: telemetry-emit
// runtime: nvcc
// platform: container-oci
// status: experimental-compile-target
#ifdef __CUDACC__
#include <cuda_runtime.h>
__global__ void Adapter_04_telemetry_emit(float* out) { out[threadIdx.x] = (float)threadIdx.x + 1.0f; }
#else
#include <iostream>
int main() { std::cout << "{\"family\":\"cuda\",\"capability\":\"telemetry-emit\",\"status\":\"experimental-compile-target\"}" << std::endl; return 0; }
#endif
