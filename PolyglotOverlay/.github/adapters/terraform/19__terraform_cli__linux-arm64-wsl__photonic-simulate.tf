# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:linux-arm64-wsl:photonic-simulate:19
# capability: photonic-simulate
# runtime: terraform-cli
# platform: linux-arm64-wsl
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-19" capability = "photonic-simulate" status = "experimental-compile-target" }
output "contract" { value = local }
