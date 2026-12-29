# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-arm64:security-policy:25
# capability: security-policy
# runtime: julia
# platform: windows-arm64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"security-policy","status":"buildable-reference"}")
