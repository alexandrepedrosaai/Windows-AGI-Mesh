// Generated Windows-AGI-Mesh polyglot adapter
// adapter: swift:swift-native:container-oci:failure-fallback:28
// capability: failure-fallback
// runtime: swift-native
// platform: container-oci
// status: buildable-reference
import Foundation
func execute(_ value:Int)->Int{ value+1 }
precondition(execute(1)==2)
print("{\"family\":\"swift\",\"capability\":\"failure-fallback\",\"status\":\"buildable-reference\"}")
