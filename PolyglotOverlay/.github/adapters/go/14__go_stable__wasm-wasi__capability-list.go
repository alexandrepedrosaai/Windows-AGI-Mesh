// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:wasm-wasi:capability-list:14
// capability: capability-list
// runtime: go-stable
// platform: wasm-wasi
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"capability-list","status":"buildable-reference"}`) }
