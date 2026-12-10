import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { normalizeNonhomeSeo } from './nonhome_seo.mjs';
const home = readFileSync('index.html', 'utf8');
assert.equal(normalizeNonhomeSeo(home, 'index.html'), home);
const scenario = 'scenarios/hilton-head-island-sc/four-bedroom-group-stay/remote-operations/index.html';
const result = normalizeNonhomeSeo(readFileSync(scenario, 'utf8'), scenario);
assert.match(result, /BreadcrumbList/);
assert.match(result, /Before using this model to buy/);
assert.match(result, /href="\/scenarios\/hilton-head-island-sc\/"/);
assert.doesNotMatch(result, /for run the home/);
assert.equal(normalizeNonhomeSeo(result, scenario), result, 'normalizer must be idempotent');
const site = 'https://www.bnbaccelerator.com';
const readPublic = path => readFileSync(join('public', path), 'utf8');
const sitemapLocations = xml => [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(([, url]) => new URL(url));
const indexedRoutes = new Set();
for (const sitemap of sitemapLocations(readPublic('sitemap.xml'))) {
  assert.equal(sitemap.origin, site, `Unexpected sitemap origin: ${sitemap.href}`);
  const owners = sitemapLocations(readPublic(sitemap.pathname));
  assert(owners.length > 0, `Empty sitemap: ${sitemap.pathname}`);
  for (const owner of owners) {
    assert.equal(owner.origin, site, `Unexpected page origin: ${owner.href}`);
    indexedRoutes.add(owner.pathname);
  }
}
assert(indexedRoutes.has('/'), 'Home must be in the production sitemap');

// Exact production route groups are allowed to shrink, but cannot gain new routes.
const known = JSON.parse(readFileSync('scripts/known-production-metadata-collisions.json', 'utf8'));
function addMetadata(groups, value, path) {
  if (!groups.has(value)) groups.set(value, []);
  groups.get(value).push(path);
}

function checkDuplicateGroups(groups, baseline, label) {
  const knownGroupByPath = new Map();
  for (const group of baseline) {
    assert(group.length > 1, `Known ${label} collision requires at least two routes`);
    for (const path of group) {
      assert(!knownGroupByPath.has(path), `Repeated ${label} collision baseline path: ${path}`);
      knownGroupByPath.set(path, group);
    }
  }
  for (const paths of groups.values()) {
    if (paths.length < 2) continue;
    const original = knownGroupByPath.get(paths[0]);
    assert(original && paths.every(path => knownGroupByPath.get(path) === original),
      `New or enlarged duplicate ${label}: ${paths.sort().join(', ')}`);
  }
}

const titleGroups = new Map(), descriptionGroups = new Map(), routes = new Set();
function collectRoutes(dir) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) collectRoutes(path);
    else if (entry.name === 'index.html') routes.add('/' + path.slice(7, -10));
  }
}
collectRoutes('public');

for (const path of indexedRoutes) {
  const html = readPublic(join(path, 'index.html'));
  const title = html.match(/<title>(.*?)<\/title>/is)?.[1];
  const description = html.match(/<meta name="description" content="([^"]*)"/i)?.[1];
  assert(title?.trim(), `Missing title: ${path}`);
  assert(description?.trim(), `Missing description: ${path}`);
  addMetadata(titleGroups, title, path);
  addMetadata(descriptionGroups, description, path);
  for (const [, json] of html.matchAll(/<script[^>]*type="application\/ld\+json"[^>]*>(.*?)<\/script>/gs)) {
    assert.doesNotThrow(() => JSON.parse(json), `Invalid JSON-LD: ${path}`);
  }
  if (path === '/') continue;
  assert(html.includes('BreadcrumbList'), `Missing breadcrumb: ${path}`);
  for (const [, url] of html.matchAll(/href="(\/[^"?#]*)(?:[?#][^"]*)?"/g)) {
    assert(url.endsWith('/') || !routes.has(url + '/'), `Noncanonical internal link in ${path}: ${url}`);
  }
}

checkDuplicateGroups(titleGroups, known.titles, 'title');
checkDuplicateGroups(descriptionGroups, known.descriptions, 'description');
console.log(`PASS: ${indexedRoutes.size} sitemap routes, no new metadata collisions, valid JSON-LD, non-home breadcrumbs, canonical internal links, idempotence and homepage exclusion.`);
