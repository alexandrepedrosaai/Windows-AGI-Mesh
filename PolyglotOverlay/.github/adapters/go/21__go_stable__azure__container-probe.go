// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:azure:container-probe:21
// capability: container-probe
// runtime: go-stable
// platform: azure
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"container-probe","status":"buildable-reference"}`) }
