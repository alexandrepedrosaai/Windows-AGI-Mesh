# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:azure:container-probe:21
# capability: container-probe
# runtime: terraform-cli
# platform: azure
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-21" capability = "container-probe" status = "experimental-compile-target" }
output "contract" { value = local }
