#ifndef ZENITH_RUNTIME_H
#define ZENITH_RUNTIME_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef enum zen_status {
    ZEN_OK = 0,
    ZEN_INVALID_ARGUMENT = 1,
    ZEN_UNSUPPORTED = 2,
    ZEN_OUT_OF_MEMORY = 3,
    ZEN_CANCELLED = 4,
    ZEN_INTERNAL = 255
} zen_status;

typedef struct zen_buffer {
    void* data;
    size_t size;
    size_t alignment;
    uint32_t residence;
} zen_buffer;

typedef struct zen_cancel_token {
    volatile uint32_t requested;
} zen_cancel_token;

zen_status zen_copy_buffer(
    const zen_buffer* source,
    zen_buffer* destination,
    const zen_cancel_token* cancellation);

#ifdef __cplusplus
}
#endif
#endif
