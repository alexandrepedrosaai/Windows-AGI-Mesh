# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:local-simulator:workload-validate:15
# capability: workload-validate
# runtime: julia
# platform: local-simulator
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"workload-validate","status":"buildable-reference"}")
