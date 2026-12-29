# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:linux-arm64-wsl:conformance-report:27
# capability: conformance-report
# runtime: terraform-cli
# platform: linux-arm64-wsl
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-27" capability = "conformance-report" status = "experimental-compile-target" }
output "contract" { value = local }
