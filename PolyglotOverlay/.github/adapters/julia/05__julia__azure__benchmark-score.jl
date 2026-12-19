# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:azure:benchmark-score:05
# capability: benchmark-score
# runtime: julia
# platform: azure
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"benchmark-score","status":"buildable-reference"}")
