# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:azure:benchmark-score:05
# capability: benchmark-score
# runtime: terraform-cli
# platform: azure
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-05" capability = "benchmark-score" status = "experimental-compile-target" }
output "contract" { value = local }
