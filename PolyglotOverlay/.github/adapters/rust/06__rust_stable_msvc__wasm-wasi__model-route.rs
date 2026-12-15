// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:wasm-wasi:model-route:06
// capability: model-route
// runtime: rust-stable-msvc
// platform: wasm-wasi
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"model-route","status":"buildable-reference"}"#);}
