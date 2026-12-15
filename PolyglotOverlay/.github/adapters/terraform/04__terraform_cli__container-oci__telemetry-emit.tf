# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:container-oci:telemetry-emit:04
# capability: telemetry-emit
# runtime: terraform-cli
# platform: container-oci
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-04" capability = "telemetry-emit" status = "experimental-compile-target" }
output "contract" { value = local }
