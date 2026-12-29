# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:wasm-wasi:model-route:06
# capability: model-route
# runtime: julia
# platform: wasm-wasi
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"model-route","status":"buildable-reference"}")
