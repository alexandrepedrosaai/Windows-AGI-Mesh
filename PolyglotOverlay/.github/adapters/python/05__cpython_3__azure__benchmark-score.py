"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:azure:benchmark-score:05
capability: benchmark-score
runtime: cpython-3
platform: azure
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"benchmark-score","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
