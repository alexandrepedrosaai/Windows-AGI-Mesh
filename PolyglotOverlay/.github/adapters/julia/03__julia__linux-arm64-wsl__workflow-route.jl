# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:linux-arm64-wsl:workflow-route:03
# capability: workflow-route
# runtime: julia
# platform: linux-arm64-wsl
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"workflow-route","status":"buildable-reference"}")
