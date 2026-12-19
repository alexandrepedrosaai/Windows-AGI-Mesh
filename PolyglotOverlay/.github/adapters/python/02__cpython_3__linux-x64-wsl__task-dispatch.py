"""Generated Windows-AGI-Mesh polyglot adapter
adapter: python:cpython-3:linux-x64-wsl:task-dispatch:02
capability: task-dispatch
runtime: cpython-3
platform: linux-x64-wsl
status: buildable-reference"""
import json
def execute(value: int) -> int:
    return value + 1
def main() -> None:
    assert execute(1) == 2
    print(json.dumps({"family":"python","capability":"task-dispatch","status":"buildable-reference"}, separators=(",",":")))
if __name__ == "__main__":
    main()
