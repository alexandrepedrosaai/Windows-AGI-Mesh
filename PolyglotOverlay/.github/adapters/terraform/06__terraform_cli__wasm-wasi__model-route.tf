# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:wasm-wasi:model-route:06
# capability: model-route
# runtime: terraform-cli
# platform: wasm-wasi
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-06" capability = "model-route" status = "experimental-compile-target" }
output "contract" { value = local }
