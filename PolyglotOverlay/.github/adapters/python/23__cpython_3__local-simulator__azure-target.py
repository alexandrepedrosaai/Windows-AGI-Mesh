"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:local-simulator:azure-target:23
capability: azure-target
runtime: cpython-3
platform: local-simulator
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"azure-target","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
