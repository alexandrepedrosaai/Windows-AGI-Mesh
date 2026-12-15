# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:windows-arm64:memory-checkpoint:09
# capability: memory-checkpoint
# runtime: terraform-cli
# platform: windows-arm64
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-09" capability = "memory-checkpoint" status = "experimental-compile-target" }
output "contract" { value = local }
