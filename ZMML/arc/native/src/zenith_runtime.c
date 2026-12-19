#include "zenith_runtime.h"
#include <string.h>

zen_status zen_copy_buffer(
    const zen_buffer* source,
    zen_buffer* destination,
    const zen_cancel_token* cancellation) {
    if (source == NULL || destination == NULL || source->data == NULL || destination->data == NULL) {
        return ZEN_INVALID_ARGUMENT;
    }
    if (cancellation != NULL && cancellation->requested != 0U) {
        return ZEN_CANCELLED;
    }
    if (destination->size < source->size) {
        return ZEN_OUT_OF_MEMORY;
    }
    memcpy(destination->data, source->data, source->size);
    return ZEN_OK;
}
