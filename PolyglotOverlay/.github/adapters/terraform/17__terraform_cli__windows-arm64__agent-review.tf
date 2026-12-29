# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:windows-arm64:agent-review:17
# capability: agent-review
# runtime: terraform-cli
# platform: windows-arm64
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-17" capability = "agent-review" status = "experimental-compile-target" }
output "contract" { value = local }
