---
name: cost-estimate
description: "Structure a cost estimate for a Microsoft Foundry app or agent and flag every line that needs an Azure pricing calculator run or a quote. A bundled script turns token assumptions (requests, input, cached input, output and reasoning tokens per deployment), evaluation judge calls, hosted agent sessions, tool usage, Foundry IQ capacity, Content Understanding pages and Application Insights ingestion into monthly quantities, prices only lines with a Microsoft published figure or a rate the user supplies, and refuses to guess. Explains the cost drivers and the levers that reduce them. WHEN: how much will this cost, Foundry cost estimate, token cost, agent cost, PTU or pay as you go, model router cost, hosted agent cost, Foundry IQ cost, AI Search cost, evaluation cost, budget for an AI agent, pricing calculator."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Foundry cost estimate

Turn the design into a cost structure the customer can check. Two rules come first:

1. **Never quote a rate from memory.** Microsoft publishes Foundry and Azure AI rates on azure.microsoft.com pages that change by region, currency, deployment type and agreement. `scripts/pricing.json` therefore holds only fixed published figures (for example, Microsoft states there is no additional charge for creating or running prompt agents and workflows). Every other rate comes from the [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/) for the customer's region and agreement, or from a quote, and is passed with `--price`. Microsoft's `azure-cost` plugin (`cost-estimation` skill) can look up retail prices to feed the calculator run.
2. **Never present an incomplete estimate as a total.** The script reports a priced subtotal and counts the lines that still need a rate. Say "calculator run or quote needed" for each.

## Steps

1. **Collect assumptions** from the assessment (A2, B1, B3, C4) and the design skills. Every number is labelled as measured (from a pilot or traces) or assumed (with owner and validate-by date):
   - per deployment: interactions per month, model calls per interaction (agents make several: planning, each tool turn, the answer), average input tokens (instructions, history, retrieved chunks, tool definitions and tool results all count), cached share, output tokens, reasoning tokens, deployment type;
   - evaluation: runs per month, rows, evaluators per row, judge tokens;
   - hosted agents: vCPU and memory per session, concurrent sessions, active hours including idle time before suspension;
   - tools: Code Interpreter sessions, web or custom search transactions, file search storage;
   - Foundry IQ: dedicated tier with replicas and partitions, or serverless; tokens for agentic retrieval query planning and synthesis;
   - Content Understanding pages and analyzer; Application Insights GB; standard agent setup resources (Cosmos DB, Storage).
2. **Write a scenario file.** `python3 scripts/estimate_cost.py --example` prints the format; `--keys` lists the price keys.
3. **Run it**: `python3 scripts/estimate_cost.py scenario.json`. It prints token volumes and every line with its status.
4. **Get rates** for the quote-needed lines from the calculator or a quote, then rerun with `--price model:<deployment>:input_1m=<rate> --price foundry_hosted_agent_vcpu_hour=<rate> ...` (`--json` for machine output).
5. **Explain the drivers and levers** (below) and write the result into the assessment under C4 and E3, with the scenario file beside it so anyone can rerun it.

## Drivers and levers to state

- **Tokens per turn**, not turns, usually dominate. Instructions, tool definitions, retrieved chunks and earlier tool results are resent each turn. Levers: shorter instructions, tool search in a toolbox, fewer and smaller chunks, trimmed tool output (Bart Wullems, credited), prompt caching where the model supports it.
- **Reasoning tokens** bill as output tokens. Lever: reasoning effort and output caps.
- **Model choice**: small models or model router (Cost or Balanced mode) for easy traffic; the router adds a routing fee on input tokens.
- **Deployment type**: batch types bill at a 50 percent discount for asynchronous work (the script applies it only when you pass the standard rate and set `apply_batch_discount`). Provisioned throughput suits steady high volume and must be sized with Microsoft's capacity calculator and priced hourly or by reservation; reservations do not appear on Foundry cost pages.
- **Hosted agents** bill allocated CPU and memory per session including idle time until suspension. Levers: stop sessions, shorter idle timeout, right-size.
- **Evaluation and red teaming** consume judge tokens; composite evaluators reduce judge calls.
- **Dependent resources** (Foundry IQ, Cosmos DB, Storage, Application Insights) bill on their own meters and are not in the Foundry portal's agent cost view during preview.

Sources: https://learn.microsoft.com/azure/foundry/concepts/billing-concepts, https://azure.microsoft.com/pricing/details/foundry-agent-service/, https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types.

## Output format

1. One sentence: the priced subtotal, how many lines still need a calculator run or quote, and that it is an estimate.
2. The token volume table and the lines table from the script.
3. Assumptions with owners.
4. Drivers and levers that apply.
5. Check before sharing: the script's flags.
6. Sources: the date pricing.json was checked, the calculator link, and where each supplied rate came from.

Always add: "Rates vary by region, currency, deployment type and agreement. Confirm with the Azure pricing calculator or your Microsoft account team before you budget."
