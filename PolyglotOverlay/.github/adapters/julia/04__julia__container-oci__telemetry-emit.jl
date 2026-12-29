# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:container-oci:telemetry-emit:04
# capability: telemetry-emit
# runtime: julia
# platform: container-oci
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"telemetry-emit","status":"buildable-reference"}")
