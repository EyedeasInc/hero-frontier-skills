#!/usr/bin/env node
// Repository checks for hero-skills. Run: node scripts/validate.mjs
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
  }
}

// 4. No real environment URLs committed.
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
