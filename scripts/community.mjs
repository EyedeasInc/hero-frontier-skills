#!/usr/bin/env node
// Builds COMMUNITY.md from every plugins/<plugin>/references/community-credits.md,
// the community roll in README.md (between <!-- community:roll --> markers) and the
// "Community knowledge in this plugin" section in every plugin README (between
// <!-- community:plugin --> markers, inserted before the first "## " heading if missing).
//
//   node scripts/community.mjs          write COMMUNITY.md and the READMEs
//   node scripts/community.mjs --check  fail if any of them is out of date
//
// Short "what we drew on" phrases are cut from the credits table automatically; to word
// one by hand, add it to scripts/community-summaries.json as "<plugin>/<Name>": "phrase".
//
// Credits tables use the columns: Name | Type | Status | What we drew on |
// (optional Where it is used |) Source | License | Checked.
// Type is Person, Team, Organization, Project or Maintainer (Maintainer rows,
// this repository itself, are left out). Status holds only MVP or employer
// details that the credits file states.
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const check = process.argv.includes('--check');
const errors = [];

const TYPES = ['Person', 'Team', 'Organization', 'Project', 'Maintainer'];
const SECTIONS = [
  { title: 'People', types: ['Person', 'Team'] },
  { title: 'Companies', types: ['Organization'] },
  { title: 'Open source projects', types: ['Project'] },
];
// Microsoft documentation is cited in each credits file; this page is about community work.
const isDocs = (url) => /^https?:\/\/(learn|docs)\.microsoft\.com\//i.test(url);

const plugins = readdirSync(join(root, 'plugins'))
  .filter((p) => existsSync(join(root, 'plugins', p, 'references', 'community-credits.md')))
  .sort();

const entries = new Map();
const pluginRows = new Map(); // plugin -> rows in table order (no Maintainer rows)
for (const plugin of plugins) {
  pluginRows.set(plugin, []);
  const rel = `plugins/${plugin}/references/community-credits.md`;
  const lines = readFileSync(join(root, rel), 'utf8').split('\n');
  let header = null;
  lines.forEach((line, i) => {
    if (!line.startsWith('|')) { header = null; return; }
    if (/^\|[-:| ]+\|$/.test(line)) return;
    const cells = line.trim().slice(1, -1).split('|').map((c) => c.trim());
    if (!header) {
      if (cells[0] === 'Name') {
        header = cells;
        for (const col of ['Type', 'Status', 'Source']) {
          if (!header.includes(col)) errors.push(`${rel}:${i + 1}: credits table needs a ${col} column`);
        }
      } else if (/^(Author|Project)$/.test(cells[0])) {
        errors.push(`${rel}:${i + 1}: credits table must start with Name | Type | Status`);
      }
      return;
    }
    if (cells.length !== header.length) {
      errors.push(`${rel}:${i + 1}: row has ${cells.length} cells, header has ${header.length}`);
      return;
    }
    const row = Object.fromEntries(header.map((h, k) => [h, cells[k]]));
    if (!TYPES.includes(row.Type)) {
      errors.push(`${rel}:${i + 1}: Type "${row.Type}" must be one of ${TYPES.join(', ')}`);
      return;
    }
    if (row.Type === 'Maintainer') return;
    pluginRows.get(plugin).push(row);
    const key = row.Name.toLowerCase();
    const entry = entries.get(key) ?? { name: row.Name, type: row.Type, status: [], links: new Map(), plugins: new Set() };
    if (entry.type !== row.Type) errors.push(`${rel}:${i + 1}: ${row.Name} is "${row.Type}" here and "${entry.type}" elsewhere`);
    if (row.Status && !entry.status.includes(row.Status)) entry.status.push(row.Status);
    for (const m of row.Source.matchAll(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g)) {
      const url = m[2];
      if (isDocs(url) || entry.links.has(url)) continue;
      entry.links.set(url, m[1].replace(/`/g, '').replace(/^"(.*)"$/, '$1'));
    }
    entry.plugins.add(plugin);
    entries.set(key, entry);
  });
}

const all = [...entries.values()];
const byName = (a, b) => a.name.localeCompare(b.name, 'en', { sensitivity: 'base' });
const pluginLink = (p) => `[${p}](plugins/${p})`;
const count = (types) => all.filter((e) => types.includes(e.type)).length;

const out = [];
out.push('# Community');
out.push('');
out.push('Hero Frontier Skills stands on work that people in the Microsoft community chose to share in public: blog posts, talks, labs, open source tools and AI skills. Thank you to everyone listed here. Each plugin paraphrases what it uses, follows Microsoft Learn where advice differs, and links back to the original (see [KNOWLEDGE_POLICY.md](KNOWLEDGE_POLICY.md)).');
out.push('');
const n = (k, one, many) => `${k} ${k === 1 ? one : many}`;
out.push(`This page lists ${n(count(['Person']), 'person', 'people')}, ${n(count(['Team']), 'team', 'teams')}, ${n(count(['Organization']), 'company', 'companies')} and ${n(count(['Project']), 'open source project', 'open source projects')} credited across ${plugins.length} plugins. Status (MVP, employer) appears only where a plugin's credits file states it. What each plugin took from each source is in that plugin's \`references/community-credits.md\`.`);
out.push('');
out.push('If you are listed and want your credit changed or removed, open an issue.');
out.push('');
out.push('<!-- Generated by scripts/community.mjs from plugins/*/references/community-credits.md. Do not edit by hand. -->');
for (const section of SECTIONS) {
  const list = all.filter((e) => section.types.includes(e.type)).sort(byName);
  if (!list.length) continue;
  out.push('');
  out.push(`## ${section.title}`);
  out.push('');
  for (const e of list) {
    const status = e.status.length ? ` (${e.status.join('; ')})` : '';
    const work = [...e.links].map(([url, text]) => `[${text}](${url})`).join('; ');
    const used = [...e.plugins].sort().map(pluginLink).join(', ');
    out.push(`- **${e.name}**${status}. Plugins: ${used}.${work ? ` Work cited: ${work}.` : ''}`);
  }
}
out.push('');
const community = out.join('\n');

// Markers: <!-- name --> ... <!-- /name -->. Replace the block, or insert it with `insert`.
const esc = (t) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const upsert = (text, name, body, insert) => {
  const block = `<!-- ${name} -->\n${body}\n<!-- /${name} -->`;
  const re = new RegExp(`<!-- ${esc(name)} -->\\n[\\s\\S]*?<!-- /${esc(name)} -->`);
  if (re.test(text)) return text.replace(re, () => block);
  return insert ? insert(text, block) : null;
};
const beforeFirstH2 = (text, block) => {
  const i = text.search(/^## /m);
  return i < 0 ? `${text.trimEnd()}\n\n${block}\n` : `${text.slice(0, i)}${block}\n\n${text.slice(i)}`;
};

// The link that best represents a person: a profile if one is cited, else the first work.
const mainLink = (links) => {
  const list = [...links];
  return (list.find(([, text]) => /profile/i.test(text)) ?? list[0])?.[0];
};
const linkName = (name, url) => (url ? `[${name}](${url})` : name);
const isMvp = (e) => e.status.some((s) => /\bMVP\b/.test(s));

// README roll: every person, team, company and project, grouped.
const roll = [
  { title: 'Microsoft MVPs', pick: (e) => ['Person', 'Team'].includes(e.type) && isMvp(e) },
  { title: 'Practitioners and partners', pick: (e) => ['Person', 'Team', 'Organization'].includes(e.type) && !isMvp(e) },
  { title: 'Open source projects', pick: (e) => e.type === 'Project' },
].map(({ title, pick }) => {
  const list = all.filter(pick).sort(byName).map((e) => linkName(e.name, mainLink(e.links)));
  return list.length ? `**${title} (${list.length}):** ${list.join(', ')}.` : null;
}).filter(Boolean);
roll.push(`What each plugin drew on, with every source linked: [COMMUNITY.md](COMMUNITY.md).`);
const readmePath = join(root, 'README.md');
const readme = readFileSync(readmePath, 'utf8');
const newReadme = upsert(readme, 'community:roll', roll.join('\n\n'));
if (newReadme === null) errors.push('README.md: missing the <!-- community:roll --> markers in the Community section');

// Plugin READMEs: who this plugin draws on, with a short phrase each.
const summariesPath = join(root, 'scripts', 'community-summaries.json');
const summaries = existsSync(summariesPath) ? JSON.parse(readFileSync(summariesPath, 'utf8')) : {};
const usedSummaries = new Set();
const shorten = (text) => {
  let t = text.replace(/\*\*/g, '').replace(/\s+/g, ' ').trim();
  t = t.split(/(?::\s|;\s|\.\s|\s\(|\.$)/)[0].trim();
  const words = t.split(' ');
  if (words.length > 20) {
    const cut = words.slice(0, 20).join(' ');
    const comma = cut.lastIndexOf(',');
    t = comma > 20 ? cut.slice(0, comma) : cut;
  }
  return t.replace(/[,.]$/, '');
};
const pluginSection = (plugin) => {
  const merged = new Map();
  for (const row of pluginRows.get(plugin)) {
    const key = row.Name.toLowerCase();
    const links = [...row.Source.matchAll(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g)]
      .map((m) => [m[2], m[1]]).filter(([url]) => !isDocs(url));
    const item = merged.get(key) ?? { name: row.Name, type: row.Type, status: [], links: [], drew: [] };
    if (row.Status && !item.status.includes(row.Status)) item.status.push(row.Status);
    item.links.push(...links);
    const override = summaries[`${plugin}/${row.Name}`];
    if (override) usedSummaries.add(`${plugin}/${row.Name}`);
    const phrase = override ?? shorten(row['What we drew on'] ?? '');
    if (phrase && !item.drew.includes(phrase)) item.drew.push(phrase);
    merged.set(key, item);
  }
  const lines = ['## Community knowledge in this plugin', ''];
  if (!merged.size) {
    lines.push('This plugin draws on Microsoft documentation and Microsoft\'s official plugins only.');
  } else {
    lines.push('This plugin builds on public work that these people and projects chose to share. Thank you.');
    lines.push('');
    for (const item of merged.values()) {
      const url = mainLink(new Map(item.links.map(([u, t]) => [u, t]))) ?? item.links[0]?.[0];
      const status = item.status.length ? ` (${item.status.join('; ')})` : '';
      const drew = item.drew.join('; ');
      lines.push(`- ${linkName(item.name, url)}${status}${drew ? `: ${drew}.` : '.'}`);
    }
  }
  lines.push('');
  lines.push('Sources, licenses and where each idea is used: [references/community-credits.md](references/community-credits.md). Everyone credited across Hero Frontier Skills: [COMMUNITY.md](../../COMMUNITY.md).');
  return lines.join('\n');
};
const pluginReadmes = new Map();
for (const plugin of plugins) {
  const path = join(root, 'plugins', plugin, 'README.md');
  if (!existsSync(path)) continue;
  const text = readFileSync(path, 'utf8');
  pluginReadmes.set(path, [text, upsert(text, 'community:plugin', pluginSection(plugin), beforeFirstH2)]);
}
for (const key of Object.keys(summaries)) {
  if (!usedSummaries.has(key)) errors.push(`scripts/community-summaries.json: "${key}" matches no credits row`);
}

if (errors.length) {
  console.error(`Community page failed with ${errors.length} problem(s):`);
  for (const e of errors) console.error(`  - ${e}`);
  process.exit(1);
}

const communityPath = join(root, 'COMMUNITY.md');
const current = existsSync(communityPath) ? readFileSync(communityPath, 'utf8') : '';
const rel = (p) => p.slice(root.length);
if (check) {
  const stale = [];
  if (current !== community) stale.push('COMMUNITY.md');
  if (readme !== newReadme) stale.push('README.md');
  for (const [path, [before, after]] of pluginReadmes) if (before !== after) stale.push(rel(path));
  if (stale.length) {
    console.error(`Out of date: ${stale.join(', ')}. Run: node scripts/community.mjs`);
    process.exit(1);
  }
  console.log('COMMUNITY.md, the README community roll and the plugin community sections are up to date.');
} else {
  writeFileSync(communityPath, community);
  writeFileSync(readmePath, newReadme);
  for (const [path, [, after]] of pluginReadmes) writeFileSync(path, after);
  console.log(`Wrote COMMUNITY.md (${all.length} entries), the README community roll and ${pluginReadmes.size} plugin sections.`);
}
