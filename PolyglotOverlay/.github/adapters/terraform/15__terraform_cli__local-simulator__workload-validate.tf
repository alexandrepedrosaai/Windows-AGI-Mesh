# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:local-simulator:workload-validate:15
# capability: workload-validate
# runtime: terraform-cli
# platform: local-simulator
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-15" capability = "workload-validate" status = "experimental-compile-target" }
output "contract" { value = local }
