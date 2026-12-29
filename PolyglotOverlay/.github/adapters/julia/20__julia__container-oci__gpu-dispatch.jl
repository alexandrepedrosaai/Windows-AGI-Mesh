# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:container-oci:gpu-dispatch:20
# capability: gpu-dispatch
# runtime: julia
# platform: container-oci
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"gpu-dispatch","status":"buildable-reference"}")
