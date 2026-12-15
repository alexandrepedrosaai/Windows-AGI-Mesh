# Generated Windows-AGI-Mesh polyglot adapter
# adapter: julia:julia:wasm-wasi:wsl-probe:22
# capability: wsl-probe
# runtime: julia
# platform: wasm-wasi
# status: buildable-reference
execute(value::Int)=value+1
@assert execute(1)==2
println(raw"{"family":"julia","capability":"wsl-probe","status":"buildable-reference"}")
