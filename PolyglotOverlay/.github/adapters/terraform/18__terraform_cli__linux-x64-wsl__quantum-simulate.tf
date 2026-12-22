# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:linux-x64-wsl:quantum-simulate:18
# capability: quantum-simulate
# runtime: terraform-cli
# platform: linux-x64-wsl
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-18" capability = "quantum-simulate" status = "experimental-compile-target" }
output "contract" { value = local }
