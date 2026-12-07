/// <reference types="vitest" />
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';
import { VitePWA } from 'vite-plugin-pwa';

export default defineConfig({
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['icone.svg'],
      manifest: {
        name: 'Estudo Fatec',
        short_name: 'Fatec',
        description: 'Questões do Vestibular Fatec com revisão espaçada.',
        lang: 'pt-BR',
        start_url: '/',
        display: 'standalone',
        background_color: '#0f172a',
        theme_color: '#1e40af',
        icons: [
          { src: 'icone-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icone-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icone-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        // App (JS/CSS/HTML/fontes do KaTeX) fica pré-armazenado; o banco e as imagens entram no cache ao serem usados.
        globPatterns: ['**/*.{js,css,html,svg,png,woff2}'],
        globIgnores: ['questoes/**'],
        navigateFallback: '/index.html',
        runtimeCaching: [
          {
            urlPattern: ({ url }) => url.pathname.startsWith('/data/'),
            handler: 'StaleWhileRevalidate',
            options: { cacheName: 'banco', expiration: { maxEntries: 50 } },
          },
          {
            urlPattern: ({ url }) => url.pathname.startsWith('/questoes/'),
            handler: 'CacheFirst',
            options: { cacheName: 'imagens', expiration: { maxEntries: 1500 } },
          },
        ],
      },
    }),
  ],
  build: {
    rollupOptions: {
      output: { manualChunks: { katex: ['katex'], react: ['react', 'react-dom', 'react-router-dom'] } },
    },
  },
  test: {
    environment: 'node',
    include: ['src/**/*.test.ts'],
  },
});
