//! Lythora Rust core.
//!
//! M0.6 shell preview: application lifecycle and one status command.
//! Playback, persistence, media-server, and FFmpeg work arrive in later
//! roadmap milestones, each under its own assignment.

mod shell;

use tauri::Builder;

pub fn run() {
    Builder::default()
        .plugin(tauri_plugin_opener::init())
        .invoke_handler(tauri::generate_handler![shell::shell_status])
        .run(tauri::generate_context!())
        .expect("error while running Lythora");
}
