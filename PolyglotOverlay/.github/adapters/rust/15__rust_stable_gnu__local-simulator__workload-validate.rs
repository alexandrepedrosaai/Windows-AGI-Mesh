// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-gnu:local-simulator:workload-validate:15
// capability: workload-validate
// runtime: rust-stable-gnu
// platform: local-simulator
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"workload-validate","status":"buildable-reference"}"#);}
