// Generated Windows-AGI-Mesh polyglot adapter
// adapter: rust:rust-stable-gnu:linux-arm64-wsl:provenance-record:11
// capability: provenance-record
// runtime: rust-stable-gnu
// platform: linux-arm64-wsl
// status: buildable-reference
fn execute(value:i32)->i32{value+1}
fn main(){assert_eq!(execute(1),2);println!(r#"{"family":"rust","capability":"provenance-record","status":"buildable-reference"}"#);}
