// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:wasm-wasi:wsl-probe:22
// capability: wsl-probe
// runtime: rust-stable-msvc
// platform: wasm-wasi
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"wsl-probe","status":"buildable-reference"}"#);}
