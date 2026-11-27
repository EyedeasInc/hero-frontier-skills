# Readiness question bank

Load one section at a time. Ask three to five questions, then probe. Every answer that matters becomes a log entry.

## A1 Sponsor and outcome
- Who sponsors this, and what delivery outcome would make them call it a success in six months (lead time, review wait, defect escape, backlog age)?
- Which number will they look at, and does anyone collect it today?
- Is the goal more output, the same output with fewer escapes, or freeing seniors from routine work? (These lead to different gates.)
- What happens if the pilot shows no change? Who decides to stop?

## A2 Team shape
- How many developers, makers, testers and reviewers? Contractors or partners with their own Copilot plans?
- Languages, frameworks and platforms (for example .NET, TypeScript, Python, Power Platform code apps, PCF, Dataverse plug-ins)?
- Who uses Copilot today, on which plan, and in which clients (VS Code, Visual Studio, JetBrains, CLI, GitHub.com)?
- Who will own the Copilot customization files (instructions, agents, skills) as code?

## A3 Where time goes
- Where does a typical change wait longest: specification, coding, review, CI, release approval?
- What fraction of work is routine (dependency bumps, test gaps, small fixes) versus novel?
- Which recent incident or rework would a better plan or review have prevented?

## B1 GitHub plan and hosting
- GitHub.com, GHE.com (data residency) or GitHub Enterprise Server? (Copilot is not available on Enterprise Server.)
- Enterprise Cloud, Team or Free organizations? Several organizations under one enterprise?
- Are any repositories in Azure DevOps? (Copilot cloud agent works only on GitHub hosted repositories.)

## B2 Copilot plan and seats
- Copilot Business, Enterprise or Copilot access? For which groups?
- Who assigns seats, and how (manual, teams, REST API, SCIM groups)?
- Who owns AI credit budgets and cost centers? Is "AI credits paid usage" still at its default (enabled)?
- Any agreement or discount that changes list prices? (If yes, get the quote; do not estimate it.)

## B3 Policies
- Which models are allowed? Which Copilot features are enabled (cloud agent, code review, CLI, Spaces, third party agents)?
- "MCP servers in Copilot": on or off? Is there an allowlist, and is it a managed settings file or a registry?
- "Suggestions matching public code": allowed or blocked, and who decided?
- Organization custom instructions in place?

## C1 Repository inventory
- Which repositories are in scope for the pilot, and how critical is each (production customer facing, internal, sample)?
- Monorepo or many repos? Generated code or vendored code that agents should not touch?

## C2 Headless build and test
- Can a clean machine restore, build, lint and test each repository with documented commands and no manual steps?
- How long do tests take? Are there flaky tests? What coverage exists where agents will work?
- Do builds need private feeds or services behind a firewall? (The cloud agent needs setup steps and firewall allowances for these.)

## C3 Branch rules and owners
- Which rulesets or branch protection rules apply to default branches? Required reviews, required checks, signed commits?
- Is there a CODEOWNERS file, and is it enforced?
- Are any bypass permissions granted, and to whom?

## C4 Existing Copilot context
- Is there a `.github/copilot-instructions.md`, path instructions, `AGENTS.md`, custom agents or skills? Who wrote them, and when were they last reviewed?
- Any prompt files in `.github/prompts/`? (They run only in VS Code's Local harness, which is deprecated.)

## D1 CI/CD and environments
- Which CI system? Which workflows deploy, and to where? Do any run on `pull_request` with secrets?
- Environment protection rules and required reviewers for production?

## D2 Security scanning
- Code scanning (CodeQL or other), secret scanning with push protection, dependency review, Dependabot: which are on, and are they required checks?
- Who triages alerts, and how old is the oldest critical alert?

## D3 Review norms
- How many approvals are required, from whom? Can a requester approve their own change today?
- Should Copilot code review approvals count toward required approvals, or stay as comments?
- What is the current median time to first review?

## E1 Sensitive code and data
- Any regulated code or data (health, payments, export controlled)? Customer data or secrets committed in history?
- Data residency requirements that point to GHE.com?

## E2 Content exclusion
- Which paths or repositories must Copilot not read? Why (secrecy, licensing, third party code)?
- Has everyone understood that content exclusion is not a security boundary and does not bind third party MCP servers?

## E3 Responsible use and legal
- Is there an AI use policy? Has legal reviewed output ownership and the public code matching setting?
- Who reviews AI generated code for license and IP concerns?

## F1 How work is specified
- Where does work start: issues, PRDs, ADRs, tickets in Azure DevOps or Jira?
- Would an issue in your backlog today be clear enough for a newcomer to finish without asking? Show one.

## F2 HVE Core route and autonomy
- Have you tried HVE Core? Which route: the `hve-core` plugin (tracks `main`), the VS Code extension (Stable or PreRelease), or a repository copy?
- Any retired HVE Core identities still installed (domain collections or `hve-core-all`)?
- How much autonomy is acceptable per phase: research and planning with people, implementation automatic, review with people?

## F3 Baseline metrics
- Which delivery metrics exist today (lead time, deployment frequency, change failure rate, time to restore, review time, defect escape)?
- Can you pull four to eight weeks of baseline before the pilot starts?
- Who can access Copilot usage metrics dashboards and APIs?
