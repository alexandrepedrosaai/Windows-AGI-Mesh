"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:wasm-wasi:capability-list:14
capability: capability-list
runtime: cpython-3
platform: wasm-wasi
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"capability-list","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
