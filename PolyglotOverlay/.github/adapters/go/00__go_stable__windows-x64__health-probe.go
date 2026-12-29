// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:windows-x64:health-probe:00
// capability: health-probe
// runtime: go-stable
// platform: windows-x64
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"health-probe","status":"buildable-reference"}`) }
