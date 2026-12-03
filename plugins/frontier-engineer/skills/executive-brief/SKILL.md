---
name: executive-brief
description: "Write a board-ready recommendation from the assessment: the decision being asked for, the outcome and value, two or three real options with licensing cost, time to value, risks and what each reuses from the current state, the recommendation and why, conditions and open items, a phased roadmap, and citations to Microsoft Learn for every product and licensing claim. Plain language for executives, no invented numbers, incomplete costs labelled as such. WHEN: executive brief, board paper, recommendation for leadership, steering committee pack, summarize the assessment for executives, decision memo, business case summary, one-page recommendation, present the options to the CEO."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Executive brief

The brief asks the board for one decision and gives them what they need to make it. It is short, honest about what is unknown, and every claim can be traced.

## Inputs

The assessment, current state map, solution options, licensing estimate and validation. If validation has not run, run `validate-architecture` first or state in the brief that it has not been done. If the licensing estimate is incomplete, the brief says so and names the quotes still needed.

## Rules

- **One decision per brief.** State it in the first lines: "We ask the board to approve option B, a Dynamics 365 Customer Service rollout for the service team, with a first release in Q2."
- **No invented numbers.** Every cost comes from `estimate-licensing` (list price or the customer's quote). Every benefit figure comes from the customer (Track A1) or is labelled as an assumption with an owner. Delivery cost estimates come from the delivery partner or are marked "to be quoted".
- **Real options.** Two or three options a sensible organization could choose, including "extend what you have" when it is viable. Price every one.
- **Plain language.** Business terms first; product names only when needed, explained once.
- **Cite.** Product, licensing and limit claims carry a Microsoft Learn link in the sources section. Community sources are credited by name.
- **Honest status.** Open items and conditions appear in the brief, not in a footnote.
- **Placeholders only** for tenant details; the brief may be forwarded.
- **Industry context.** Name the regulations that shaped the recommendation and link Microsoft's compliance offering page for each, using the industry lens (`knowledge/industries/` in the hero-frontier-skills repository, [knowledge/industries](https://github.com/EyedeasInc/hero-frontier-skills/tree/main/knowledge/industries)). Say plainly that a Microsoft compliance offering does not make the customer compliant on its own. Mention a Microsoft industry offering only with its current status.

## Steps

1. Copy `assets/brief-template.md` to `<customer>-executive-brief.md`.
2. Fill it from the inputs. Keep the main body to about two pages; detail goes in the appendix.
3. Weigh options against the customer's own criteria and weights (Track E). Show the scoring.
4. Build the roadmap in phases with a first release that proves value quickly.
5. If the options include agents, add a short **AI value and governance** paragraph: the ROI summary from `roi-and-tco` (complete or not), the operating model from `ai-coe-operating-model` if one was designed, and the responsible AI verdict from `validate-architecture` section 9.
6. List decisions the board must make now, and decisions that can wait (with the date they become blocking).
7. Read it once as a skeptical board member: any number without a source, any product claim without a link, any assumption presented as fact? Fix it.
8. Offer to produce a slide version if the user has a slide skill or tool available; do not invent a format.

## After the brief

Recommend an independent review (the `independent-reviewer` agent for a first pass, then a person). Record the board's decision in the assessment's decision log with the date and who decided.
