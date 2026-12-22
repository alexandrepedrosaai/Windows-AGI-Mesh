// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:container-oci:gpu-dispatch:20
// capability: gpu-dispatch
// runtime: go-stable
// platform: container-oci
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"gpu-dispatch","status":"buildable-reference"}`) }
