// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:windows-x64:edge-inference:24
// capability: edge-inference
// runtime: rust-stable-msvc
// platform: windows-x64
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"edge-inference","status":"buildable-reference"}"#);}
