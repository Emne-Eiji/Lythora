/**
 * Lythora shell preview (M0.6).
 *
 * This is the first runnable desktop shell: a window, an identity, and
 * one working command round-trip between the TypeScript UI and the
 * Rust core. It intentionally has no playback, persistence, library,
 * or network features. Those arrive under the M0.4 roadmap (M2 and
 * later), each under its own assignment.
 */

import { invoke } from "@tauri-apps/api/core";

interface ShellStatus {
  app_name: string;
  app_version: string;
  platform: string;
  milestone: string;
  shell_only: boolean;
}

const root = document.getElementById("app");

if (!root) {
  throw new Error("Lythora: root element #app is missing from index.html");
}

root.innerHTML = `
  <main class="shell">
    <h1 class="shell__title">Lythora</h1>
    <p class="shell__tagline">A minimalist, elegant, and practical desktop video player.</p>
    <p class="shell__note">Early runnable shell preview (M0.6). Playback is not implemented yet.</p>
    <dl class="shell__facts" id="facts" hidden>
      <div><dt>Backend</dt><dd data-field="platform">...</dd></div>
      <div><dt>Version</dt><dd data-field="app_version">...</dd></div>
      <div><dt>Milestone</dt><dd data-field="milestone">...</dd></div>
    </dl>
    <p class="shell__error" id="error" role="alert" hidden></p>
  </main>
`;

const facts = root.querySelector<HTMLElement>("#facts");
const errorBox = root.querySelector<HTMLElement>("#error");

async function loadStatus(): Promise<void> {
  try {
    const status = await invoke<ShellStatus>("shell_status");
    if (!facts) return;
    facts.hidden = false;
    facts
      .querySelector('[data-field="platform"]')
      ?.replaceChildren(status.platform);
    facts
      .querySelector('[data-field="app_version"]')
      ?.replaceChildren(status.app_version);
    facts
      .querySelector('[data-field="milestone"]')
      ?.replaceChildren(status.milestone);
  } catch (error) {
    if (errorBox) {
      errorBox.hidden = false;
      errorBox.textContent = `Backend unavailable: ${String(error)}`;
    }
  }
}

void loadStatus();
