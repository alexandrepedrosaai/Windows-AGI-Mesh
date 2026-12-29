// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-gnu:windows-arm64:security-policy:25
// capability: security-policy
// runtime: rust-stable-gnu
// platform: windows-arm64
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"security-policy","status":"buildable-reference"}"#);}
