# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-x64:agent-plan:16
# capability: agent-plan
# runtime: julia
# platform: windows-x64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"agent-plan","status":"buildable-reference"}")
