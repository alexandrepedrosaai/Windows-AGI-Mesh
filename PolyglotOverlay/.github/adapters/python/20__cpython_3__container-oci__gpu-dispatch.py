"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:container-oci:gpu-dispatch:20
capability: gpu-dispatch
runtime: cpython-3
platform: container-oci
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"gpu-dispatch","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
