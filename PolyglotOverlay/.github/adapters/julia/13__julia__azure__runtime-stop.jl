# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:azure:runtime-stop:13
# capability: runtime-stop
# runtime: julia
# platform: azure
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"runtime-stop","status":"buildable-reference"}")
