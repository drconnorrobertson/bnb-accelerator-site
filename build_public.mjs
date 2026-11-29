import { optimizeSearchIntent } from './scripts/search-intent.mjs';
// Deploy only public site output. Generator inputs and editorial records stay in Git.
import { readdir, mkdir, copyFile, rm, readFile, writeFile, access } from 'node:fs/promises';
import { dirname, extname, join, relative } from 'node:path';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
execFileSync('python3', ['test_profile_dates.py'], {stdio: 'inherit'});
execFileSync('python3', ['scripts/upgrade_tools.py'], {stdio: 'inherit'});
execFileSync('python3', ['scripts/build_tools_hub.py'], {stdio: 'inherit'});
execFileSync('python3', ['_gen/refresh_buyer_intent.py'], {stdio: 'inherit'});
execFileSync('python3', ['_gen/expand_review_evidence.py'], {stdio: 'inherit'});
execFileSync('python3', ['scripts/build_proformas.py'], {stdio: 'inherit'});
execFileSync('python3', ['scripts/build_tracker_proformas.py'], {stdio: 'inherit'});
import { normalizeResourceLinks, resourceRoutes } from './resource_links.mjs';
import { normalizePerformanceDisclosures } from './performance_disclosures.mjs';
import { addMetaPixel } from './meta_pixel.mjs';
import { normalizeNonhomeSeo } from './nonhome_seo.mjs';
import { normalizeNonhomeDesign } from './nonhome_design.mjs';
import { optimizeBlogBuyerIntent } from './blog_buyer_intent.mjs';
import { expandPreclosingKeywords } from './preclosing_keywords.mjs';
const root = process.cwd();
// Keep the investor library discoverable after generators rebuild the core sitemap.
const libraryUrl = 'https://www.bnbaccelerator.com/resources/str-investor-library/';
const coreMapPath = join(root, 'sitemap-core.xml');
const coreMap = await readFile(coreMapPath, 'utf8');
if (!coreMap.includes(libraryUrl)) {
 const closingTag = coreMap.match(/<\/((?:\w+:)?)urlset>/);
 assert.ok(closingTag, 'Core sitemap must have a urlset element');
 const prefix = closingTag[1];
 await writeFile(coreMapPath, coreMap.replace(closingTag[0], `<${prefix}url><${prefix}loc>${libraryUrl}</${prefix}loc><${prefix}lastmod>2026-10-09</${prefix}lastmod></${prefix}url>${closingTag[0]}`));
}
assert.ok((await readFile(coreMapPath, 'utf8')).includes(libraryUrl), 'Investor library missing from sitemap');

// Stamp pages after the generators have finished writing the core sitemap.
const updatedCoreRoutes = new Set([
 '/design/',
 '/buy-a-short-term-rental/',
 '/buy-a-short-term-rental/vendor-quote-comparison/',
]);
const generatedCore = await readFile(coreMapPath, 'utf8');
const revisedCore = generatedCore.replace(/<url>[\s\S]*?<\/url>/g, entry => {
 const route = entry.match(/<loc>https:\/\/www\.bnbaccelerator\.com([^<]+)<\/loc>/)?.[1];
 if (!updatedCoreRoutes.has(route)) return entry;
 const revision = '2026-11-29';
 const previous = entry.match(/<lastmod>([^<]+)<\/lastmod>/);
 return previous
  ? entry.replace(previous[0], '<lastmod>' + (previous[1] > revision ? previous[1] : revision) + '</lastmod>')
  : entry.replace('</loc>', '</loc><lastmod>' + revision + '</lastmod>');
});
await writeFile(coreMapPath, revisedCore);

const out = join(root, 'public');
const publicExtensions = new Set(['.html', '.css', '.js', '.svg', '.jpg', '.jpeg', '.png', '.webp', '.gif', '.avif', '.ico', '.woff', '.woff2', '.ttf', '.eot', '.pdf', '.mp4', '.webm']);
const publicRootFiles = new Set(['robots.txt', 'llms.txt', 'sitemap.xml', 'sitemap-core.xml', 'sitemap-investor-guides.xml', 'sitemap-field-guides.xml', 'sitemap-operating-tools.xml', 'sitemap-blog.xml', 'sitemap-scenarios.xml', 'sitemap-markets.xml', 'sitemap-proof.xml', 'sitemap-providers.xml', 'sitemap-proformas.xml', 'c745eff13e89424cb1ed10f69adea860.txt', 'sitemap-content.xml']);
for (const route of resourceRoutes.values()) await access(join(root, route, 'index.html'));
await rm(out, { recursive: true, force: true });
let copied = 0;
async function walk(directory) {
 for (const entry of await readdir(directory, { withFileTypes: true })) {
  if (entry.name.startsWith('.') || entry.name.startsWith('_') || ['public', 'node_modules', 'docs'].includes(entry.name)) continue;
  const source = join(directory, entry.name);
  if (entry.isDirectory()) { await walk(source); continue; }
  if (!entry.isFile()) continue;
  const path = relative(root, source);
  if (!publicExtensions.has(extname(source)) && !publicRootFiles.has(path) && path !== 'assets/operating-calculators.mjs' && path !== 'assets/review-evidence/deal-entry-fields.csv' && path !== 'assets/longform-batch06/connectivity.csv' && path !== 'assets/longform-batch13/feedback.csv' && path !== 'assets/longform-batch22/listing.csv' && path !== 'assets/airbnb-pricing-tool-test.csv' && path !== 'assets/airbnb-pricing-tool-rollback.csv' && path !== 'assets/longform-batch44/fictional-rating-counts.csv') continue;
  const target = join(out, path);
  await mkdir(dirname(target), { recursive: true });
  if (extname(source) === '.html') {
    await writeFile(target, optimizeSearchIntent(expandPreclosingKeywords(addMetaPixel(normalizePerformanceDisclosures(normalizeResourceLinks(normalizeNonhomeDesign(optimizeBlogBuyerIntent(normalizeNonhomeSeo(await readFile(source, 'utf8'), path), path), path)), path)), path), path));
  } else {
    await copyFile(source, target);
  }
  copied++;
 }
}
await walk(root);
// This small, above-the-fold stylesheet should not cost the homepage a second
// blocking CSS request. Keep the asset as the single source for all its rules.
const homePath = join(out, 'index.html');
const homeHtml = await readFile(homePath, 'utf8');
const shortcutCss = await readFile(join(out, 'assets/buyer-discovery.v1.css'), 'utf8');
const shortcutLink = /<link\b[^>]*href="\/assets\/buyer-discovery\.v1\.css(?:\?[^"]*)?"[^>]*>/g;
assert.equal([...homeHtml.matchAll(shortcutLink)].length, 1, 'Homepage needs one shortcut stylesheet');
assert.ok(!/<\/style/i.test(shortcutCss), 'Shortcut CSS must not close its style element');
await writeFile(homePath, homeHtml.replace(shortcutLink, () => '<style id="buyer-discovery-critical">' + shortcutCss + '</style>'));

for (const required of ['index.html', '404.html', 'apply/index.html', 'assets/main.js', 'assets/operating-calculators.mjs', 'assets/style.min.css', 'assets/longform-batch06/connectivity.csv', 'assets/longform-batch22/listing.csv', 'assets/longform-batch44/fictional-rating-counts.csv', 'assets/airbnb-pricing-tool-test.csv', 'assets/airbnb-pricing-tool-rollback.csv', ...publicRootFiles]) await access(join(out, required));
for (const forbidden of ['_gen/client_faq_source.json', '_gen/deals.json', 'README.md', 'build_public.mjs', 'vercel.json']) {
 let exists = true;
 try { await access(join(out, forbidden)); } catch { exists = false; }
 assert.equal(exists, false, `Internal file leaked: ${forbidden}`);
}
const sitemapFiles = [...publicRootFiles].filter(name => name.startsWith('sitemap-'));
let urls = 0;
for (const file of sitemapFiles) {
 const xml = await readFile(join(out, file), 'utf8');
 for (const [, location] of xml.matchAll(/<(?:\w+:)?loc>(.*?)<\/(?:\w+:)?loc>/g)) {
  const path = new URL(location).pathname;
  await access(join(out, path, 'index.html'));
  urls++;
 }
}
console.log(`Public build: ${copied} files; all ${urls} sitemap routes present; internal records excluded.`);
execFileSync('python3', ['test_profile_dates.py', 'public'], {stdio: 'inherit'});
