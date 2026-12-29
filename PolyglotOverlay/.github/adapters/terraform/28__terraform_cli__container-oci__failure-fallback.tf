# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:container-oci:failure-fallback:28
# capability: failure-fallback
# runtime: terraform-cli
# platform: container-oci
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-28" capability = "failure-fallback" status = "experimental-compile-target" }
output "contract" { value = local }
