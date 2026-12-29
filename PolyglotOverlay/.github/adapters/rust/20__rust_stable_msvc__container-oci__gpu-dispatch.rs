// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:container-oci:gpu-dispatch:20
// capability: gpu-dispatch
// runtime: rust-stable-msvc
// platform: container-oci
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"gpu-dispatch","status":"buildable-reference"}"#);}
