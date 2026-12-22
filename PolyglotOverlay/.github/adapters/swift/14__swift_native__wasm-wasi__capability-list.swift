// Generated Windows-AGI-Mesh polyglot adapter
// adapter: swift:swift-native:wasm-wasi:capability-list:14
// capability: capability-list
// runtime: swift-native
// platform: wasm-wasi
// status: buildable-reference
import Foundation
func execute(_ value:Int)->Int{ value+1 }
precondition(execute(1)==2)
print("{\"family\":\"swift\",\"capability\":\"capability-list\",\"status\":\"buildable-reference\"}")
