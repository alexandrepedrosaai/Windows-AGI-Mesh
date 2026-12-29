"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:wasm-wasi:wsl-probe:22
capability: wsl-probe
runtime: cpython-3
platform: wasm-wasi
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"wsl-probe","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
