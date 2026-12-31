import { execFileSync } from 'node:child_process';
import assert from 'node:assert/strict';
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { addBookingDialog } from '../nonhome_design.mjs';
import { fileURLToPath } from 'node:url';
const cwd = fileURLToPath(new URL('../', import.meta.url));
const steps = [
  ['python3', ['scripts/build_social_library.py']],
  ['python3', ['scripts/build_buyer_verification_guides.py']],
  ['python3', ['scripts/build_operating_calculators.py']],
  ['python3', ['scripts/refresh_comparison_intent.py']],
  [process.execPath, ['build_public.mjs']],
  ['python3', ['scripts/commercial-comparisons.py', 'public']],
  [process.execPath, ['scripts/instrument-conversions.mjs', 'public', 'preserve-home']],
  [process.execPath, ['scripts/repair-index-discovery.mjs', 'public']],
  ['python3', ['scripts/curate-indexing.py', 'public']],
  ['python3', ['scripts/build-decision-worksheets.py', 'public']],
  ['python3', ['scripts/sync-site-index.py', 'public']],
  [process.execPath, ['scripts/contextual-crosslinks.cjs', 'public']],
  ['python3', ['scripts/apply-social-videos.py', 'public']],
  ['python3', ['scripts/apply-provider-research.py', 'public']],
  ['python3', ['scripts/build_buyer_questions.py', 'public']],
  ['python3', ['scripts/apply_editorial_depth.py', 'public']],
  ['python3', ['scripts/test-social-provider-content.py', 'public']],
  [process.execPath, ['scripts/brand-check.mjs', 'public']],
  ['python3', ['scripts/check-social-library.py', 'public']],
  ['python3', ['scripts/apply-verified-sitemap-dates.py', 'public']],
  ['python3', ['scripts/auto-internal-links.py', 'public', 'www.bnbaccelerator.com']],
  ['python3', ['scripts/check-production-seo.py', 'public']],
  ['python3', ['scripts/check-comparison-intent.py', 'public']],
  ['python3', ['scripts/check-recent-editorial.py', 'public']],
];
for (const [command, args] of steps) {
  execFileSync(command, args, { cwd, stdio: 'inherit' });
}

// Add tracking after the release steps have generated all public pages.
const trackingScript = '<script async src="https://app.gofunnel.ai/api/tracking/script/3c81cada-af81-4c8e-baa9-ced599fde7f0"></script>';
const publicDir = join(cwd, 'public');
let trackedPages = 0;
for (const entry of await readdir(publicDir, { recursive: true, withFileTypes: true })) {
  if (!entry.isFile() || !entry.name.endsWith('.html')) continue;
  const path = join(entry.parentPath, entry.name);
  const source = await readFile(path, 'utf8');
  let html = source;
  // Pages generated after the shared design pass still need the booking dialog.
  if (path !== join(publicDir, 'apply', 'index.html') && !html.includes('id="bnb-application"') &&
      /<a\b[^>]*\bhref=["'](?:https:\/\/www\.bnbaccelerator\.com)?\/apply\/?(?:[?#][^"']*)?["']/i.test(html)) {
    html = addBookingDialog(html, { includeTheme: true });
  }
  const head = html.match(/<head\b[^>]*>[\s\S]*?<\/head>/i)?.[0];
  assert.ok(head, `Missing HTML head in ${path}`);
  if (!head.includes(trackingScript)) {
    html = html.replace(/<\/head>/i, closingTag => `${trackingScript}\n${closingTag}`);
  }
  if (html !== source) await writeFile(path, html);
  trackedPages++;
}
console.log(`GoFunnel tracking included in ${trackedPages} public HTML pages.`);
