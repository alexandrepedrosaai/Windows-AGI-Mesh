// Generated Windows-AGI-Mesh polyglot adapter
// adapter: go:go-stable:azure:benchmark-score:05
// capability: benchmark-score
// runtime: go-stable
// platform: azure
// status: buildable-reference
package main
import "fmt"
func execute(v int) int { return v+1 }
func main() { if execute(1)!=2 { panic("contract") }; fmt.Println(`{"family":"go","capability":"benchmark-score","status":"buildable-reference"}`) }
