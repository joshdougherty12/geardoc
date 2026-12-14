import { createReadStream, existsSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import react from '@vitejs/plugin-react';
import { defineConfig, type Plugin } from 'vite';

const root = dirname(fileURLToPath(import.meta.url));

/**
 * Serves the Draco decoder that ships inside `three` at `<base>draco/`.
 *
 * DRACOLoader fetches its decoder by fixed file name from a directory, so the
 * files cannot go through the normal hashed-asset pipeline. Emitting them here
 * keeps the decoder version locked to the installed `three` and keeps the app
 * fully self-hosted (no CDN), which GitHub Pages and offline use both need.
 */
function dracoDecoder(): Plugin {
  const dir = join(root, 'node_modules/three/examples/jsm/libs/draco/gltf');
  const files: Record<string, string> = {
    'draco_decoder.wasm': 'application/wasm',
    'draco_wasm_wrapper.js': 'text/javascript',
    'draco_decoder.js': 'text/javascript',
  };
  return {
    name: 'f150:draco-decoder',
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const name = req.url?.split('?')[0]?.match(/\/draco\/([\w.]+)$/)?.[1];
        const type = name ? files[name] : undefined;
        if (!name || !type) return next();
        const file = join(dir, name);
        if (!existsSync(file)) return next();
        res.setHeader('Content-Type', type);
        createReadStream(file).pipe(res);
      });
    },
    generateBundle() {
      for (const name of Object.keys(files)) {
        this.emitFile({ type: 'asset', fileName: `draco/${name}`, source: readFileSync(join(dir, name)) });
      }
    },
  };
}

export default defineConfig({
  // Relative base: the same build works at https://<user>.github.io/<repo>/,
  // at a custom domain root, and from `vite preview`.
  base: './',
  plugins: [react(), dracoDecoder()],
  build: {
    target: 'es2022',
    sourcemap: true,
    chunkSizeWarningLimit: 1200,
  },
});
