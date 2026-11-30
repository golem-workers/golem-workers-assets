# AI agent quotes: prove component reuse before paying

A supplier labels its file reader “off the shelf” but lists 16 hours against the same module in the quotation. Which line should procurement approve? Striking all 16 hours would be premature. If eight hours build the reader and another eight map the buyer’s column names, an existing reader replaces only the first eight. The quotation should show both jobs separately.

The following comparison holds the deliverable constant. The useful question is not whether the supplier reuses software, but which work disappears, what proves it and what the buyer must still pay for. The Almaty trading company, hours and prices are fictional assumptions dated 29 November 2026. They are not market rates, GolemWorkers prices or results from a client deployment.

## Agree the same output before comparing prices

Consider an illustrative trading company in Almaty. From a permitted request file and a current price list, the system prepares a Russian- or Kazakh-language proposal draft, identifies the source of prices and sends discrepancies to a manager. It does not send anything to a customer or write to an ERP. The price list arrives as an agreed export; a live system connection is outside scope.

Both options must cover the same fields, input formats, languages, permissions, workload limits, exception handling and acceptance criteria. Agree the number of test cases separately: using an existing platform must not quietly shrink the test set. A file-only quote is not comparable with an order-writing integration. Start with the [offer comparison guide](https://golemworkers.com/articles/chatgpt-automation-ai-agent-compare-offers) for overall scope. Here, the narrower job is to examine the origin of each work item.

The FinOps Foundation recommends defining the estimation scenario and including shared services, platform adjustments and support [1]. That is technology-cost guidance, not Kazakhstan law or evidence for our hypothetical prices.

## Distinguish reuse, configuration and new development

| Category | What must already exist | Work that may remain chargeable | Evidence to request |
|---|---|---|---|
| Existing component | A versioned environment, library or adapter | Usage rights, deployment, compatibility checks and verification | Version, licence, permitted environment and test result |
| Configuration | A working mechanism with adjustable parameters | Fields, template, permissions and process rules | Changed parameters and before/after examples |
| New development | A missing capability | Code, tests, documentation and handover | Defined gap and separately accepted deliverable |

A line item may contain several categories, but separate their hours. A spreadsheet reader might already exist, its column mapping may need configuration, and an unsupported format may need new code. “We have a connector,” without a version and permitted actions, proves none of these.

Microsoft’s documentation for Dynamics 365 finance and operations links integration choices to real-time requirements, peak volume and frequency [2]. Successfully scheduling an asynchronous operation is not evidence that the job completed successfully. Result verification therefore remains work worth pricing. These documents do not establish compatibility with an older Axapta installation. Access to an AX/Windows test server is not proof of an integration or a production launch.

## A matched-scope estimate in KZT

Compare two hypothetical ways to produce the same draft. Option A builds the environment and adapter afresh. Option B uses suitable existing components. Both use an assumed rate of KZT 15,000 per hour. These are selected one-time delivery costs, not full total cost of ownership.

| Work | A: hours | B: hours | Evidence retained for B |
|---|---:|---:|---|
| Environment and startup | 12 | 4 | Version and repeatable deployment |
| File reading and draft assembly | 16 | 8 | Format, fields and saved output |
| Process rules and template | 8 | 8 | Current price list, exceptions and languages |
| Verification and regression | 10 | 10 | Same criteria and prohibited actions |
| Training and handover | 6 | 6 | Employee review and manual fallback |
| **Total** | **52** | **36** | The same accepted output |

A’s labour costs 52 × 15,000 = **KZT 780,000**. B’s labour costs 36 × 15,000 = **KZT 540,000**. If B also requires a hypothetical KZT 30,000 one-time usage right, its setup becomes **KZT 570,000**. The difference is **KZT 210,000**, not a claim of several-fold savings. Reuse avoids 16 construction hours but retains 36 hours, including configuration, verification and training.

Now assume B’s monthly fee exceeds A’s by KZT 20,000 at the same workload. Over six months, that adds KZT 120,000 and reduces B’s initial advantage to KZT 90,000. Over twelve months it adds KZT 240,000: **B costs KZT 30,000 more** across the differing cost items considered. No real supplier or invoice was tested.

Common costs have been cancelled out of this comparison, not assumed to be zero. Servers, inference, support, employee time and exit costs still need their own lines. All illustrative amounts are on the same pre-tax basis, with no currency conversion. In an actual quote, agree applicable taxes, invoice currency, exchange-rate date, billing period and licence limits. An unknown additional fee prevents a firm value conclusion. Use the separate [KZT pilot budget](https://golemworkers.com/articles/ai-agent-implementation-cost-pilot-budget-kzt) for payback analysis rather than treating this line-item comparison as ROI.


## Reconcile the revised quotation before approving payment

Suppose procurement retains quote B at KZT 570,000. The next revision adds “file reader adaptation”: eight hours, another KZT 120,000. The agreed file format, columns and output document have not changed. The revised total is KZT 690,000. Being cheaper than A at KZT 780,000 is not a reason to approve the new charge.

Match revisions **by deliverable, not by line description**. B already allows eight hours to map the columns in that file and save a draft. If the new line delivers the same thing, hold the KZT 120,000 for clarification and ask for a corrected quote. If the buyer has now requested a second, different file format, that is a new deliverable: price it as a change, outside the original comparison. An unexplained line is neither an automatic deduction nor an approved expense.

| Reconciliation field | Entry for this example |
|---|---|
| Original line and boundary | B-02: one agreed format, mapped columns, saved draft |
| Difference on revised line | B-02a: same format and output; no distinct deliverable identified |
| Amount held for clarification | 8 × 15,000 = KZT 120,000; request a breakdown |
| Evidence that would change the decision | Sample of a second format, a new processing rule and a separately deliverable result |

The line identifiers are fictional. On a real order, retain the quote revision, the change requester and the agreed output. Reconciliation does not establish whether an invoice is legally payable; it records which amount needs an explanation and why.

## The evidence register that lets you return an incomplete quote

Copy these fields for each component:

1. **Output and boundary:** what it reads, what it produces and which actions are prohibited.
2. **Component and version:** name, supplier and version or build identifier.
3. **Usage rights:** licence, subscription owner, term and consequences of stopping payment. An employee’s subscription is not permission for every automated use.
4. **Compatibility:** system version, format, network, permissions and the IT representative confirming the conditions.
5. **Evidence:** a permitted test-record reference, date, expected result and actual result. A demonstration of another process is not a substitute.
6. **Remaining work:** configuration, new development, verification and training, with separate hours and rates. Construction of an existing block must not quietly reappear under “configuration.”
7. **Acceptance and handover:** verifiable output, owner, manual-work instructions and what the client receives when changing suppliers.
8. **Payment and unknowns:** one-time and recurring amounts, limits, taxes, exclusions, the person resolving each uncertainty and a response date.

**Decision rule:** a missing version, licence, compatibility statement or evidence means “clarify,” not “ready” and not automatically “build again.” The comparison remains provisional until unknown work is assessed. This register supports procurement decisions; it is not a technical security audit or legal opinion.

The [English register template](estimate-register.en.md) includes two example rows and the calculation assumptions. Its companion `estimate_fixture.py` checks arithmetic and the completeness of declared fields. It cannot authenticate test records, establish code security or verify a live connector.

## A general-purpose platform still needs process-specific work

Existing tools, memory and a working environment may support several tasks. It can therefore make sense to extend one platform instead of purchasing a separate bot for each job title. A new process nevertheless changes data, permissions and quality criteria. A shared adapter also creates a dependency: an update may require regression checks across several workflows, not just the new one.

Anthropic describes simple composable patterns and warns that framework abstractions can hide complexity [3]. This is architectural guidance from a 2024 article that now carries a tooling-change caveat, not evidence for a particular saving percentage. Prove reuse on your inputs and check affected neighbouring scenarios.

GolemWorkers’ current offer separates integration, agent maintenance, servers and inference [4]. A platform is not a ready-made connection to every CRM or ERP. Handover should also teach staff to review drafts, detect errors and continue manually. Scope and terms are agreed after reviewing the task; this article promises no fixed price, timeline, ROI or SLA.

**Next step:** prepare one process, a non-client-data output example and a redacted quote. [Discuss the work breakdown and reuse](https://golemworkers.com/application/?lang=en). The English form was checked without submitting an enquiry; shared cookie controls and the root HTML language can remain English across locales. Do not submit passwords, keys or internal documents in the initial enquiry.

Sources checked on 29 November 2026: [1 — FinOps Planning & Estimating](https://www.finops.org/framework/capabilities/planning-estimating/), [2 — Microsoft integration patterns](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/integration-overview), [3 — Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents), [4 — current GolemWorkers offer](https://golemworkers.com/?lang=en). Sources support the principles and limitations, not the synthetic amounts.
