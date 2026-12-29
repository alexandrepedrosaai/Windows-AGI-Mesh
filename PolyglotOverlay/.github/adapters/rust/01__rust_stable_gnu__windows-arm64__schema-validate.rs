// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-gnu:windows-arm64:schema-validate:01
// capability: schema-validate
// runtime: rust-stable-gnu
// platform: windows-arm64
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"schema-validate","status":"buildable-reference"}"#);}
