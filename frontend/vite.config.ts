import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // Needed inside Docker on Windows: file changes are detected by polling
    watch: { usePolling: true, interval: 300 },
  },
})
