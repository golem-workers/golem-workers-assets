# Who maintains an AI agent after launch?

An API changes, finance approves a new discount rule, and a model provider announces retirement. To an employee, all three can look like the same problem: “the agent no longer works properly.” They need different owners and different repairs. If the maintenance agreement ends at “contact the developer,” the business process has no clear owner when ownership matters most.

Assign AI agent maintenance before handing an accepted pilot into regular operation. The process owner decides whether a result is acceptable. A technical maintainer repairs the component. An operations coordinator contains the affected action and arranges manual work. A data owner confirms the current business rule. These are roles, not necessarily four additional employees. One person in a small company may hold several roles, but their backup and decision boundaries still need to be explicit.

## Three changes that need different recovery paths

**The API changed.** A synthetic agent receives HTTP 200, but a required customer field is missing from the response. Server availability does not establish usable business data. The repair is to check the response contract and adapter, not ask the model to infer the missing value. Pause the dependent write until it has been checked. Keep other operations running only if their separation from the affected action is established.

Distinguish access errors, rate limits and writes with an unknown outcome. For example, [GitHub documents](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) handling `retry-after`, waiting for a rate-limit reset and using bounded retries. That is guidance for its API, not permission to retry every CRM request indefinitely. Check the documentation for the actual target system. A retry after a timeout can create a duplicate when the first write succeeded but its response was lost.

**The model is unavailable.** [Anthropic’s lifecycle documentation](https://platform.claude.com/docs/en/about-claude/model-deprecations) distinguishes a deprecated model, which still operates while being phased out, from a retired model, to which requests fail. Partner-operated platforms can have different schedules. A dependency register needs the exact model identifier, the platform actually providing access, a person responsible for notices and the next review date. Restoring a saved prompt cannot restore a retired external model. The continuity path is a tested replacement or manual work, not an automatic switch to any available model with different data-processing boundaries.

**The business rule changed.** Everything responds normally, but the agent uses a discount from `price-v7` after `price-v8` takes effect. Restarting the server is not enough. The rule owner confirms the effective date; the maintainer checks the source, index and cache; employees receive the updated review rule. Rolling back to a technically functional old instruction can restore precisely the wrong behavior.

These are independent cases. The examples below are synthetic teaching material, not a GolemWorkers customer deployment or a test of live APIs or models.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/91ef7d7e6dbb0cfc02584ba65a0b684795a23db4/articles/kz-b2b-operations/contain.webp" alt="An operator closes the agent path and routes tasks to a manual tray" width="960" height="540" loading="lazy"><figcaption>Containment and manual continuity are separate verifiable steps. Conceptual illustration.</figcaption></figure>

## Separate the decision owner from the person doing the work

In a RACI matrix, **R** performs the work, **A** is the single accountable decision owner, **C** is consulted and **I** is informed. A/R combines accountability and execution. Here B is the business process owner, O the operations coordinator, T the technical maintainer and D the data and rule owner.

| Activity | B | O | T | D |
|---|---|---|---|---|
| Receive a signal and open the incident record | I | A/R | C | I |
| Pause the action and activate manual work | C | A/R | R | I |
| Repair the adapter or prepare a replacement model | I | C | A/R | C |
| Approve a changed business rule | A | I | C | R |
| Reconcile unfinished tasks and side effects | A | R | C | C |
| Authorize a limited return to service | A | R | C | C |

The coordinator needs actual authority to stop an action when a pre-agreed condition occurs. Containment should not depend on the director being reachable at that moment. Return to service is a separate decision by the process owner. Suspected disclosure or an unauthorized action also requires the company’s security contact and incident procedure; this four-role table does not replace them.

[Google’s SRE incident practice](https://sre.google/sre-book/managing-incidents/) is useful for its separation of incident command, technical operations and communication, its living state record and its explicit handoff. A small team can adapt those principles using a protected record and an assigned coordinator rather than building a large on-call department.

## Eight tasks you must not simply replay

Suppose proposal-draft creation stops at 08:30 Almaty time. Eight synthetic tasks are in the affected queue. A target-system check establishes that three drafts already exist and two definitely do not. The outcome of the remaining three is unknown. There are no customer emails or payments in this example.

After repairing the adapter, replaying all eight is not recovery. Link the three confirmed results to their original tasks instead of creating them again. The two confirmed-absent records can become controlled retry candidates only after checking duplicate protection and obtaining authorization. Keep the three unknown outcomes blocked pending reconciliation using a correlation identifier, the target’s audit record or a manual check by an authorized employee.

The accounting is **8 = 3 confirmed + 2 absent + 3 unknown**. Only two tasks are retry candidates, not automatically authorized retries. “The request failed” does not establish that no business effect occurred. Similarly, [Anthropic’s evaluation guidance](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) distinguishes what an agent says from the final state of the environment.

The [English RACI and operating runbook](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/91ef7d7e6dbb0cfc02584ba65a0b684795a23db4/articles/kz-b2b-operations/artifact/operations-runbook.en.md) contains the queue, three independent change cases and explicit return-to-service conditions. A JSON example and Python check are provided alongside it. The check validates declared states and routing in synthetic records; it does not authenticate logs, evaluate an LLM or prove integration reliability. Replace role labels with actual names and contact routes. Do not put credentials or customer documents in the template.

## The record from detection to return

A runbook is a short instruction for a particular failure. It must explain where employees will continue working, not just what the developer should fix.

1. **Record the signal.** Capture time with the `Asia/Almaty` zone, affected operation, model, adapter, instruction and source versions, task identifiers and observed effects. Keep only necessary information in an access-controlled record with an agreed retention period.
2. **Contain the effects.** Stop the affected action, or the whole process if the boundary is unknown. Record who stopped it and how they checked that new actions no longer occur. Preserve the queue.
3. **Hand work to a person.** Name the employee and backup, available manual tool, queue order and way to mark completed work. If the manual path has not been checked, record “process suspended,” not “continuity provided.”
4. **Repair the cause.** Change the adapter, model or rule according to the diagnosis. Record authorization and version differences. Avoid bundling unrelated upgrades: they make a new deviation harder to attribute.
5. **Test and reconcile.** Check the affected scenario, neighboring controls, failure cases and human handoff. If the business process operates in Russian and Kazakh, test each language separately; a successful Russian response says nothing conclusive about Kazakh. Reconcile all eight tasks against their actual outcomes.
6. **Obtain restart authorization.** Give the process owner evidence, unresolved tasks and the proposed trial-flow boundary. Record the authorized volume, observer and stop condition. A functioning API does not by itself close the incident.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/91ef7d7e6dbb0cfc02584ba65a0b684795a23db4/articles/kz-b2b-operations/return.webp" alt="A maintainer compares two components before opening a limited flow" width="960" height="540" loading="lazy"><figcaption>A technical repair does not replace testing and return-to-service authorization. Conceptual illustration.</figcaption></figure>

After the limited trial, inspect real results and human corrections. If it fails, contain the action again; fixing code does not automatically authorize a wider rollout. Initial criteria can come from the [pilot acceptance record](https://golemworkers.com/articles/ai-agent-pilot-acceptance-quality-cost-per-task), but the operations record must also address changes since that assessment.

## Agree maintenance without inventing an SLA

Before paying for recurring support, ask for this matrix to be filled with names and agree coverage in Almaty time, including weekends and holidays. Separately define the reporting channel, acknowledgment and the next status-update time. Response time, recovery time and service availability are different commitments. None is promised here. If there is no overnight coverage, define an overnight mode: a safe stop or a constrained operation, not an unspoken assumption of round-the-clock help.

Agree what maintenance includes: reviewing provider notices, adapter compatibility, source freshness, post-change checks and employee training. A new integration, department or business process may require a separate estimate. State who controls limits and KZT-denominated spending, who pays for the model and infrastructure, and who transfers access and documentation when maintainers change. This article sets no price for an unagreed scope.

Universal agents and reusable components can reduce the need to start every change from scratch. They do not remove process-specific checks. A shared connector may affect several workflows, so record its dependents before updating it. Training includes recognizing a wrong result, using the manual path and handing responsibility to the next employee, not merely learning how to chat with the agent.

The [current GolemWorkers offer](https://golemworkers.com/?lang=en) separates maintenance, servers, integration and inference, with scope and recurring costs agreed before work. That is not evidence of a fixed maintenance price, a 24/7 SLA or an existing connector for your system. This article does not certify the legal compliance of a chosen data-processing arrangement.

**Next step:** describe one operating process, its systems, working hours and an event that should stop it. [Discuss the maintenance model](https://golemworkers.com/application/?lang=en). The form was checked in English; shared cookie controls and the root HTML language may remain English in localized journeys too. Do not submit passwords, keys or internal documents in the initial inquiry.
