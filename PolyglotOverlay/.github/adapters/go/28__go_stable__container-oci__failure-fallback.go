// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:container-oci:failure-fallback:28
// capability: failure-fallback
// runtime: go-stable
// platform: container-oci
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"failure-fallback","status":"buildable-reference"}`) }
