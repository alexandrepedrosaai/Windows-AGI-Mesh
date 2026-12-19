// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:windows-arm64:security-policy:25
// capability: security-policy
// runtime: go-stable
// platform: windows-arm64
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"security-policy","status":"buildable-reference"}`) }
