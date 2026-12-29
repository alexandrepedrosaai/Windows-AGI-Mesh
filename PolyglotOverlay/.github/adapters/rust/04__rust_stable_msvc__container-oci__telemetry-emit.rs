// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:container-oci:telemetry-emit:04
// capability: telemetry-emit
// runtime: rust-stable-msvc
// platform: container-oci
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"telemetry-emit","status":"buildable-reference"}"#);}
