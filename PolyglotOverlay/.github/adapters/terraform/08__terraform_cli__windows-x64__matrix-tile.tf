# Generated Windows-AGI-Mesh polyglot adapter
# adapter: terraform:terraform-cli:windows-x64:matrix-tile:08
# capability: matrix-tile
# runtime: terraform-cli
# platform: windows-x64
# status: experimental-compile-target
terraform { required_version = ">= 1.5.0" }
locals { adapter_id = "terraform-08" capability = "matrix-tile" status = "experimental-compile-target" }
output "contract" { value = local }
