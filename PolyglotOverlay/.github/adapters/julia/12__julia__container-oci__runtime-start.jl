# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:container-oci:runtime-start:12
# capability: runtime-start
# runtime: julia
# platform: container-oci
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"runtime-start","status":"buildable-reference"}")
