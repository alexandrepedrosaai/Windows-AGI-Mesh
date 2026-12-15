# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-x64:edge-inference:24
# capability: edge-inference
# runtime: julia
# platform: windows-x64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"edge-inference","status":"buildable-reference"}")
