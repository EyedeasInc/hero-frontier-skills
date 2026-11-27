# GH-300 coverage checklist

The public study guide for Exam GH-300: GitHub Copilot (skills measured as of August 7, 2026) is used here only as a checklist that the plugin covers what a Copilot practitioner is expected to know. It is not exam preparation material. Source: https://learn.microsoft.com/credentials/certifications/resources/study-guides/gh-300 (checked 2026-11-27).

| GH-300 area | Weight | Where this plugin covers it |
|---|---|---|
| Use GitHub Copilot responsibly: risks and limits of generative AI, validating output, harms and mitigations | 15 to 20% | `readiness-assessment` (responsible use track), `quality-gates` (validate before merge), `coding-agent-workflows` (human review, risks and mitigations) |
| Use Copilot in the IDE: inline suggestions, chat, CLI, agent mode, content exclusions | 25 to 30% | `copilot-setup` (content exclusion), `repo-context` (what each surface reads) |
| Use Copilot CLI | (same area) | `repo-context` (CLI reads `AGENTS.md` and instructions), `power-platform-code-handoff` (Microsoft plugins run in Copilot CLI) |
| Agent mode, MCP, agent sessions, subagents, code review, Spaces, Spark, PR summaries, instruction files, prompt file reuse | (same area) | `copilot-setup` (MCP policy), `repo-context` (instructions, custom agents, skills, prompt files and their deprecation path), `research-plan-implement` (subagents and fresh context), `quality-gates` (code review) |
| Organization settings and policies: policy management, code review policies, audit log, subscriptions through the REST API | (same area) | `copilot-setup` (policies, AI credits paid usage, budgets, seat management), `coding-agent-workflows` (audit log and session logs) |
| Data and architecture: data flow, prompt building, proxy filtering, suggestion lifecycle, LLM limits | 10 to 15% | `readiness-assessment` (data handling questions); explain from GitHub's Trust Center and docs, do not improvise |
| Prompt engineering and context crafting: zero shot, few shot, context, chat history | 10 to 15% | `repo-context` (durable context beats long prompts), `research-plan-implement` (context resets with saved artifacts) |
| Developer productivity: generation, refactoring, docs, tests, legacy modernization, security improvements | 10 to 15% | `quality-gates` (tests and security), `research-plan-implement`, `measure-impact` |
| Privacy, content exclusions and safeguards: exclusions, editor settings, output ownership, public code matching filter, troubleshooting | 10 to 15% | `copilot-setup` (content exclusion limits, "Suggestions matching public code" policy decision) |

Gaps the plugin leaves to GitHub Docs on purpose: step by step IDE installation, keyboard shortcuts, and individual plan management.
