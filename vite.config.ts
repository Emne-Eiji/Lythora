import { defineConfig } from "vite";

/**
 * Vite configuration for the Lythora shell preview.
 *
 * The frontend is a plain TypeScript single-page app with no framework
 * (M0.4 target architecture). Development server listens on the fixed
 * port Tauri expects (1420) and is strict about it so `tauri dev`
 * never silently falls back to a different port.
 */
export default defineConfig({
  clearScreen: false,
  server: {
    port: 1420,
    strictPort: true,
    watch: {
      ignored: ["**/src-tauri/**"],
    },
  },
});
