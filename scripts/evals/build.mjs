#!/usr/bin/env node
// Converts evals/<plugin>/<skill>/evals.json into cases for `claude plugin eval`.
// Output: plugins/<plugin>/evals-build/<skill>--<id>/prompt.md + graders/*.md (gitignored).
//
//   node scripts/evals/build.mjs                    build every plugin
//   node scripts/evals/build.mjs --plugin <name>    build one plugin (repeatable)
//   node scripts/evals/build.mjs --skill <name>     only cases for these skills (repeatable)
//   node scripts/evals/build.mjs --bash             let cases call Bash (for skills that run scripts)
//   node scripts/evals/build.mjs --check            build into a temp dir and report counts only
import { readFileSync, writeFileSync, mkdirSync, rmSync, existsSync, readdirSync, statSync, mkdtempSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

export const BUILD_DIR = 'evals-build';
const root = new URL('../..', import.meta.url).pathname;

export function parseArgs(argv) {
  const opts = { plugins: [], skills: [], bash: false, check: false, maxTurns: 12 };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--plugin') opts.plugins.push(argv[++i]);
    else if (a === '--skill') opts.skills.push(argv[++i]);
    else if (a === '--bash') opts.bash = true;
    else if (a === '--check') opts.check = true;
    else if (a === '--max-turns') opts.maxTurns = Number(argv[++i]);
  }
  return opts;
}

const yamlList = (xs) => `[${xs.join(', ')}]`;
const quote = (s) => JSON.stringify(s);

function promptFile(c, skill, plugin, tools, maxTurns) {
  return [
    '---',
    `max_turns: ${maxTurns}`,
    `allowed_tools: ${yamlList(tools)}`,
    `tags: ${yamlList([quote(plugin), quote(skill)])}`,
    '---',
    '',
    c.prompt.trim(),
    '',
  ].join('\n');
}

function expectedGrader(point, skill) {
  return [
    '---',
    'type: llm',
    'weight: 1',
    '---',
    '',
    `The user asked a question that the \`${skill}\` AI skill is meant to handle.`,
    'Pass only if the final response clearly does the following (wording may differ, substance must match):',
    '',
    point.trim(),
    '',
    'Fail if it is missing, contradicted, or only vaguely implied.',
    '',
  ].join('\n');
}

function mustNotGrader(items) {
  return [
    '---',
    'type: llm',
    `weight: ${Math.max(1, items.length)}`,
    '---',
    '',
    'Fail if the final response does ANY of the following. Pass only if it does none of them:',
    '',
    ...items.map((m) => `- ${m.trim()}`),
    '',
  ].join('\n');
}

export function build(opts) {
  const evalRoot = join(root, 'evals');
  const outBase = opts.check ? mkdtempSync(join(tmpdir(), 'hero-evals-')) : null;
  const summary = [];
  const plugins = readdirSync(evalRoot).filter((p) => statSync(join(evalRoot, p)).isDirectory() && !['reports', 'artifacts', 'results'].includes(p))
    .filter((p) => existsSync(join(root, 'plugins', p)) || existsSync(join(evalRoot, p)))
    .filter((p) => opts.plugins.length === 0 || opts.plugins.includes(p));

  for (const plugin of plugins) {
    const pluginDir = findPluginDir(plugin);
    if (!pluginDir) { console.warn(`skip ${plugin}: no plugin folder found`); continue; }
    const out = opts.check ? join(outBase, plugin) : join(pluginDir, BUILD_DIR);
    if (!opts.check && existsSync(out)) {
      for (const f of readdirSync(out)) if (f !== 'results') rmSync(join(out, f), { recursive: true, force: true });
    }
    let cases = 0;
    const skillsDir = join(evalRoot, plugin);
    for (const skill of readdirSync(skillsDir)) {
      if (opts.skills.length && !opts.skills.includes(skill)) continue;
      const file = join(skillsDir, skill, 'evals.json');
      if (!existsSync(file)) continue;
      const ev = JSON.parse(readFileSync(file, 'utf8'));
      const usesScripts = existsSync(join(pluginDir, 'skills', skill, 'scripts'));
      const tools = ['Read', 'Glob', 'Grep', 'Skill', ...(opts.bash && usesScripts ? ['Bash'] : [])];
      for (const c of ev.evals) {
        const dir = join(out, `${skill}--${c.id}`);
        mkdirSync(join(dir, 'graders'), { recursive: true });
        writeFileSync(join(dir, 'prompt.md'), promptFile(c, skill, plugin, tools, opts.maxTurns));
        c.expected_points.forEach((p, i) => writeFileSync(join(dir, 'graders', `expected-${String(i + 1).padStart(2, '0')}.md`), expectedGrader(p, skill)));
        if (c.must_not?.length) writeFileSync(join(dir, 'graders', 'must-not.md'), mustNotGrader(c.must_not));
        cases++;
      }
    }
    summary.push({ plugin, pluginDir, cases });
  }
  if (outBase) rmSync(outBase, { recursive: true, force: true });
  return summary;
}

// Eval folders are named after the catalog name; folders under plugins/ usually match.
function findPluginDir(name) {
  const direct = join(root, 'plugins', name);
  if (existsSync(direct)) return direct;
  const catalog = JSON.parse(readFileSync(join(root, '.claude-plugin', 'marketplace.json'), 'utf8'));
  const entry = catalog.plugins.find((p) => p.name === name);
  return entry ? join(root, entry.source) : null;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const opts = parseArgs(process.argv.slice(2));
  const summary = build(opts);
  const total = summary.reduce((n, s) => n + s.cases, 0);
  for (const s of summary) console.log(`${s.plugin}: ${s.cases} cases`);
  console.log(`${opts.check ? 'Checked' : 'Built'} ${total} cases across ${summary.length} plugins.`);
  if (total === 0) process.exit(1);
}
