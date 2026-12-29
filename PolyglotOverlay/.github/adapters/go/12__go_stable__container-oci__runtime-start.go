// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:container-oci:runtime-start:12
// capability: runtime-start
// runtime: go-stable
// platform: container-oci
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"runtime-start","status":"buildable-reference"}`) }
