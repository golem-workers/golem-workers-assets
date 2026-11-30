# AI agent pilot: scope, team and deliverables

“We granted access and the agent is running. What else does the pilot need?” The buyer may be expecting a completed manager's task, while the integrator is still waiting for sample orders and a decision about which fields may be read. Both teams are working. They mean different things by “ready.”

An AI agent pilot should begin with an agreed charter: one process, a bounded interface, named people and a deliverable at each stage. The purpose is to test a working hypothesis and support the next decision. A successful server login or a polished response to one example does not establish a tested integration, acceptance or permission to launch in production.

This guide explains how to prepare that GolemWorkers pilot for a Kazakhstan business. The Almaty trading-team example is entirely synthetic, not a customer deployment, price or timeline commitment.

## One application, one team, one process is a delivery boundary

The phrase defines a useful first scope, not the agent's permanent capabilities. One application means a selected working system and a verifiable interface to it. The team includes the people supplying inputs, checking outputs and making decisions; it need not be one person. The process is a specific transformation from input to output, not an entire job description.

For example: “Use an agreed test register of open orders to prepare a draft list of items whose delivery dates a manager needs to clarify.” Not “manage procurement,” “connect every system” or “promise customers a delivery date without review.”

The [current GolemWorkers service description](https://golemworkers.com/?lang=ru) covers examining real tasks, agreeing the first scope and estimate, connecting data, testing with staff, training and expanding according to results. **The actual pilot scope must be agreed for your task.** The single-system example below does not establish that a ready connector exists for your software.

A general-purpose agent can perform different tasks and reuse suitable tools. You do not need to commission a separate bot for every operation in advance. But a new source, permission or action changes the verification boundary even when the platform stays the same.

## Turn the director's request into usable inputs

In the teaching example, a manager reviews open orders every morning. The desired output is not a delivery forecast. It is a question list: which order has no confirmed date, which record conflicts with an agreed rule, and who should receive the clarification request?

The team brings 30 synthetic records to the discussion: 20 ordinary records, five with no date and five with conflicting fields. This is the composition of a teaching set, **not a model result** or sufficient evidence of reliability. Expected behavior is defined before each record is tested. The model must not fill a missing date from general knowledge; a disputed item must be flagged for a person.

Before an estimate, the buyer prepares:

- the current operation and an example of the desired draft;
- the system name, version, deployment mode, interface owner and test environment;
- permitted fields, input and output languages, and data-handling rules;
- ordinary and difficult examples with agreed expected outcomes;
- a process owner, staff reviewer and IT contact;
- excluded actions and a way to resume manual work.

A nonconfidential system sketch and synthetic inputs are enough for the initial discussion. Working documents follow only after access and processing arrangements are agreed. Server geography and model requests need a separate [data-flow map](https://golemworkers.com/articles/ai-agent-hosting-kazakhstan-data-flow-map); a pilot charter does not replace that review.

The integrator should return more than a technology name. Separate verified capabilities from open dependencies: “Read the test register through an agreed interface; availability of the required fields and restrictions in your version remain unconfirmed.” A manual export can support a preliminary experiment when no interface is available yet. It cannot be presented as a tested integration.

## Five handoffs that change what “ready” means

Keep this table with the scope discussion. On a phone, scroll it horizontally. It is an author-designed delivery template, not a standard GolemWorkers contract or mandatory procedure.

| Stage | Evidence handed over | Decision owner | What it does not establish |
| --- | --- | --- | --- |
| Scope agreed | Process charter, inputs and outputs, exclusions, open dependencies, change procedure | Process owner and integrator | Interface availability or a confirmed timeline |
| Access demonstrated | Receipt for a test read of the required object, system version and permitted fields | Customer IT with the integrator | A correct draft from the complete workflow |
| Integration scenario tested | Input → read → draft → exception record on agreed examples | Integrator; staff reviewer checks meaning | Acceptance criteria met or production authorization |
| Pilot findings reviewed | Agreed sample, defects, rework and a decision to continue, change or stop | Process owner with reviewers | Completed user training or permission to launch |
| Rollout separately authorized | Launch decision, demonstrated training, support ownership and manual fallback | Authorized customer representative and responsible implementers | Guaranteed payback, permanent compatibility or an SLA |

**Access is only the second stage**, not shorthand for the rest. A Windows connection or an AX test-stand demonstration establishes only what was shown on that setup. The production system's versions, permissions, data and workflow need their own verification.

[Microsoft's AI planning guidance](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/ai/plan) recommends focused proofs of concept to validate technical feasibility and business value, then refining later timeline estimates using observed complexity and testing cycles. That is a useful planning principle, not a requirement to use Azure or evidence of a particular GolemWorkers deployment.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/d5d34bab76b0ca454628ef11a99911940d34fbe0/articles/kz-b2b-pilot-charter/stages.webp" alt="Five separate stages: access and a connection do not establish tested integration or launch authority" width="960" height="540" loading="lazy"><figcaption>Review evidence at each handoff separately. Conceptual illustration.</figcaption></figure>

## The integrator cannot supply every owner

The process owner decides what output matters and whether further work is worthwhile. A staff reviewer knows why a particular order must be excluded from the final list. IT confirms the interface, permissions and environment constraints. A small company can combine roles, but the charter still needs a named person for each responsibility, not “the sales department.”

The integrator investigates the connection, configures the workflow, retains inspectable results and explains limitations. It cannot decide which business errors the customer should tolerate or appoint the employee who will check drafts every day. Equally, the customer should not treat the existence of a running agent as proof that the commissioned scope is complete.

[Microsoft's AI adoption guidance](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/strategy) explicitly addresses organizational conditions, decision rights and workforce training. A small team need not infer that it requires a separate AI office. Named people and clear decisions matter more here than a new organizational structure.

Agree who reviews a disputed example, when they can do so, where changes are recorded and who authorizes the next stage. A timeline promised before those people are available leaves a dependency outside the estimate. Investigation, testing and review dates are recorded after the task is examined; this article offers no “pilot in N days” commitment.

## One extra request can change the engagement

Return to the draft order list. After the demonstration, a director says: “Now send it directly to the customer from email.” The text already exists. But the request adds another system, a recipient, a data transfer and an external action. A repeat run might send the same message twice; a draft error now leaves the team.

That is not a reason to refuse expansion. It is a reason to record the change separately: the new input or output, interface, permissions, owner, additional tests and effect on cost and timing. Until a decision is made, the old boundary remains: a local draft for the manager. Action authority has its own [permissions and approval matrix](https://golemworkers.com/articles/ai-agent-permissions-approval-action-log).

An estimate should distinguish **reused components, configuration work, and remaining investigation or development**. An existing reader component may fit. Field mapping, version restrictions and error behavior still need checking. Reuse alone does not establish a particular price reduction.

Training should also end in a demonstrated outcome, not just a meeting. A staff member should be able to check the draft against its source, notice an omission, route an exception and continue manually when the agent stops. Demonstrate those actions on a difficult example. Server costs, model usage or subscriptions, integration work and support must be agreed explicitly rather than silently collapsed into one “AI price.”

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/d5d34bab76b0ca454628ef11a99911940d34fbe0/articles/kz-b2b-pilot-charter/reuse.webp" alt="A team adapts reusable components and learns to review the output" width="960" height="540" loading="lazy"><figcaption>Reuse does not remove configuration, verification or training. Conceptual illustration.</figcaption></figure>

## Bring a charter to the first meeting

[Download the English pilot charter](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/d5d34bab76b0ca454628ef11a99911940d34fbe0/articles/kz-b2b-pilot-charter/artifact/pilot-charter.en.md). It includes fillable fields, a teaching example, a dependency register and a scope-change rule. The adjacent `pilot-charter.sample.json` and `pilot_charter_fixture.py` provide a reproducible exercise. Download both into the same directory and run `python3 pilot_charter_fixture.py` to check 14 predefined situations.

The teaching sample contains an access receipt only: the classifier returns `ACCESS_ONLY`, not launch readiness. Completing the remaining evidence declarations yields `DECLARED_ROLLOUT_DECISION`. Missing integration evidence, an absent owner or adding a second system without revising the boundary fails the exercise. **These are declared-field checks**, not verification of document authenticity, model quality, actual access, security or launch authority. A string containing a report name replaces neither the report nor a human decision.

The charter's core fits on a page: process → boundary → input/output → people → dependencies → stage evidence → decision → changes. It does not calculate impact for you. Measuring acceptance on comparable tasks is a separate question; the [pilot budget in KZT](https://golemworkers.com/articles/ai-agent-implementation-cost-pilot-budget-kzt) can support the preliminary financial discussion.

Sources were checked on 25 November 2026; the service offer may change. The [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) explicitly describes its suggestions as voluntary, not a universal checklist. Our charter is an author-created working tool, not certification or a finding of compliance with Kazakhstan law. No live CRM, model or customer deployment was tested. No timeline, price, ROI, SLA or ready integration is promised.

[Describe your process to discuss a GolemWorkers pilot](https://golemworkers.com/application/?lang=en). Bring the operation, system, desired output and the charter's open questions. Do not attach passwords or confidential customer documents to the initial enquiry. The form's main fields are English; the shared cookie banner and root HTML language are also English. The next outcome is an agreed boundary and dependency list, not automatic permission to process working data.
