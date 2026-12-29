# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-arm64:schema-validate:01
# capability: schema-validate
# runtime: julia
# platform: windows-arm64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"schema-validate","status":"buildable-reference"}")
