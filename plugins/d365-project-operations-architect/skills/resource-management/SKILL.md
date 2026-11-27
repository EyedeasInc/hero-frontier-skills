---
name: resource-management
description: "Design resource management in Dynamics 365 Project Operations: central versus hybrid resource management mode, generic resources and resource requirements, resource requests and proposals, soft and hard bookings and the primary requirement, roles, resourcing organizational units, skills and proficiency, the schedule board and schedule assistant on Universal Resource Scheduling, reconciliation of bookings and assignments, subcontracted resources, shared resources with Field Service, utilization, and the limits of externally scheduled projects. WHEN: Project Operations resource management, central vs hybrid mode, generic resources, resource requests, staffing projects, soft book vs hard book, skills matching, resource manager role, utilization, shared resources with Field Service, schedule board for projects."
license: MIT
metadata:
  author: Victor Dantas
  version: "0.1.0"
---

# Project Operations resource management

Resource management decides who may commit people to projects, how demand is expressed before names are known, and how bookings, assignments and time stay aligned. Microsoft's capability list is in [resource management key concepts](https://learn.microsoft.com/dynamics365/project-operations/resource-management/resource-management-key-concepts).

## Inputs

From the assessment: who staffs projects today (C2), roles and organizational units (B3), skills data, subcontractors (A4), shared resources with field service or support (C3), project sizes (C1). Unknowns become open items owned by the resourcing lead.

## Decision 1: management mode

| Mode | Choose when | What happens | Source |
|---|---|---|---|
| **Central** | A resourcing team allocates people across projects | Project managers define requirements; resource managers fulfill or propose; project managers accept or reject proposals | [Resource management modes](https://learn.microsoft.com/dynamics365/project-operations/resource-management/resource-management-mode-overview) |
| **Hybrid** | Project managers need to book some people directly | Both project managers and resource managers book; the central flow still works | Same page |

The mode is a project parameter and can change later, but the process, training and security roles around it are harder to change. Record it as a decision.

## Decision 2: how demand is expressed

- **Generic resources** are placeholders with a role and resourcing unit, assigned to tasks before names are known. Generate a **resource requirement** from them (the requirement balances required hours against assignments), then book directly or **submit a request** to a resource manager. Sources: [assign generic resources](https://learn.microsoft.com/dynamics365/project-operations/resource-management/assign-generic-resource-po), [submit a request](https://learn.microsoft.com/dynamics365/project-operations/resource-management/submit-resource-request-po).
- Estimate with roles and book names when the deal is confirmed; forecast task dates first so the requirement window is meaningful (practice credited to Jorge Rodriguez-Torres).
- Bookings always sit against a requirement. To book someone before a specific need exists, use the project's **primary requirement**. Source: [booking statuses](https://learn.microsoft.com/dynamics365/project-operations/resource-management/booking-status).
- When one generic resource is fulfilled by several named people, the generic resource stays assigned until the project manager reassigns work, with help from the **Reconciliation** view. Plan that step in the process. Source: [generic resource fulfillment](https://learn.microsoft.com/dynamics365/project-operations/resource-management/generic-resource-requirement-fulfillment).

## Decision 3: booking statuses

**Hard Book** consumes capacity; **Soft Book** reserves without consuming it; **Proposed** is a suggestion awaiting the project manager; **Canceled** frees capacity. Decide which statuses the firm uses and what each means for utilization reporting. Add custom statuses only with a reporting reason.

## Decision 4: matching data

- Roles and resourcing organizational units (also pricing dimensions, so align with `quote-to-cash-design`).
- Skills and proficiency models, with an owner who keeps them current; requirements carry skills, roles, preferred resources and organizational unit.
- Work hours and calendars per resource; out-of-office time from time entries appears on the schedule board as **Out**.
- Resource types used in practice: users (licensed staff), contacts (for example subcontractors) and generic placeholders (a practitioner summary credited to CloudFronts; confirm each type's behavior against Learn for your scenario).
- Subcontracted team members are costed from the subcontract's purchase price list.

## Decision 5: shared resources and tools

- Project Operations uses **Universal Resource Scheduling**, shared with Field Service and Customer Service. If the same people do project and field work, decide one calendar owner and how the Field Service and Project Operations integration represents project task demand on work orders (the same role, resource, duration and window, schedulable from either app). Source: [What's new in the Field Service integration](https://learn.microsoft.com/dynamics365/field-service/project-operations-whats-new).
- Externally scheduled projects cannot generate requirements from generic assignments and have limited fulfillment; keep projects within the Project for the web limits where resourcing matters. Source: [external scheduling](https://learn.microsoft.com/dynamics365/project-operations/project-management/external-scheduling).

## Checks

1. Mode chosen and recorded, with who may hard book.
2. A request and proposal flow with expected turnaround times.
3. Roles, units and skills owned and loaded before go-live.
4. Utilization targets and the statuses that count towards them.
5. Licensing: resource managers and project managers need full Project Operations; people who only enter time can use Team Members (`licensing-estimate`).

## Output

A resourcing section or `<customer>-po-resourcing.md`: mode, demand flow (diagram optional), booking status meanings, matching data and owners, shared resource rules, open items. Offer an ADR for the mode and for shared resources with Field Service.
