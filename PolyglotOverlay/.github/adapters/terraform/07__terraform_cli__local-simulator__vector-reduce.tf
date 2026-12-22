# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:local-simulator:vector-reduce:07
# capability: vector-reduce
# runtime: terraform-cli
# platform: local-simulator
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-07" capability = "vector-reduce" status = "experimental-compile-target" }
output "contract" { value = local }
