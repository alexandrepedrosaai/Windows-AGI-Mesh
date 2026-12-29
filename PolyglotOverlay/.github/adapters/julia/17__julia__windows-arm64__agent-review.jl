# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-arm64:agent-review:17
# capability: agent-review
# runtime: julia
# platform: windows-arm64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"agent-review","status":"buildable-reference"}")
