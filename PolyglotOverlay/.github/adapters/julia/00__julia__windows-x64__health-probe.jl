# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-x64:health-probe:00
# capability: health-probe
# runtime: julia
# platform: windows-x64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"health-probe","status":"buildable-reference"}")
