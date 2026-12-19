// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:linux-x64-wsl:task-dispatch:02
// capability: task-dispatch
// runtime: go-stable
// platform: linux-x64-wsl
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"task-dispatch","status":"buildable-reference"}`) }
