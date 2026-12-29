# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:windows-x64:matrix-tile:08
# capability: matrix-tile
# runtime: julia
# platform: windows-x64
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"matrix-tile","status":"buildable-reference"}")
