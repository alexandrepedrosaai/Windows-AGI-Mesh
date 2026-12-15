# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:azure:deterministic-selftest:29
# capability: deterministic-selftest
# runtime: terraform-cli
# platform: azure
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-29" capability = "deterministic-selftest" status = "experimental-compile-target" }
output "contract" { value = local }
