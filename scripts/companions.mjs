#!/usr/bin/env node
// Writes the "Install alongside" section of every plugin README (between
// <!-- companions --> markers) from that plugin's upstream.json: Microsoft plugins
// with their Claude Code install commands, MCP servers with their links, and Hero
// companion plugins from this marketplace.
//
//   node scripts/companions.mjs            write the README sections
//   node scripts/companions.mjs --check    fail if any section is out of date
//   node scripts/companions.mjs --refresh  re-read each upstream repo's
//                                          .claude-plugin/marketplace.json into
//                                          scripts/upstream-marketplaces.json, then write
//
// Marketplace names come only from scripts/upstream-marketplaces.json, so writing and
// checking work offline. A plugin whose marketplace name or plugin entry is not
// confirmed there gets a link to its repository instead of a guessed command.
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const check = process.argv.includes('--check');
const refresh = process.argv.includes('--refresh');
const HERO = 'EyedeasInc/hero-frontier-skills';
const cachePath = join(root, 'scripts', 'upstream-marketplaces.json');
const isRepo = (s) => /^[\w.-]+\/[\w.-]+$/.test(s ?? '');
const errors = [];

const plugins = readdirSync(join(root, 'plugins'))
  .filter((p) => existsSync(join(root, 'plugins', p, 'upstream.json')))
  .sort();
const upstreams = new Map(plugins.map((p) => [p, JSON.parse(readFileSync(join(root, 'plugins', p, 'upstream.json'), 'utf8'))]));

let cache = existsSync(cachePath) ? JSON.parse(readFileSync(cachePath, 'utf8')) : { repos: {} };

if (refresh) {
  const repos = new Set();
  for (const u of upstreams.values()) for (const d of u.plugins ?? []) if (isRepo(d.source) && d.source !== HERO) repos.add(d.source);
  const headers = { 'User-Agent': 'hero-frontier-skills-companions' };
  const next = { checkedOn: new Date().toISOString().slice(0, 10), note: 'Claude Code marketplace name and plugin names read from each repository\'s .claude-plugin/marketplace.json on the default branch. Refresh with: node scripts/companions.mjs --refresh', repos: {} };
  for (const repo of [...repos].sort()) {
    const url = `https://raw.githubusercontent.com/${repo}/HEAD/.claude-plugin/marketplace.json`;
    try {
      const res = await fetch(url, { headers });
      if (res.status === 404) { next.repos[repo] = { marketplace: null }; continue; }
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const json = await res.json();
      next.repos[repo] = { marketplace: json.name ?? null, plugins: (json.plugins ?? []).map((p) => p.name).sort() };
    } catch (e) {
      console.error(`${repo}: could not read marketplace (${e.message}); keeping the cached entry`);
      if (cache.repos?.[repo]) next.repos[repo] = cache.repos[repo];
    }
  }
  cache = next;
  writeFileSync(cachePath, `${JSON.stringify(cache, null, 2)}\n`);
  console.log(`Wrote scripts/upstream-marketplaces.json (${Object.keys(cache.repos).length} repositories).`);
}

const mcpLink = (source) => {
  if (/^npm:/.test(source)) {
    const pkg = source.slice(4);
    return `[${pkg}](https://www.npmjs.com/package/${pkg}) (npm)`;
  }
  if (isRepo(source)) return `[${source}](https://github.com/${source})`;
  if (/^https?:\/\//.test(source) && !/[<>]/.test(source)) return `[${source.replace(/^https?:\/\//, '')}](${source})`;
  return `\`${source}\``;
};

const section = (plugin, upstream) => {
  const deps = upstream.plugins ?? [];
  const microsoft = deps.filter((d) => d.source !== HERO);
  const hero = deps.filter((d) => d.source === HERO);
  const lines = ['## Install alongside', '', `Generated from [upstream.json](upstream.json), which records the version each one was tested with.`];

  if (microsoft.length) {
    const byMarketplace = new Map();
    const unconfirmed = [];
    for (const d of microsoft) {
      const entry = isRepo(d.source) ? cache.repos?.[d.source] : null;
      if (isRepo(d.source) && !entry) errors.push(`plugins/${plugin}/upstream.json: ${d.source} is not in scripts/upstream-marketplaces.json. Run: node scripts/companions.mjs --refresh`);
      if (entry?.marketplace && entry.plugins?.includes(d.name)) {
        const list = byMarketplace.get(d.source) ?? { name: entry.marketplace, plugins: [] };
        list.plugins.push(d.name);
        byMarketplace.set(d.source, list);
      } else {
        unconfirmed.push(d);
      }
    }
    lines.push('', '**Microsoft plugins.** In Claude Code:');
    if (byMarketplace.size) {
      lines.push('', '```text');
      for (const [repo, { name, plugins: names }] of byMarketplace) {
        lines.push(`/plugin marketplace add ${repo}`);
        for (const n of names) lines.push(`/plugin install ${n}@${name}`);
      }
      lines.push('```');
    }
    if (unconfirmed.length) {
      lines.push('', 'No Claude Code marketplace entry is confirmed for these, so follow each project\'s own setup:', '');
      for (const d of unconfirmed) {
        let link = d.source;
        if (isRepo(d.source)) link = `[${d.source}](https://github.com/${d.source})`;
        else if (/^vscode-marketplace:/.test(d.source)) {
          const id = d.source.split(':')[1];
          link = `[${id}](https://marketplace.visualstudio.com/items?itemName=${id}) (Visual Studio Code Marketplace)`;
        }
        lines.push(`- \`${d.name}\`: ${link}`);
      }
    }
  }

  const mcp = upstream.mcpServers ?? [];
  if (mcp.length) {
    lines.push('', '**MCP servers:**', '');
    for (const m of mcp) lines.push(`- \`${m.name}\`: ${mcpLink(m.source)}`);
  }

  if (hero.length) {
    lines.push('', '**Hero companion plugins** from this marketplace:', '', '```text');
    for (const d of hero) lines.push(`/plugin install ${d.name}@hero-frontier-skills`);
    lines.push('```');
  }
  return lines.join('\n');
};

const esc = (t) => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const NAME = 'companions';
const stale = [];
const writes = [];
for (const [plugin, upstream] of upstreams) {
  const rel = `plugins/${plugin}/README.md`;
  const path = join(root, rel);
  if (!existsSync(path)) continue;
  const text = readFileSync(path, 'utf8');
  const block = `<!-- ${NAME} -->\n${section(plugin, upstream)}\n<!-- /${NAME} -->`;
  const re = new RegExp(`<!-- ${esc(NAME)} -->\\n[\\s\\S]*?<!-- /${esc(NAME)} -->`);
  let next;
  if (re.test(text)) {
    next = text.replace(re, () => block);
  } else {
    // First run: place it right after the Install section, before the next "## " heading.
    const install = text.search(/^## Install\s*$/m);
    if (install < 0) { errors.push(`${rel}: no "## Install" section to place Install alongside after`); continue; }
    const after = text.slice(install + 1).search(/^## /m);
    next = after < 0
      ? `${text.trimEnd()}\n\n${block}\n`
      : `${text.slice(0, install + 1 + after)}${block}\n\n${text.slice(install + 1 + after)}`;
  }
  if (next !== text) {
    stale.push(rel);
    writes.push([path, next]);
  }
}

if (errors.length) {
  console.error(`Install alongside failed with ${errors.length} problem(s):`);
  for (const e of [...new Set(errors)]) console.error(`  - ${e}`);
  process.exit(1);
}
if (check) {
  if (stale.length) {
    console.error(`Out of date: ${stale.join(', ')}. Run: node scripts/companions.mjs`);
    process.exit(1);
  }
  console.log('Install alongside sections are up to date.');
} else {
  for (const [path, next] of writes) writeFileSync(path, next);
  console.log(`Install alongside: updated ${stale.length} of ${upstreams.size} plugin READMEs.`);
}
