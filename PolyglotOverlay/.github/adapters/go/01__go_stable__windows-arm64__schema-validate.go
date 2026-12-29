// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:windows-arm64:schema-validate:01
// capability: schema-validate
// runtime: go-stable
// platform: windows-arm64
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"schema-validate","status":"buildable-reference"}`) }
