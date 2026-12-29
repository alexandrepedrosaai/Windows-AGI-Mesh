# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:container-oci:failure-fallback:28
# capability: failure-fallback
# runtime: julia
# platform: container-oci
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"failure-fallback","status":"buildable-reference"}")
