# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:azure:container-probe:21
# capability: container-probe
# runtime: julia
# platform: azure
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"container-probe","status":"buildable-reference"}")
