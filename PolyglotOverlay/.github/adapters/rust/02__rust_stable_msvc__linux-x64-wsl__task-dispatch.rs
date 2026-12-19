// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:linux-x64-wsl:task-dispatch:02
// capability: task-dispatch
// runtime: rust-stable-msvc
// platform: linux-x64-wsl
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"task-dispatch","status":"buildable-reference"}"#);}
