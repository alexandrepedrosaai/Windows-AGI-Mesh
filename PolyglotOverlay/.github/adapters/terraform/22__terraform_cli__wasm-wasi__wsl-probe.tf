# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:wasm-wasi:wsl-probe:22
# capability: wsl-probe
# runtime: terraform-cli
# platform: wasm-wasi
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-22" capability = "wsl-probe" status = "experimental-compile-target" }
output "contract" { value = local }
