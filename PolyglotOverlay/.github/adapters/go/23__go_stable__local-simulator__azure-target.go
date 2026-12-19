// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:local-simulator:azure-target:23
// capability: azure-target
// runtime: go-stable
// platform: local-simulator
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"azure-target","status":"buildable-reference"}`) }
