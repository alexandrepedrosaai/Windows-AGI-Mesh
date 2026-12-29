# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:wasm-wasi:capability-list:14
# capability: capability-list
# runtime: terraform-cli
# platform: wasm-wasi
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-14" capability = "capability-list" status = "experimental-compile-target" }
output "contract" { value = local }
