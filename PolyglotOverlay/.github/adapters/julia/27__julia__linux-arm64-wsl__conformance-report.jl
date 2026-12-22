# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:linux-arm64-wsl:conformance-report:27
# capability: conformance-report
# runtime: julia
# platform: linux-arm64-wsl
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"conformance-report","status":"buildable-reference"}")
