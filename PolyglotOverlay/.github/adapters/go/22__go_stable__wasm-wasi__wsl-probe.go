// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:wasm-wasi:wsl-probe:22
// capability: wsl-probe
// runtime: go-stable
// platform: wasm-wasi
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"wsl-probe","status":"buildable-reference"}`) }
