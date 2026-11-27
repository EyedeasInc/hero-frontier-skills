---
name: measure-impact
description: "Measure whether GitHub Copilot and HVE Core workflows improve delivery, not just usage: set a baseline before the pilot, read GitHub's Copilot usage metrics dashboards and APIs for adoption and engagement, join them with delivery outcomes (lead time, deployment frequency, change failure rate, time to restore, review time, escaped defects), compare adoption tiers, and avoid vanity metrics such as acceptance rate or lines of code as productivity. Points to HVE Core's copilot-otel-metrics for local or fleet telemetry. WHEN: measure Copilot impact, Copilot ROI, Copilot metrics dashboard, acceptance rate, usage metrics API, is Copilot worth it, adoption report, DORA with Copilot, pilot success criteria, executive report on AI-assisted delivery."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Measure impact without vanity metrics

Usage tells you Copilot is being used. It does not tell you delivery got better. GitHub says the same in its own documentation: cohort comparisons show association, not causation, and no single number is a productivity measure. Metric facts are in `../../references/copilot-facts.md` (Usage metrics). The measurement plan template is `assets/measurement-plan.md`.

## 1. Agree the question first

From the readiness file (A1, F3), write the outcome question the sponsor cares about, for example "Does review wait fall for teams using Copilot code review?" or "Do agent pull requests escape more defects than human ones?". One to three questions, each with an owner.

## 2. Baseline before the pilot

Collect four to eight weeks before rollout, from systems the team already trusts:

| Outcome | Source | Definition to agree |
|---|---|---|
| Lead time for changes | Pull requests and deployments | First commit to production deploy |
| Deployment frequency | CI/CD | Successful production deploys per week |
| Change failure rate | Incidents linked to deploys | Deploys causing an incident or rollback |
| Time to restore | Incident system | Incident open to resolved |
| Review time | Pull requests | Ready for review to first human review, and to merge |
| Escaped defects | Bug tracker | Defects found after merge, tagged by origin |

Arindam Choudhury recommends measuring your own baseline (defect escape, review cycle time) before mandating HVE Core; Eldrick Wega's DevLake write up shows how deployment and incident definitions change DORA results, so set them deliberately (see credits). Write the definitions into the plan.

## 3. Adoption and engagement from GitHub

- **Dashboards**: usage metrics (adoption, engagement), code generation (user and agent code), impact (adoption depth against pull request output, cohorts, ROI estimates) and repository insights (pull request activity and Copilot code review outcomes from server side data).
- **APIs and exports**: usage metrics APIs for enterprise and organization reports with user and repository detail, NDJSON exports for your own store. Data lands within two full UTC days.
- **Caveats to repeat in every report**: metrics are not a complete record; IDE breakdowns need telemetry on; organization totals overlap, so never add organizations to get an enterprise total; usage is activity, not license assignment.
- **Local or fleet telemetry**: HVE Core's experimental `/copilot-otel-metrics` skill sets up Copilot Chat OpenTelemetry export to a local Grafana stack or an Azure collector. Use it to understand cost drivers (models, tool calls, tokens), not to rank people. Signal names follow the extension build and can change; verify against your own store.

## 4. Join usage with outcomes

- Group teams or weeks by adoption tier (for example under 25%, 25 to 50%, 50 to 75%, above 75% active) and compare the outcome metrics across tiers.
- Compare agent authored pull requests with human ones on review rounds, time to merge, revert rate and escaped defects.
- Keep calculations inspectable (queries in a repository, definitions in the plan) so anyone can challenge them.
- Combine with a short developer survey each month: time saved on what, friction, trust in output.

## 5. Avoid vanity metrics

| Do not report as success | Why | Report instead |
|---|---|---|
| Acceptance rate alone | Accepting is not shipping; it rises with trivial suggestions | Outcome metrics by adoption tier |
| Lines of code suggested or added | More code is often worse | Change failure rate, review rounds |
| Number of agent pull requests | Volume without merge and escape data hides rework | Merge rate, time to merge, escaped defects for agent pull requests |
| Seats assigned | Licenses are not use | Active and engaged users over time |
| "Hours saved" from a vendor formula | Unverified assumption | Survey plus cycle time change, labelled as association |
| Individual leaderboards | Drives gaming and harms trust | Team level trends only |

## 6. Report

Monthly, one page: the agreed questions, baseline versus now with definitions, adoption tier comparison, agent pull request quality, cost (seats plus credits from `copilot-setup`), what changed in instructions or gates because of the data, and the caveats. Say "associated with", never "caused", unless an experiment supports it.

## Output

A filled `measurement-plan.md` with questions, owners, definitions, sources, baseline window, reporting cadence and the caveats; later, the monthly report.
