#!/usr/bin/env node
/**
 * Capture each slide from devops-vs-devsecops.html as high-res PNGs.
 * Uses Playwright (headless Chromium) for pixel-perfect rendering.
 */

import { chromium } from 'playwright';
import { createServer } from 'http';
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'fs';
import { join, dirname, extname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const HTML_PATH = join(__dirname, 'devops-vs-devsecops.html');
const OUT_DIR = join(__dirname, '.slide-captures');
const WIDTH = 1920;
const HEIGHT = 1080;
const SCALE = 2; // retina quality

if (!existsSync(OUT_DIR)) mkdirSync(OUT_DIR, { recursive: true });

// --- Start local HTTP server (Playwright loads fonts better over http) ---
const html = readFileSync(HTML_PATH, 'utf-8');
const server = createServer((_req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
  res.end(html);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const port = server.address().port;
const url = `http://127.0.0.1:${port}/`;

console.log(`Serving at ${url}`);
console.log(`Output: ${OUT_DIR}`);

// --- Launch browser ---
const browser = await chromium.launch({
  args: ['--no-sandbox', '--disable-setuid-sandbox'],
});
const context = await browser.newContext({
  viewport: { width: WIDTH, height: HEIGHT },
  deviceScaleFactor: SCALE,
  locale: 'vi-VN',
});
const page = await context.newPage();

// Navigate and wait for everything
await page.goto(url, { waitUntil: 'networkidle' });

// Wait for Google Fonts to load
await page.evaluate(() => document.fonts.ready);
// Extra settling time for font rendering + background animations
await page.waitForTimeout(1500);

// Count slides
const totalSlides = await page.evaluate(() => document.querySelectorAll('.slide').length);
console.log(`Found ${totalSlides} slides`);

// --- Capture each slide ---
for (let i = 0; i < totalSlides; i++) {
  // Activate slide i directly via JS (faster and more reliable than key events)
  await page.evaluate((idx) => {
    const slides = document.querySelectorAll('.slide');
    const bar = document.getElementById('bar');
    const cur = document.getElementById('cur');

    slides.forEach(s => s.classList.remove('active'));
    slides[idx].classList.add('active');
    if (bar) bar.style.width = ((idx + 1) / slides.length * 100) + '%';
    if (cur) cur.textContent = idx + 1;

    // Trigger counter animations on this slide
    if (typeof animateCounters === 'function') animateCounters();
  }, i);

  // Wait for CSS animation (slideIn: 700ms + stagger delays up to 600ms + buffer)
  await page.waitForTimeout(900);

  // Ensure we're on the right slide
  const activeIdx = await page.evaluate(() => {
    const slides = document.querySelectorAll('.slide');
    return Array.from(slides).findIndex(s => s.classList.contains('active'));
  });
  if (activeIdx !== i) {
    console.warn(`  [WARN] Slide ${i + 1} not active (got ${activeIdx + 1}), retrying...`);
    await page.evaluate((idx) => {
      document.querySelectorAll('.slide').forEach(s => s.classList.remove('active'));
      document.querySelectorAll('.slide')[idx].classList.add('active');
    }, i);
    await page.waitForTimeout(500);
  }

  // Screenshot filename: zero-padded index + first meaningful text
  const label = await page.evaluate((idx) => {
    const s = document.querySelectorAll('.slide')[idx];
    const h1 = s.querySelector('h1, h2');
    return h1 ? h1.textContent.trim().slice(0, 40).replace(/[/\\?%*:|"<> ]/g, '_') : `slide_${idx + 1}`;
  }, i);

  const pad = String(i + 1).padStart(2, '0');
  const filename = `${pad}_${label}.png`;
  const filepath = join(OUT_DIR, filename);

  // Capture the entire viewport (which now shows only the active slide)
  await page.screenshot({ path: filepath, type: 'png' });
  console.log(`  [${i + 1}/${totalSlides}] ${filename}`);
}

// --- Cleanup ---
await browser.close();
server.close();

// Write metadata for the PDF builder
const meta = { total: totalSlides, width: WIDTH, height: HEIGHT, scale: SCALE };
writeFileSync(join(OUT_DIR, '_meta.json'), JSON.stringify(meta, null, 2));
console.log(`\nDone. Captured ${totalSlides} slides to ${OUT_DIR}/`);
