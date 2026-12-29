# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:linux-arm64-wsl:provenance-record:11
# capability: provenance-record
# runtime: terraform-cli
# platform: linux-arm64-wsl
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-11" capability = "provenance-record" status = "experimental-compile-target" }
output "contract" { value = local }
