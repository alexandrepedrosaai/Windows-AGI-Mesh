# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:local-simulator:azure-target:23
# capability: azure-target
# runtime: terraform-cli
# platform: local-simulator
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-23" capability = "azure-target" status = "experimental-compile-target" }
output "contract" { value = local }
