cmake_minimum_required(VERSION 3.10)
project(NLSE_Lindblad_CUDA LANGUAGES CUDA CXX)

set(CMAKE_CUDA_STANDARD 17)
set(CMAKE_CXX_STANDARD 17)

# ------------------------------------------------------------
# CUDA settings
# ------------------------------------------------------------

# Enable separable compilation for device code
set(CMAKE_CUDA_SEPARABLE_COMPILATION ON)

# Allow modern architectures; fallback to common baseline
if(NOT DEFINED CMAKE_CUDA_ARCHITECTURES)
    set(CMAKE_CUDA_ARCHITECTURES 60 70 75 80 86)
endif()

# ------------------------------------------------------------
# Include directories
# ------------------------------------------------------------

include_directories(${CMAKE_CURRENT_SOURCE_DIR})
include_directories(${CMAKE_CURRENT_SOURCE_DIR}/../cpp/include)

# ------------------------------------------------------------
# CUDA engine library
# ------------------------------------------------------------

add_library(nlse_cuda STATIC engine.cu)

target_compile_options(nlse_cuda PRIVATE
    $<$<COMPILE_LANGUAGE:CUDA>:--expt-relaxed-constexpr -O3>
    $<$<COMPILE_LANGUAGE:CXX>:-O3>
)

# ------------------------------------------------------------
# Optional: link CUDA runtime explicitly
# ------------------------------------------------------------

find_package(CUDAToolkit REQUIRED)
target_link_libraries(nlse_cuda PRIVATE CUDA::cudart)

# ------------------------------------------------------------
# Status message
# ------------------------------------------------------------

message(STATUS "CUDA NLSE-Lindblad engine configured")
