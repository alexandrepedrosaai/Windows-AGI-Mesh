# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:linux-arm64-wsl:provenance-record:11
# capability: provenance-record
# runtime: julia
# platform: linux-arm64-wsl
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"provenance-record","status":"buildable-reference"}")
