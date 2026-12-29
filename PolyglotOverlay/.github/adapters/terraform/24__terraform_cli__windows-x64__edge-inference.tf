# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:windows-x64:edge-inference:24
# capability: edge-inference
# runtime: terraform-cli
# platform: windows-x64
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-24" capability = "edge-inference" status = "experimental-compile-target" }
output "contract" { value = local }
