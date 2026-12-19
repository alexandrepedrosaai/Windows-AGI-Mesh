#include "zenith_runtime.h"
#include <stdexcept>
#include <string>
#include <vector>

namespace zenith {

struct operation {
    std::string opcode;
    std::string target;
};

class graph_executor final {
public:
    void validate(const std::vector<operation>& operations) const {
        for (const auto& op : operations) {
            if (op.opcode.empty() || op.target.empty()) {
                throw std::invalid_argument("LIR operation requires opcode and target");
            }
        }
    }
};

} // namespace zenith
