# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:local-simulator:azure-target:23
# capability: azure-target
# runtime: julia
# platform: local-simulator
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"azure-target","status":"buildable-reference"}")
