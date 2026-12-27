//! Small helpers shared by the playground binaries.
//!
//! `greet` intentionally mirrors `../greet.py` so the same idea can be
//! compared across the Python and Rust versions.

/// Return a friendly greeting, defaulting to "world".
pub fn greet(name: &str) -> String {
    let name = name.trim();
    let name = if name.is_empty() { "world" } else { name };
    format!("Hello, {name}!")
}

#[cfg(test)]
mod tests {
    use super::greet;

    #[test]
    fn greets_by_name() {
        assert_eq!(greet("Rik"), "Hello, Rik!");
    }

    #[test]
    fn defaults_to_world_when_blank() {
        assert_eq!(greet("  "), "Hello, world!");
    }
}
