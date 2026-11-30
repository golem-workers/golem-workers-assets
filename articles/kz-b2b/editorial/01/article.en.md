# AI Agents for Business in Kazakhstan: Which Process Should You Start With?

The owner of a trading company usually has more than one “task for AI”: sales staff copy requests from emails, look up items in price lists, clarify terms and prepare quotations. Tackling the whole list at once makes it hard to tell what went wrong if the results fall short.

The first useful step is to choose **one recurring operation with accessible data, a verifiable output and a limited cost of error**. It need not be the most expensive operation or the one where you most want to remove human involvement.

Below are a practical selection matrix, a trading-company example and a process brief template. They will help you bring a specific task to a pilot discussion, rather than a general wish to “implement artificial intelligence”.

## How to choose the first operation

### Define the output, rather than replacing a job role

“An agent instead of a sales manager” is too broad a brief. It combines negotiation, information retrieval, pricing, data entry and responsibility to the customer.

A more useful brief would be:

> Turn an incoming email into a draft request: items, quantities, deadline, missing information and references to the relevant email passages. A sales manager reviews the output; nothing is sent to the customer automatically.

This operation has a beginning, an end and a reviewer. You can perform it manually, measure it and compare it with the assisted version.

An agent’s useful output need not be a chat reply. It could be a table, a draft document or a proposed change to a record. Reading data, preparing a draft and writing to a live business system require different levels of authority. For a first pilot, stopping at a draft is often sensible.

When a function implemented in an application is called, the model generates a request and the application code performs the corresponding action. The existence of this mechanism alone does not establish that an integration is ready or that the output is correct [2].

### Start with four eligibility conditions

Before assigning scores, answer four questions. A task’s frequency cannot compensate for a lack of permission to use its data.

1. **Is someone responsible for the process?** They explain the current work, resolve ambiguous cases and accept the output. If no one has this responsibility, appoint an owner before connecting an agent.

2. **Can the selected data be used within the agreed environment?** You need to know which fields the assistant receives, where the model and tools run, and where files and logs are stored. If this is unclear, start with synthetic examples rather than customer correspondence. This preparation alone does not establish compliance with Kazakhstan’s legal requirements.

3. **Can an incorrect output be identified?** You need the source, the expected fields and a review rule. “It looks like a good answer” is not an adequate criterion for prices, business details or product quantities.

4. **Can an error be contained within the pilot?** For example, the assistant saves a draft rather than sending a quotation or changing records in the accounting system. Permissions and the interface must enforce this restriction; a written instruction to “send nothing” is not enough.

If even one question remains unanswered, that does not rule out all automation. It identifies specific preparation: appoint an owner, agree on data use, define the review or restrict the action.

![Four sequential eligibility conditions before launching a pilot](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/f7d154fb94c96fe8f1926a81d4a25ab3f8ca0c54/articles/kz-b2b-first-process/four-admission-gates.webp)

*Check the four eligibility conditions first; only then compare process scores. Conceptual illustration.*

### The matrix: compare three processes against six criteria

Take three real operations and score each criterion from 0 to 2. This is **an author-developed tool for discussing priorities, not a validated return-on-investment model**. The scores compare candidates within your company; they do not predict implementation success.

On a phone, scroll the table horizontally.

| Criterion | 0 points | 1 point | 2 points |
| --- | --- | --- | --- |
| Recurrence | One-off tasks that differ each time | Recurring, but volume is low or unknown | A regular flow, with volume supported by a log |
| Manual effort | The work is already almost fully automated | Manual steps exist, but time has not yet been measured | Measurements show substantial recurring effort |
| Input availability | No authorized source or access | Data cleaning, export or access setup is needed | An authorized digital input and a current version are available |
| Verifiability | No agreed reference standard | Lengthy expert assessment is needed | A reviewer can quickly check the output against the source |
| Containment of consequences | An error immediately affects money or commitments | An additional approval mechanism is needed | Draft mode technically restricts the action |
| Team readiness | No owner or reviewer | An owner exists, but the working procedure is not agreed | An owner, reviewer and manual fallback are assigned |

Add the six scores: the maximum is 12. First exclude candidates that fail the eligibility conditions. Then consider those with the highest totals. If scores are tied, choose the narrower operation with fewer dependencies and a less costly review. There is no universal passing score.

Keep evidence alongside each score: “120 emails per month”, “15 operations timed”, “access limited to a test folder”. Without evidence, do not award the maximum score on instinct.

## Example: a trading company and three candidates

**The company, incoming messages, volumes and scores below are entirely synthetic. This is neither a GolemWorkers customer case study nor the result of an actual pilot.**

A hypothetical company in Almaty sells equipment. Requests arrive in Russian and sometimes Kazakh, the price list is in KZT, and the accounting system has its own access rules. The manager is considering three operations.

On a phone, scroll the table horizontally.

| Operation | Recurrence | Manual effort | Inputs | Review | Consequences | Team | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Email → draft request without prices | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| Finding answers in internal instructions | 2 | 1 | 1 | 1 | 2 | 2 | 9 |
| Automatically approving a discount and sending a quotation | — | — | — | — | — | — | Not eligible |

The first candidate wins because of the conditions in this example, rather than because email extraction is always more useful than search. Authorized inputs are available, a sales manager can check every field, and the assistant has no permission to send anything. For search, access to the documents is authorized, but their versions have not yet been sorted out: before the pilot, the team must select approved, current instructions and rules for answering.

Automatic discounts are ineligible because authority to change prices and send commercial terms has not been agreed. Preparing a draft quotation after a separate review of the rules is a different, narrower candidate. It must be scored afresh, rather than inheriting scores from the risky scenario.

![An incoming email becomes a draft for human review rather than automatic sending](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/f7d154fb94c96fe8f1926a81d4a25ab3f8ca0c54/articles/kz-b2b-first-process/human-reviewed-draft.webp)

*In the first scenario, the assistant prepares a draft. Human review and permission to send are separate steps. Conceptual illustration.*

### What the first pilot actually does

Synthetic input, translated from Russian:

> We need 20 units of product A and 5 units of product B, delivered to Almaty. Preferably by November 25. Please send your terms.

A draft that can be checked:

- product A — 20 units; product B — 5 units;

- city — Almaty;

- requested deadline — by November 25; no year specified;

- clarification needed: exact item codes, delivery address and year;

- price, availability, discount and confirmed delivery date — **not determined**;

- the source for each extracted field is the corresponding passage in the email.

The assistant does not turn the buyer’s preference into a supplier’s promise or guess an item code. For an email in Kazakh, a competent employee checks the same set of fields; mixed-language messages and ambiguous wording are added to the test examples. A Russian interface does not establish quality in Kazakh.

An agreed data export or a test folder is enough at the first stage. Do not promise in advance to connect any CRM, 1C or legacy ERP: the specific version, API, network and permissions need separate checks. If one source is enough to test the idea, do not add email, CRM and the accounting system all at once.

### Make sure the problem is significant enough

Before the pilot, measure reading, clarification, data transfer and corrections as well as typing time. Record waiting time separately: an hour between an email and a reply does not mean an hour of employee work.

Suppose the synthetic example has 120 suitable emails per month, and measurements show 12 minutes of active work per email: **120 × 12 / 60 = 24 hours per month**. This is the baseline manual workload, not a savings forecast. You cannot assume all 24 hours will disappear: review, exceptions and corrections will remain.

This is enough for an initial selection. If an operation occurs twice a month and takes five minutes, a complex integration is unlikely to be an obvious first choice without another substantial reason. An infrequent operation with a high risk of error needs a separate assessment: its value may lie in quality, but that does not authorize immediately handing the decision to an agent.

Calculate pilot and maintenance costs in KZT separately from time freed up. Neither an employee’s salary nor an impressive demo result proves cash savings on its own.

## What to prepare before discussing a pilot

### Not every candidate needs an agent

If the work consists of reliably transferring fields between two systems according to an exact rule, start with conventional automation. If an employee needs a one-off text based on supplied context, an assistant without an integration may be enough.

An agent with tools is worth considering when the task requires interpreting ambiguous input, consulting authorized sources and choosing the next step. That choice adds complexity and a need for oversight. Anthropic recommends starting with the simplest working solution and increasing complexity only when the need is demonstrated [1].

In our example, first check extraction quality and whether the draft helps the employee. If a short, fixed workflow solves the entire task, that is a good selection outcome, even if a sophisticated agent is unnecessary.

### A general-purpose platform with a narrowly scoped first launch

A general-purpose agent can provide a foundation for different tasks. That is no reason to enable all its capabilities in the first pilot. The process and permissions define the implementation boundary, rather than the breadth of a demonstration.

When discussing a solution, separate three parts:

- **What can be reused:** the platform, approved tools, templates and checks, once their suitability is confirmed.

- **What needs company-specific configuration:** request fields, sources, roles, language examples and quality criteria.

- **What requires investigation or development:** connecting a particular ERP, access requirements and handling unusual exceptions.

This distinction helps define the scope without promising a universal ready-made connector or severalfold savings. Access to an ERP test environment, for example, would establish access to that environment alone, rather than readiness for integration into the live system.

Employee training is a separate part of implementation: what may be shared with the assistant, how to review a draft, when to stop an operation and whom to tell about an error. Without this, a technically functioning integration does not yet amount to a working business process.

### Bring a one-page brief rather than an abstract wish

Copy and complete the template. Do not attach customer documents or access secrets to your first enquiry.

> **Process:** what recurs, and in which team.
> 
> 
> **Start → output:** what input triggers the work; the specific draft or document required as output.
> 
> 
> **Volume and manual time:** how many operations; how they were measured and with what sample.
> 
> 
> **Sources:** applications, versions and formats; which permissions still need checking.
> 
> 
> **Languages:** Russian, Kazakh and mixed-language messages; who checks terminology.
> 
> 
> **Authority:** what may only be read; what may be drafted; what is prohibited without human involvement.
> 
> 
> **Review:** who checks the output, and which errors are unacceptable.
> 
> 
> **Exceptions:** incomplete inputs, duplicates and unavailable sources; how to return to manual work.
> 
> 
> **Decision after the pilot:** which observations would justify continuing, revising or stopping.

For the initial review set, include a normal request, a missing quantity, an unclear item code, a duplicate email and an impossible deadline. Specify the expected action for each in advance: extract, request clarification, flag a duplicate or refer to a person. This is a starting set for designing checks, not evidence of production reliability.

GolemWorkers describes its initial format as one application, a small group of employees and one process; scope, timing and cost are agreed after reviewing the task. The offer includes setting up access and approvals, training participants and comparing results with the original work. Stopping the pilot if it brings no benefit is an acceptable outcome [3].

**Next step:** [describe one process to discuss a GolemWorkers pilot](https://b2b.golemworkers.com/application/?lang=ru) (the application form is in Russian). You can start with the completed template without customer data. This is an enquiry to discuss a task, not a promise of a fixed price or deadline.

A first process is well chosen when you can describe it, safely restrict its scope, check its output and compare it with manual work. A long list of AI capabilities is unnecessary for that.

### Sources

Checked on November 10, 2026. The matrix and demonstration examples were developed by the author; external sources do not validate their scores or establish pilot results.

1. [Anthropic — Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): the distinction between fixed workflows and agents, the principle of minimum necessary complexity, evaluation and oversight.

2. [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling): calling functions implemented in an application and executing them through application code. This describes the mechanism; it does not confirm any specific GolemWorkers integration.

3. [GolemWorkers — Russian-language offer](https://b2b.golemworkers.com/?lang=ru): pilot boundaries and the approach to assessment.

For a technical follow-up: [how AI workflow automation works](https://golemworkers.com/articles/what-is-ai-workflow-automation) — an English-language article about execution management, rather than a replacement for the first-process selection matrix.
