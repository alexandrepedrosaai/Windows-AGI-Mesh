"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:azure:runtime-stop:13
capability: runtime-stop
runtime: cpython-3
platform: azure
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"runtime-stop","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
