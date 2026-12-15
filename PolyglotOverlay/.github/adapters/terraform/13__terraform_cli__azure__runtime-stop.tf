# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:azure:runtime-stop:13
# capability: runtime-stop
# runtime: terraform-cli
# platform: azure
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-13" capability = "runtime-stop" status = "experimental-compile-target" }
output "contract" { value = local }
