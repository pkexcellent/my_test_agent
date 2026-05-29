import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const projectRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const manifestPath = path.join(projectRoot, 'src', 'manifest.json');

function main() {
  const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'));
  console.log(manifest.name);
  console.log(manifest.description);
}

main();
