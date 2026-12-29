# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:local-simulator:vector-reduce:07
# capability: vector-reduce
# runtime: julia
# platform: local-simulator
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"vector-reduce","status":"buildable-reference"}")
