// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:wasm-wasi:capability-list:14
// capability: capability-list
// runtime: rust-stable-msvc
// platform: wasm-wasi
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"capability-list","status":"buildable-reference"}"#);}
