# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:azure:deterministic-selftest:29
# capability: deterministic-selftest
# runtime: julia
# platform: azure
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"deterministic-selftest","status":"buildable-reference"}")
