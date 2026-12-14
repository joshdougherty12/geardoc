// Locates a Blender executable without hard-coding a machine-specific path.
import { execFileSync } from 'node:child_process';
import { existsSync, readdirSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const MAC_BINARY = 'Contents/MacOS/Blender';

function fromSpotlight() {
  try {
    const out = execFileSync('mdfind', ["kMDItemCFBundleIdentifier == 'org.blenderfoundation.blender'"], {
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'ignore'],
    });
    return out.split('\n').filter(Boolean).map((app) => join(app, MAC_BINARY));
  } catch {
    return [];
  }
}

function fromPath() {
  try {
    const tool = process.platform === 'win32' ? 'where' : 'which';
    return execFileSync(tool, ['blender'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] })
      .split(/\r?\n/)
      .filter(Boolean);
  } catch {
    return [];
  }
}

function fromProgramFiles() {
  const base = join(process.env.ProgramFiles ?? 'C:\\Program Files', 'Blender Foundation');
  if (!existsSync(base)) return [];
  return readdirSync(base)
    .sort()
    .reverse()
    .map((dir) => join(base, dir, 'blender.exe'));
}

export function findBlender() {
  const candidates = [];
  if (process.env.BLENDER_BIN) candidates.push(process.env.BLENDER_BIN);
  if (process.platform === 'darwin') {
    candidates.push(
      join(root, '.tools/Blender.app', MAC_BINARY),
      join('/Applications/Blender.app', MAC_BINARY),
      join(homedir(), 'Applications/Blender.app', MAC_BINARY),
      ...fromSpotlight(),
    );
  } else if (process.platform === 'win32') {
    candidates.push(...fromProgramFiles());
  }
  candidates.push(...fromPath());

  const found = candidates.find((candidate) => existsSync(candidate));
  if (!found) {
    throw new Error(
      'Blender was not found. Install Blender 4.2 LTS or newer, or set BLENDER_BIN to the executable ' +
        '(macOS: /Applications/Blender.app/Contents/MacOS/Blender).',
    );
  }
  return found;
}
