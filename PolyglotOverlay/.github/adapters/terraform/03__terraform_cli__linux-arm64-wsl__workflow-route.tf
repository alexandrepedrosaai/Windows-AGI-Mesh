# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:linux-arm64-wsl:workflow-route:03
# capability: workflow-route
# runtime: terraform-cli
# platform: linux-arm64-wsl
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-03" capability = "workflow-route" status = "experimental-compile-target" }
output "contract" { value = local }
