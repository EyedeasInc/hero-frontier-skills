# <Customer> Human Resources configuration workbook

One row per configuration decision. Owner is a named person. Status: Open, Decided, Configured, Tested. Never put employee personal data in this file.

## Feature management

| Feature | Why | Decision | Irreversible? | Owner | Status |
|---|---|---|---|---|---|
| Virtual table support for HR in Dataverse | Power Platform extensions, payroll integration API | | No | | |
| (Preview) payroll integration | Ready to pay | | Check Learn | | |
| Employee self service leave summary | Copilot summary on Employee self service | | No | | |
| Multiple leave types | Several leave types in one request | | Yes, cannot be disabled | | |
| (Preview) Enable recruitment add-on | HR Recruiting app | | Check Learn | | |

## Parameters

| Page | Field | Value | Reason | Owner | Status |
|---|---|---|---|---|---|
| Human resources shared parameters | | | | | |
| Human resources parameters (per legal entity) | | | | | |
| Leave and absence parameters | | | | | |

## Organization

| Item | Values | Source of truth | Owner | Status |
|---|---|---|---|---|
| Legal entities | | Finance | | |
| Departments | | | | |
| Jobs and job families | | | | |
| Positions and hierarchy | | | | |
| Financial dimensions on positions | | Finance | | |

## Leave and absence

| Leave type | Unit | Weekends and holidays | Hide balance | Plan | Accrual | Carry forward | Statutory source | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|

## Compensation and benefits

| Plan | Type | Eligibility rule | Approvals | Payroll impact | Owner | Status |
|---|---|---|---|---|---|---|

## Workflows

| Workflow | Trigger | Approvers | Delegation and escalation | On rejection | Owner | Status |
|---|---|---|---|---|---|---|

## Checklists

| Checklist | Tasks | Assigned to | Due | Owner | Status |
|---|---|---|---|---|---|

## Security roles per step

| Process step | Role | Sensitive data shown | License impact checked | Owner | Status |
|---|---|---|---|---|---|
