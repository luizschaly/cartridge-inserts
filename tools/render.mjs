// Usage: node tools/render.mjs <scene.json> <out.png>
// scene.json: {"view": "insert"|"box", "parts": [{"stl", "color", "roughness", "metalness", "offset"}]}
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
const [scenePath, png] = process.argv.slice(2);
const scene = JSON.parse(fs.readFileSync(scenePath, 'utf8'));
const parts = scene.parts.map(p => ({ ...p, b64: fs.readFileSync(p.stl).toString('base64') }));
const here = path.dirname(fileURLToPath(import.meta.url));
const browser = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=angle', '--use-angle=swiftshader'] });
const page = await browser.newPage();
await page.goto('file://' + path.join(here, 'render.html'));
await page.waitForFunction(() => window.ready);
const url = await page.evaluate(([p, v]) => window.renderScene(p, v, 1000, 700), [parts, scene.view || 'insert']);
fs.writeFileSync(png, Buffer.from(url.split(',')[1], 'base64'));
await browser.close();
