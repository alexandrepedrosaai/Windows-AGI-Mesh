# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:wasm-wasi:capability-list:14
# capability: capability-list
# runtime: julia
# platform: wasm-wasi
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"capability-list","status":"buildable-reference"}")
