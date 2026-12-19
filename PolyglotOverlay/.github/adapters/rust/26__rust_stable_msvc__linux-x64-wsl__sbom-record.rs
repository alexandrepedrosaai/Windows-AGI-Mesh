// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-msvc:linux-x64-wsl:sbom-record:26
// capability: sbom-record
// runtime: rust-stable-msvc
// platform: linux-x64-wsl
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"sbom-record","status":"buildable-reference"}"#);}
