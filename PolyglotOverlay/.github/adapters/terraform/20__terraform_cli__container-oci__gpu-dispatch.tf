# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:container-oci:gpu-dispatch:20
# capability: gpu-dispatch
# runtime: terraform-cli
# platform: container-oci
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-20" capability = "gpu-dispatch" status = "experimental-compile-target" }
output "contract" { value = local }
