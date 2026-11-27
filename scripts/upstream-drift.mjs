#!/usr/bin/env node
// Upstream drift check: compares the testedVersion of every Microsoft dependency in
// plugins/*/upstream.json with the latest published version.
//
//   node scripts/upstream-drift.mjs                    print a table
//   node scripts/upstream-drift.mjs --json             print JSON
//   node scripts/upstream-drift.mjs --markdown <file>  also write a Markdown report
//
// Sources it understands (entries with testedVersion null are skipped):
//   owner/repo               plugin manifest on the default branch, read from
//                            <path>/.claude-plugin/plugin.json, then <path>/plugin.json,
//                            then <path>/.plugin/plugin.json; if none exists, the latest
//                            GitHub release, then the newest tag
//   npm:<package>            npm registry
//   pypi:<package>           PyPI
//   vscode-marketplace:<id>  Visual Studio Code Marketplace
// EyedeasInc/hero-frontier-skills (this repository) is skipped. GITHUB_TOKEN is used when set.
// Network errors are reported in the table and never fail the run. When GITHUB_OUTPUT
// is set, writes attention=true if anything is newer or not found.
import { readFileSync, writeFileSync, readdirSync, existsSync, appendFileSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const args = process.argv.slice(2);
const asJson = args.includes('--json');
const mdIndex = args.indexOf('--markdown');
const mdFile = mdIndex >= 0 ? args[mdIndex + 1] : null;
if (mdIndex >= 0 && !mdFile) { console.error('--markdown needs a file path'); process.exit(2); }
const HERO = 'EyedeasInc/hero-frontier-skills';
const token = process.env.GITHUB_TOKEN;
const isRepo = (s) => /^[\w.-]+\/[\w.-]+$/.test(s ?? '');

// Collect entries from every array in every upstream.json.
const rows = [];
for (const plugin of readdirSync(join(root, 'plugins')).sort()) {
  const file = join(root, 'plugins', plugin, 'upstream.json');
  if (!existsSync(file)) continue;
  const upstream = JSON.parse(readFileSync(file, 'utf8'));
  for (const [section, list] of Object.entries(upstream)) {
    if (!Array.isArray(list)) continue;
    for (const d of list) {
      if (!d?.source || d.testedVersion == null || d.source === HERO) continue;
      const kind = isRepo(d.source) ? 'github' : (d.source.match(/^(npm|pypi|vscode-marketplace):/)?.[1] ?? null);
      if (!kind) continue;
      rows.push({ plugin, section, name: d.name, source: d.source, path: d.path ?? '.', kind, tested: String(d.testedVersion) });
    }
  }
}

// Versions: strip a leading v, compare numeric parts, a release beats its prereleases.
const parse = (v) => {
  const m = String(v).trim().replace(/^v/i, '').match(/^(\d+(?:\.\d+)*)(.*)$/);
  return m ? { nums: m[1].split('.').map(Number), pre: m[2].replace(/^[-.]/, '') } : null;
};
const compare = (a, b) => {
  const x = parse(a); const y = parse(b);
  if (!x || !y) return String(a) === String(b) ? 0 : NaN;
  for (let i = 0; i < Math.max(x.nums.length, y.nums.length); i++) {
    const d = (x.nums[i] ?? 0) - (y.nums[i] ?? 0);
    if (d) return Math.sign(d);
  }
  if (x.pre === y.pre) return 0;
  if (!x.pre) return 1;
  if (!y.pre) return -1;
  return x.pre.localeCompare(y.pre, 'en', { numeric: true });
};
const isPre = (v) => Boolean(parse(v)?.pre);
const newest = (list) => list.filter((v) => parse(v)).sort(compare).at(-1);

class NotFound extends Error {}
const get = async (url, { json = true, github = false, ...opts } = {}) => {
  const headers = { 'User-Agent': 'hero-frontier-skills-upstream-drift', ...(opts.headers ?? {}) };
  if (github && token) headers.Authorization = `Bearer ${token}`;
  const res = await fetch(url, { ...opts, headers, signal: AbortSignal.timeout(20000) });
  if (res.status === 404) throw new NotFound(url);
  if (!res.ok) throw new Error(`HTTP ${res.status} from ${new URL(url).host}`);
  return json ? res.json() : res.text();
};

const lookups = new Map();
const lookup = (row) => {
  const key = `${row.kind}|${row.source}|${row.path}|${isPre(row.tested)}`;
  if (!lookups.has(key)) lookups.set(key, resolve(row));
  return lookups.get(key);
};

async function resolve({ kind, source, path, tested }) {
  if (kind === 'github') {
    const prefix = path && path !== '.' ? `${path.replace(/^\.\/|\/$/g, '')}/` : '';
    for (const manifest of ['.claude-plugin/plugin.json', 'plugin.json', '.plugin/plugin.json']) {
      try {
        const json = await get(`https://raw.githubusercontent.com/${source}/HEAD/${prefix}${manifest}`, { github: true });
        if (json.version) return { latest: String(json.version), via: `${prefix}${manifest}`, manifestName: json.name };
      } catch (e) { if (!(e instanceof NotFound)) throw e; }
    }
    try {
      const rel = await get(`https://api.github.com/repos/${source}/releases/latest`, { github: true });
      return { latest: rel.tag_name, via: 'latest release' };
    } catch (e) { if (!(e instanceof NotFound)) throw e; }
    try {
      const tags = await get(`https://api.github.com/repos/${source}/tags?per_page=100`, { github: true });
      const tag = newest(tags.map((t) => t.name));
      if (tag) return { latest: tag, via: 'newest tag' };
    } catch (e) { if (!(e instanceof NotFound)) throw e; }
    return { latest: null, via: `no manifest at ${prefix || './'}, no release or tag` };
  }
  if (kind === 'npm') {
    const pkg = source.slice(4);
    const json = await get(`https://registry.npmjs.org/${pkg.replace('/', '%2F')}`, { headers: { Accept: 'application/vnd.npm.install-v1+json' } });
    const tags = json['dist-tags'] ?? {};
    // A prerelease was tested: compare against the newest of all dist-tags.
    const latest = isPre(tested) ? newest(Object.values(tags)) : tags.latest;
    return { latest, via: isPre(tested) ? 'npm dist-tags' : 'npm latest' };
  }
  if (kind === 'pypi') {
    const pkg = source.slice(5);
    const json = await get(`https://pypi.org/pypi/${pkg}/json`);
    const latest = isPre(tested) ? newest(Object.keys(json.releases ?? {})) : json.info?.version;
    return { latest, via: 'PyPI' };
  }
  if (kind === 'vscode-marketplace') {
    const id = source.split(':')[1];
    const json = await get('https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json;api-version=3.0-preview.1' },
      // 0x1 versions, 0x10 version properties (to tell pre-release versions apart).
      body: JSON.stringify({ filters: [{ criteria: [{ filterType: 7, value: id }], pageSize: 1 }], flags: 0x1 | 0x10 }),
    });
    const ext = json.results?.[0]?.extensions?.[0];
    if (!ext) return { latest: null, via: 'VS Code Marketplace' };
    const preRelease = (v) => (v.properties ?? []).some((p) => p.key === 'Microsoft.VisualStudio.Code.PreRelease' && p.value === 'true');
    const versions = (ext.versions ?? []).filter((v) => !preRelease(v)).map((v) => v.version);
    return { latest: newest(versions) ?? null, via: 'VS Code Marketplace (release channel)' };
  }
  return { latest: null, via: 'unsupported source' };
}

await Promise.all(rows.map(async (row) => {
  try {
    const r = await lookup(row);
    row.latest = r.latest;
    row.via = r.via;
    if (!r.latest) row.status = 'not found or renamed';
    else {
      const c = compare(r.latest, row.tested);
      row.status = c > 0 ? 'newer available' : c === 0 ? 'current' : c < 0 ? 'current (tested is ahead)' : 'cannot compare';
    }
    if (r.manifestName && r.manifestName !== row.name) row.note = `manifest name is "${r.manifestName}"`;
  } catch (e) {
    row.latest = null;
    row.via = '';
    row.status = e instanceof NotFound ? 'not found or renamed' : `network error: ${e.cause?.code ?? e.message}`;
  }
}));

const attention = rows.filter((r) => r.status === 'newer available' || r.status === 'not found or renamed');
const errors = rows.filter((r) => r.status.startsWith('network error'));
const dep = (r) => `${r.name} (${r.source}${r.kind === 'github' && r.path !== '.' ? `/${r.path}` : ''})`;
const today = new Date().toISOString().slice(0, 10);

if (process.env.GITHUB_OUTPUT) appendFileSync(process.env.GITHUB_OUTPUT, `attention=${attention.length > 0}\n`);

if (mdFile) {
  const table = (list) => [
    '| Plugin | Microsoft dependency | Tested | Latest | Status |',
    '|---|---|---|---|---|',
    ...list.map((r) => `| ${r.plugin} | \`${r.name}\` (${r.source}) | ${r.tested} | ${r.latest ?? ''} | ${r.status}${r.note ? `; ${r.note}` : ''} |`),
  ].join('\n');
  const md = [
    '# Upstream drift report',
    '',
    `Checked ${today} by \`scripts/upstream-drift.mjs\` against each plugin's \`upstream.json\`: ${rows.length} entries, ${attention.length} need attention, ${errors.length} could not be checked.`,
    '',
    'When a dependency has a newer version, re-run that plugin\'s evals against it, then raise `testedVersion` and `checkedOn` in its `upstream.json`.',
    '',
    '## Needs attention',
    '',
    attention.length ? table(attention) : 'Nothing is newer or missing.',
    ...(errors.length ? ['', '## Could not be checked', '', table(errors)] : []),
    '',
    '<details><summary>All entries</summary>',
    '',
    table(rows),
    '',
    '</details>',
    '',
  ].join('\n');
  writeFileSync(mdFile, md);
}

if (asJson) {
  console.log(JSON.stringify({ checkedOn: today, attention: attention.length, errors: errors.length, entries: rows }, null, 2));
} else {
  const head = ['Plugin', 'Microsoft dependency', 'Tested', 'Latest', 'Status'];
  const data = rows.map((r) => [r.plugin, dep(r), r.tested, r.latest ?? '', r.status + (r.note ? ` (${r.note})` : '')]);
  const widths = head.map((h, i) => Math.max(h.length, ...data.map((d) => d[i].length)));
  const line = (cells) => cells.map((c, i) => c.padEnd(widths[i])).join('  ').trimEnd();
  console.log(line(head));
  console.log(line(widths.map((w) => '-'.repeat(w))));
  for (const d of data) console.log(line(d));
  console.log(`\n${rows.length} entries checked: ${attention.length} need attention, ${errors.length} could not be checked.`);
}
