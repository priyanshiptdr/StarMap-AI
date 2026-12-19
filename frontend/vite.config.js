import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    port: 5173,
    proxy: {
      '/api': 'http://127.0.0.1:8000',
      '/upload-image': 'http://127.0.0.1:8000',
      '/detect-constellation': 'http://127.0.0.1:8000',
      '/constellation': 'http://127.0.0.1:8000',
      '/constellations': 'http://127.0.0.1:8000',
      '/download-report': 'http://127.0.0.1:8000',
      '/uploads': 'http://127.0.0.1:8000',
      '/reports': 'http://127.0.0.1:8000'
    }
  }
})
