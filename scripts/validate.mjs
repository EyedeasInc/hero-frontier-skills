#!/usr/bin/env node
// Repository checks for hero-frontier-skills. Run: node scripts/validate.mjs
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const errors = [];
const fail = (msg) => errors.push(msg);
const readJson = (p) => {
  try { return JSON.parse(readFileSync(join(root, p), 'utf8')); }
  catch (e) { fail(`${p}: cannot parse JSON (${e.message})`); return null; }
};

// 1. Catalogs exist, parse and list the same plugins.
const open = readJson('marketplace.json');
const claude = readJson('.claude-plugin/marketplace.json');
const codex = readJson('.agents/plugins/marketplace.json');
const names = (c, pick) => (c?.plugins ?? []).map(pick).sort().join(',');
if (open && claude && JSON.stringify(open) !== JSON.stringify(claude)) {
  fail('marketplace.json and .claude-plugin/marketplace.json differ; keep them identical');
}
if (claude && codex && names(claude, (p) => p.name) !== names(codex, (p) => p.name)) {
  fail('.agents/plugins/marketplace.json lists different plugins from .claude-plugin/marketplace.json');
}

// 2. Every catalog entry points at a plugin with a matching manifest.
const semver = /^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?$/;
for (const entry of claude?.plugins ?? []) {
  const dir = join(root, entry.source);
  const manifestPath = join(dir, '.claude-plugin', 'plugin.json');
  if (!existsSync(manifestPath)) { fail(`${entry.name}: missing ${relative(root, manifestPath)}`); continue; }
  const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'));
  if (manifest.name !== entry.name) fail(`${entry.name}: plugin.json name is "${manifest.name}"`);
  if (!semver.test(manifest.version ?? '')) fail(`${entry.name}: version "${manifest.version}" is not semver`);
  const codexEntry = codex?.plugins?.find((p) => p.name === entry.name);
  if (codexEntry && codexEntry.source?.path !== entry.source) fail(`${entry.name}: Codex catalog path differs`);

  // 3. Every skill has frontmatter with a name matching its folder and a description.
  const skillsDir = join(dir, 'skills');
  if (!existsSync(skillsDir)) continue;
  for (const skill of readdirSync(skillsDir)) {
    const skillDir = join(skillsDir, skill);
    if (!statSync(skillDir).isDirectory()) continue;
    const skillFile = join(skillDir, 'SKILL.md');
    if (!existsSync(skillFile)) { fail(`${entry.name}/${skill}: missing SKILL.md`); continue; }
    const text = readFileSync(skillFile, 'utf8');
    const fm = text.match(/^---\n([\s\S]*?)\n---/);
    if (!fm) { fail(`${entry.name}/${skill}: SKILL.md has no frontmatter`); continue; }
    const name = fm[1].match(/^name:\s*["']?([^"'\n]+)["']?\s*$/m)?.[1];
    if (name !== skill) fail(`${entry.name}/${skill}: frontmatter name is "${name}"`);
    if (!/^description:\s*\S/m.test(fm[1])) fail(`${entry.name}/${skill}: missing description`);
    // GitHub Copilot CLI refuses to load a skill whose description is over 1024 characters.
    const desc = fm[1].match(/^description:\s*(["']?)(.*)\1\s*$/m)?.[2] ?? '';
    if (desc.length > 1024) fail(`${entry.name}/${skill}: description is ${desc.length} characters; GitHub Copilot CLI allows at most 1024`);
  }
}

// 4. Plugins that declare an official base (upstream.json) follow the full layout:
//    three manifest copies that agree, a parseable upstream.json, a credits file,
//    graded evals for every skill, and no em or en dashes in their text.
const manifestKeys = ['name', 'version', 'description'];
const isoDate = /^\d{4}-\d{2}-\d{2}$/;
const dashPattern = /[–—]/;
const pricingFiles = new Map();
const textFiles = (d) => readdirSync(d).flatMap((f) => {
  const p = join(d, f);
  if (['.git', 'node_modules', '__pycache__'].includes(f)) return [];
  return statSync(p).isDirectory() ? textFiles(p) : [p];
}).filter((p) => /\.(md|json|py|mjs|js|yml|yaml|txt)$/.test(p));

for (const entry of claude?.plugins ?? []) {
  const dir = join(root, entry.source);
  const upstreamPath = join(dir, 'upstream.json');
  const claudeManifestPath = join(dir, '.claude-plugin', 'plugin.json');
  if (!existsSync(claudeManifestPath)) continue;
  const base = JSON.parse(readFileSync(claudeManifestPath, 'utf8'));

  // Manifest copies that exist must agree; plugins with upstream.json must have all three.
  for (const copy of ['.plugin/plugin.json', 'plugin.json'].map((p) => join(dir, p))) {
    if (!existsSync(copy)) {
      if (existsSync(upstreamPath)) fail(`${entry.name}: missing ${relative(root, copy)}`);
      continue;
    }
    const other = readJson(relative(root, copy));
    if (!other) continue;
    for (const k of manifestKeys) {
      if (other[k] !== base[k]) fail(`${entry.name}: ${relative(root, copy)} ${k} differs from .claude-plugin/plugin.json`);
    }
  }
  if (!existsSync(upstreamPath)) continue;

  const upstream = readJson(relative(root, upstreamPath));
  if (upstream) {
    if (!isoDate.test(upstream.checkedOn ?? '')) fail(`${entry.name}: upstream.json checkedOn must be YYYY-MM-DD`);
    const deps = [...(upstream.plugins ?? []), ...(upstream.mcpServers ?? [])];
    if (deps.length === 0) fail(`${entry.name}: upstream.json lists no plugins or mcpServers`);
    for (const d of deps) {
      if (!d.name || !d.source) fail(`${entry.name}: upstream.json entry needs name and source (${JSON.stringify(d).slice(0, 80)})`);
      if (!('testedVersion' in d)) fail(`${entry.name}: upstream.json entry "${d.name}" needs testedVersion (null for a hosted service)`);
    }
  }
  for (const f of ['AGENTS.md', 'README.md', 'references/community-credits.md']) {
    if (!existsSync(join(dir, f))) fail(`${entry.name}: missing ${f}`);
  }

  // Evals: every skill has evals/<plugin>/<skill>/evals.json with graded cases.
  const skillsDir = join(dir, 'skills');
  const skills = existsSync(skillsDir) ? readdirSync(skillsDir).filter((s) => statSync(join(skillsDir, s)).isDirectory()) : [];
  for (const skill of skills) {
    const evalRel = join('evals', entry.name, skill, 'evals.json');
    if (!existsSync(join(root, evalRel))) { fail(`${entry.name}/${skill}: missing ${evalRel}`); continue; }
    const ev = readJson(evalRel);
    if (!ev) continue;
    if (ev.skill_name !== skill) fail(`${evalRel}: skill_name is "${ev.skill_name}"`);
    if (!Array.isArray(ev.evals) || ev.evals.length < 2) fail(`${evalRel}: needs at least two evals`);
    for (const c of ev.evals ?? []) {
      if (!c.prompt || !Array.isArray(c.expected_points) || c.expected_points.length === 0) {
        fail(`${evalRel}: eval ${c.id ?? '?'} needs a prompt and expected_points`);
      }
    }
  }
  const evalRoot = join(root, 'evals', entry.name);
  if (existsSync(evalRoot)) {
    for (const s of readdirSync(evalRoot)) {
      if (statSync(join(evalRoot, s)).isDirectory() && !skills.includes(s)) fail(`evals/${entry.name}/${s}: no matching skill`);
    }
  }

  // Style: no em or en dashes in the plugin or its evals. Collect pricing files.
  for (const file of [...textFiles(dir), ...(existsSync(evalRoot) ? textFiles(evalRoot) : [])]) {
    readFileSync(file, 'utf8').split('\n').forEach((line, i) => {
      if (dashPattern.test(line)) fail(`${relative(root, file)}:${i + 1}: em or en dash; use a comma, colon or parentheses`);
    });
    if (file.endsWith('pricing.json')) {
      const pricing = readJson(relative(root, file));
      if (pricing) pricingFiles.set(relative(root, file), pricing);
    }
  }
}

// 5. A price that appears in more than one pricing.json must be identical everywhere.
const seenPrices = new Map();
for (const [file, pricing] of pricingFiles) {
  if (!isoDate.test(pricing.checkedOn ?? '')) fail(`${file}: checkedOn must be YYYY-MM-DD`);
  for (const [sku, item] of Object.entries(pricing.items ?? {})) {
    if (!item.source) fail(`${file}: ${sku} has no source URL`);
    const key = JSON.stringify([item.price, item.unit]);
    const prior = seenPrices.get(sku);
    if (prior && prior.key !== key) fail(`${file}: price for ${sku} differs from ${prior.file}`);
    if (!prior) seenPrices.set(sku, { key, file });
  }
}

// 6. No real environment URLs committed.
const allowedHosts = new Set(['contoso', 'org', 'yourorg', 'myorg', 'example', 'fabrikam', 'make']);
const walk = (d) => readdirSync(d).flatMap((f) => {
  const p = join(d, f);
  if (['.git', 'node_modules'].includes(f)) return [];
  return statSync(p).isDirectory() ? walk(p) : [p];
});
const urlPattern = /https?:\/\/([a-z0-9-]+)\.(crm\d*\.dynamics\.com|operations\.dynamics\.com|powerappsportals\.com|powerpages\.microsoft\.com)/gi;
for (const file of walk(root)) {
  if (!/\.(md|json|py|js|mjs|ts|yml|yaml|liquid|html|txt)$/.test(file)) continue;
  for (const m of readFileSync(file, 'utf8').matchAll(urlPattern)) {
    if (!allowedHosts.has(m[1].toLowerCase()) && !m[1].startsWith('your')) {
      fail(`${relative(root, file)}: possible real environment URL ${m[0]}`);
    }
  }
}

if (errors.length) {
  console.error(`Validation failed with ${errors.length} problem(s):`);
  for (const e of errors) console.error(`  - ${e}`);
  process.exit(1);
}
console.log('Validation passed.');
