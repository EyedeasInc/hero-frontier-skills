#!/usr/bin/env node
// Runs the graded evals for hero-frontier-skills plugins with `claude plugin eval`.
// Each run is a real Claude session billed to your own credential, so start small.
//
//   node scripts/evals/run.mjs --plugin frontier-engineer --skill roi-and-tco
//   node scripts/evals/run.mjs --plugin d365-sales-architect --runs 1 --max-cost-usd 5
//   node scripts/evals/run.mjs --all --concurrency 4 --max-cost-usd 50
//
// Options
//   --plugin <name>      plugin to run (repeatable); or --all for every plugin
//   --skill <name>       only these skills (repeatable)
//   --case <glob>        only cases whose folder matches, e.g. "licensing-estimate--*"
//   --runs <n>           runs per case (default 1)
//   --ablation           also run a no-plugin baseline and report the score delta (doubles cost)
//   --bash               let skills that ship scripts run them (Bash is granted for those cases)
//   --concurrency <n>    parallel runs (1 to 8, default 2)
//   --model <model>      model under test; --judge-model <model> for graders (default haiku)
//   --max-cost-usd <n>   hard ceiling per plugin
//   --threshold <0..1>   minimum mean score per plugin before this script exits 1 (default 0.8)
//   --publish            publish the HTML report to claude.ai (off by default)
//
// Output: evals/reports/<timestamp>/summary.md plus one JSON and HTML report per plugin (gitignored).
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { build, BUILD_DIR } from './build.mjs';

const root = new URL('../..', import.meta.url).pathname;
const args = process.argv.slice(2);
const opt = { plugins: [], skills: [], runs: 1, concurrency: 2, threshold: 0.8, all: false, ablation: false, bash: false, publish: false };
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  const next = () => args[++i];
  if (a === '--plugin') opt.plugins.push(next());
  else if (a === '--skill') opt.skills.push(next());
  else if (a === '--case') opt.case = next();
  else if (a === '--runs') opt.runs = Number(next());
  else if (a === '--concurrency') opt.concurrency = Number(next());
  else if (a === '--model') opt.model = next();
  else if (a === '--judge-model') opt.judgeModel = next();
  else if (a === '--max-cost-usd') opt.maxCost = next();
  else if (a === '--threshold') opt.threshold = Number(next());
  else if (a === '--all') opt.all = true;
  else if (a === '--ablation') opt.ablation = true;
  else if (a === '--bash') opt.bash = true;
  else if (a === '--publish') opt.publish = true;
  else if (a === '-h' || a === '--help') { console.log(readFileSync(new URL(import.meta.url), 'utf8').split('\nimport')[0]); process.exit(0); }
  else { console.error(`Unknown option ${a}`); process.exit(2); }
}
if (!opt.all && opt.plugins.length === 0) {
  console.error('Pick plugins with --plugin <name> (repeatable) or run everything with --all. See --help.');
  process.exit(2);
}

const claude = process.env.CLAUDE_BIN || findClaude();
const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
const reportDir = join(root, 'evals', 'reports', stamp);
mkdirSync(reportDir, { recursive: true });

const built = build({ plugins: opt.all ? [] : opt.plugins, skills: opt.skills, bash: opt.bash, check: false, maxTurns: 12 })
  .filter((b) => b.cases > 0);
if (built.length === 0) { console.error('No eval cases matched.'); process.exit(2); }

const rows = [];
for (const { plugin, pluginDir, cases } of built) {
  const jsonPath = join(reportDir, `${plugin}.json`);
  const cmd = [
    'plugin', 'eval', pluginDir,
    '--eval-dir', BUILD_DIR,
    '--runs', String(opt.runs),
    '--concurrency', String(opt.concurrency),
    '--ablation', opt.ablation ? 'with-without' : 'none',
    '--threshold', '0',
    '--trust-plugin',
    '--json', jsonPath,
    '--report', join(reportDir, `${plugin}.html`),
    ...(opt.publish ? [] : ['--no-publish']),
    ...(opt.case ? ['--case', opt.case] : []),
    ...(opt.model ? ['--model', opt.model] : []),
    ...(opt.judgeModel ? ['--judge-model', opt.judgeModel] : []),
    ...(opt.maxCost ? ['--max-cost-usd', opt.maxCost] : []),
    ...(opt.bash ? ['--allow-tools', 'Bash'] : []),
  ];
  console.log(`\n== ${plugin}: ${cases} built cases`);
  const res = spawnSync(claude, cmd, { stdio: 'inherit', cwd: root });
  rows.push({ plugin, exit: res.status, ...summarize(jsonPath) });
}

const lines = [
  `# Hero Frontier Skills eval run ${stamp}`,
  '',
  `Runs per case: ${opt.runs}. Ablation: ${opt.ablation ? 'with and without the plugin' : 'off'}. Bash for script skills: ${opt.bash ? 'on' : 'off'}.`,
  '',
  '| Plugin | Cases | Mean score | Below 0.8 | Baseline delta | Cost (USD) | Exit | Note |',
  '|---|---|---|---|---|---|---|---|',
  ...rows.map((r) => `| ${r.plugin} | ${r.cases ?? '?'} | ${fmt(r.mean)} | ${r.weak ?? '?'} | ${fmt(r.delta)} | ${fmt(r.cost)} | ${r.exit} | ${r.note ?? ''} |`),
  '',
];
const weakCases = rows.flatMap((r) => (r.weakCases ?? []).map((c) => `- ${r.plugin} / ${c.name}: ${fmt(c.score)}`));
if (weakCases.length) lines.push('## Cases below 0.8', '', ...weakCases, '');
writeFileSync(join(reportDir, 'summary.md'), lines.join('\n'));
console.log(`\n${lines.join('\n')}\nReports: ${reportDir}`);

const failed = rows.some((r) => r.exit !== 0 || (r.note ?? '').startsWith('partial') || !(typeof r.mean === 'number' && r.mean >= opt.threshold));
process.exit(failed ? 1 : 0);

function fmt(n) { return typeof n === 'number' ? (Math.round(n * 1000) / 1000).toString() : 'n/a'; }

// Reads the result JSON written by `claude plugin eval --json` (schemaVersion 1).
function summarize(path) {
  if (!existsSync(path)) return { note: 'no result file' };
  const j = JSON.parse(readFileSync(path, 'utf8'));
  const list = j.cases ?? [];
  const scored = list.map((c) => ({
    name: c.name,
    score: c.aggregates?.score,
    baseline: c.arms?.without?.aggregates?.score ?? c.arms?.without?.score,
  })).filter((c) => typeof c.score === 'number');
  const mean = j.aggregates?.overallScore ?? (scored.length ? scored.reduce((s, c) => s + c.score, 0) / scored.length : undefined);
  const withBase = scored.filter((c) => typeof c.baseline === 'number');
  const delta = withBase.length ? withBase.reduce((s, c) => s + (c.score - c.baseline), 0) / withBase.length : undefined;
  const weakCases = scored.filter((c) => c.score < 0.8);
  return { cases: list.length, mean, delta, cost: j.costUsd, weak: weakCases.length, weakCases, note: j.partial ? `partial: ${j.partialReason}` : '' };
}

function findClaude() {
  const which = spawnSync('which', ['claude'], { encoding: 'utf8' });
  if (which.status === 0 && which.stdout.trim()) return which.stdout.trim();
  const local = join(process.env.HOME ?? '', '.local/opt/node-v24.21.0-darwin-arm64/bin/claude');
  if (existsSync(local)) return local;
  for (const d of (process.env.PATH ?? '').split(':')) if (existsSync(join(d, 'claude'))) return join(d, 'claude');
  console.error('Cannot find the claude CLI. Install @anthropic-ai/claude-code or set CLAUDE_BIN.');
  process.exit(2);
}
