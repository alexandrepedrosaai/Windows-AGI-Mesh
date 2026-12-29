// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-gnu:azure:runtime-stop:13
// capability: runtime-stop
// runtime: rust-stable-gnu
// platform: azure
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"runtime-stop","status":"buildable-reference"}"#);}
