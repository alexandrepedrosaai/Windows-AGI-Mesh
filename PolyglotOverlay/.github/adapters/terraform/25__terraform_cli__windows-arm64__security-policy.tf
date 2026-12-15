# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:windows-arm64:security-policy:25
# capability: security-policy
# runtime: terraform-cli
# platform: windows-arm64
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-25" capability = "security-policy" status = "experimental-compile-target" }
output "contract" { value = local }
