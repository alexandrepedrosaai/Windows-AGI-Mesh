"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:container-oci:runtime-start:12
capability: runtime-start
runtime: cpython-3
platform: container-oci
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"runtime-start","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
