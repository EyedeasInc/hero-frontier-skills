---
name: evaluation-plan
description: "Write an evaluation plan for a Foundry app or agent: what to measure (task completion, task adherence, intent resolution, tool call accuracy, groundedness, relevance, retrieval, safety), which built-in, composite and custom evaluators to use, the judge model, test datasets and ground truth, thresholds and release gates, comparison of models or model router modes, CI/CD gates with the ai-agent-evals GitHub Action, continuous and scheduled evaluation in production, and AI red teaming with the AI Red Teaming Agent. WHEN: how do we evaluate the agent, evaluation plan, which evaluators, groundedness, task adherence, tool call accuracy, LLM as judge, test dataset, release gate, regression testing, red teaming, attack success rate, safety evaluation, compare models, evaluate model router."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Evaluation plan

Decide how the team will know the solution is good enough to ship and stays good after each change. Read A3 (success definition), D1 (harms) and D2 (acceptance) first. Evaluator names and preview status change; check https://learn.microsoft.com/azure/foundry/concepts/built-in-evaluators on the day you write the plan.

## 1. Define success in measurable terms

For each task from A3, write the metric, the evaluator that measures it, the threshold, and who accepted the threshold (a named person). Thresholds the customer has not agreed are assumptions.

## 2. Pick evaluators

| What to measure | Evaluators | Notes |
|---|---|---|
| Did the agent finish the job | Task Completion (preview) | Start here for agents |
| Did it follow instructions and constraints | Task Adherence (preview) | |
| Did it understand the user | Intent Resolution (preview) | |
| Tool use | Tool Call Accuracy, Tool Selection, Tool Input Accuracy, Tool Output Utilization, Tool Call Success; or the composite Tool Use Quality (preview) | Tool Call Accuracy supports a listed set of tools; unsupported tools return pass with a reason, so wrap them as functions if they matter |
| Efficiency | Task Navigation Efficiency | Needs an expected path |
| Grounding | Groundedness, Groundedness Pro, Retrieval, Document Retrieval (with ground truth), Relevance, Response Completeness | Pair with `retrieval-design` |
| Language quality | Coherence, Fluency, or the composite Output Quality (preview) | Composites cut judge cost; Learn recommends a GPT-5.6 family judge for them |
| Safety | Hate and unfairness, Sexual, Violence, Self-harm, Protected material, Code vulnerability, Ungrounded attributes | Risk and safety evaluators |
| Business rules | Custom evaluators (code or LLM-as-judge rubric) (preview) | Combine with built-ins in one run |
| Text similarity to expected answers | F1, BLEU, ROUGE, similarity, OpenAI graders | Only with good ground truth |

The Quality Grader evaluator is deprecated and cannot be run.

## 3. Datasets

- Start from 20 to 50 real tasks with expected outcomes from the business owner, then grow. Include hard cases, out-of-scope requests and adversarial prompts.
- Evaluate retrieval with a bulk question set, not a handful of examples, and refresh it from real user questions (Pamela Fox, credited).
- After launch, harvest production traces into versioned datasets (Microsoft's `microsoft-foundry` skill, `eval-datasets` workflow) so regressions are tested on real traffic.
- Run each query more than once where behavior is non-deterministic, and record variance.

## 4. Judge model

AI-assisted evaluators need a judge model deployment in the project. Record which model, its deployment type, and that judge tokens are a cost line for `cost-estimate` (rows times evaluators times runs).

## 5. Comparisons

When choosing between models, routing modes or prompts, change one lever at a time and keep the dataset fixed, so differences can be attributed (Learn's model router guidance). Report quality, latency and cost side by side.

## 6. Release gates in CI/CD

- Run offline evaluation on every pull request or release candidate. The ai-agent-evals GitHub Action (preview) invokes a Foundry agent with your dataset, runs chosen evaluators and reports confidence intervals and significance. https://learn.microsoft.com/azure/foundry/how-to/evaluation-github-action
- Fail the pipeline when a gated metric drops below its threshold or a safety evaluator flags content.
- Keep the gate definition in source control with the dataset version.

## 7. Production evaluation

Set up continuous evaluation on sampled production responses and scheduled evaluations, with evaluation alerts (preview) on the Agent Monitoring Dashboard. https://learn.microsoft.com/azure/foundry/observability/how-to/continuous-scheduled-evaluation

## 8. Red teaming

- Use the AI Red Teaming Agent (built on PyRIT) for automated adversarial scans. The key metric is **Attack Success Rate**. https://learn.microsoft.com/azure/foundry/concepts/ai-red-teaming-agent
- Model-level risk categories run locally or in the cloud; agentic categories (prohibited actions, sensitive data leakage, task adherence) run only in cloud red teaming, in listed regions, and need a taxonomy of prohibited actions that the customer reviews and approves.
- Supported targets: Foundry prompt agents and hosted agents with Azure tool calls. Not supported: workflow agents, non-Foundry agents, function tool calls, browser automation, computer use. Cover those with manual or PyRIT-based tests.
- Run red teaming in a non-production environment configured like production, schedule it, and re-run after every model or instruction change.

## Output

An evaluation plan with: metric table and thresholds with owners, evaluator list, judge model, dataset plan, comparison protocol, CI gate, production monitoring, red teaming scope and schedule, open items. The `evaluation-analyst` agent can review results against this plan. Build work goes to Microsoft's `microsoft-foundry` skill (`observe`, `eval-datasets`).
