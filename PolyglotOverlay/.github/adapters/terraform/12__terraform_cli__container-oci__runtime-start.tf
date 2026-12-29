# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:container-oci:runtime-start:12
# capability: runtime-start
# runtime: terraform-cli
# platform: container-oci
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-12" capability = "runtime-start" status = "experimental-compile-target" }
output "contract" { value = local }
