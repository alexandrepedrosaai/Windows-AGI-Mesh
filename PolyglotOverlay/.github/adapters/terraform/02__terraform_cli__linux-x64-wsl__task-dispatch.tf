# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:linux-x64-wsl:task-dispatch:02
# capability: task-dispatch
# runtime: terraform-cli
# platform: linux-x64-wsl
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-02" capability = "task-dispatch" status = "experimental-compile-target" }
output "contract" { value = local }
