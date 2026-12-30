//! Application shell identity.
//!
//! The single command exposed to the TypeScript UI in this milestone.
//! It proves the frontend/backend bridge works and reports what the
//! shell is. It holds no state and performs no I/O.

use serde::Serialize;

#[derive(Serialize)]
pub struct ShellStatus {
    pub app_name: &'static str,
    pub app_version: &'static str,
    pub platform: &'static str,
    pub milestone: &'static str,
    pub shell_only: bool,
}

#[tauri::command]
pub fn shell_status() -> ShellStatus {
    ShellStatus {
        app_name: "Lythora",
        app_version: env!("CARGO_PKG_VERSION"),
        platform: std::env::consts::OS,
        milestone: "M0.6 shell preview",
        shell_only: true,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn shell_identity_is_lythora() {
        let status = shell_status();
        assert_eq!(status.app_name, "Lythora");
        assert!(status.shell_only);
        assert!(status.app_version.starts_with("0.1."));
    }
}
