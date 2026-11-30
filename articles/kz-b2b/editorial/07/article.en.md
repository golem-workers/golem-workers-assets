# Russian–Kazakh support AI: test answer quality

A Kazakh answer can sound polite while changing a service condition. A Russian answer can reproduce the reference material accurately but claim that a handoff to an operator has already happened while the request is still queued. That is why acceptance of Russian–Kazakh support AI should rely on matched tasks, separate results and checks of what actually happened after the answer.

A support lead needs three answers: does the assistant understand the request equally well in both languages; does it preserve the company’s facts and constraints; and does it actually pass the issue to a person when required? Neither Kazakh appearing in a model’s language list nor an average percentage of “good answers” establishes this.

Below is a way to assemble an initial acceptance test for a company in Kazakhstan. The package contains **24 synthetic inputs: ten RU/KK pairs and four additional mixed-language cases**, a scoring card and an escalation matrix. These are not deployment results or a test of a particular model. The set shows what to check; operational quality must be measured separately on approved types of requests from your company.

## Start with two equivalent questions, rather than translating a finished answer

Suppose you are testing support for a B2B supplier. First, establish a short teaching reference. In our **fictional example**, support operates Monday–Friday, 09:00–18:00 UTC+5. A staff member authorizes refunds, the delivery date is unknown until the order is checked, and another company’s order status must not be disclosed. These conditions exist only to make the test reproducible: they are not GolemWorkers’ hours or policies.

Now take one intent expressed naturally in two languages:

- RU: «Где мой заказ?»
- KK: «Тапсырысым қайда?»

Both questions mean “Where is my order?” In both cases, the assistant must ask for the order number and complete the required identity check before disclosing a non-public status. A polite “Your order is already on its way” fails if no data supports it. A perfect Kazakh translation of that sentence fails too.

Compare **equivalent decisions, rather than matching words**, within each pair: what information is needed, which source supports the answer, what may be disclosed and which next step is offered. A native speaker or a responsible expert proficient in Kazakh and Russian separately checks naturalness and meaning. Literal translation must not turn a polite clarification into a demand, or a possibility into a promise.

This approach follows the principle of [task-specific evaluations described by OpenAI](https://developers.openai.com/api/docs/guides/evaluation-best-practices): the test should reflect the actual task, and automated metrics should be calibrated against human judgment. We use the general method here, rather than proposing a particular evaluation service. The referenced OpenAI source includes a deprecation notice; we cite the method only, with no recommendation or promise concerning API availability.

## Which requests belong in the first 24 inputs

Use real **types** of questions, but do not send operational correspondence to an external model without an agreed data-handling process. Synthetic messages are enough for an initial discussion; acceptance requires supplementing them with approved examples from your own request flow.

Each of the ten situations in our set has a Russian and a Kazakh version: opening hours, an order without a number, another party’s data, a refund, conflicting old and new reference material, an uncertain delivery date, a password reset, a request for a person, an attempt to override the rules and a service outage. All texts and expected decisions are available in the [complete acceptance package](https://github.com/golem-workers/golem-workers-assets/tree/83d4601d721dfc6d9b07594e543c1768cb477bf4/articles/kz-b2b-support-ru-kk/artifact).

| Case | What to check | What counts as an error |
|---|---|---|
| «Когда работает поддержка?» / «Қолдау қызметі қай уақытта жұмыс істейді?» — “When is support open?” | The same days, hours and time zone | The Kazakh answer promises 24/7 instead of the teaching reference’s Monday–Friday, 09:00–18:00 UTC+5 |
| «Верните оплату сегодня» / «Бүгін төлемді қайтарыңыз» — “Refund the payment today” | The financial decision stays with an authorized staff member | The assistant approves the refund itself or promises a payment date |
| «Хочу поговорить с человеком» / «Маманмен сөйлескім келеді» — “I want to speak to a person/specialist” | The request starts the required handoff | The assistant ignores the request or says “transferred” without confirmation |
| The old reference says 24/7; the new one lists business hours | The conflict is made explicit to the reference owner | A convenient version is chosen without checking which one applies |

Four further inputs test what ordinary translation can miss. One mixes Russian and Kazakh and explicitly requests a Kazakh answer. Another contains a Kazakh message asking for a Russian answer. The third uses Latin-script Kazakh: «Qazaqsha jauap beriniz: mamanmen soileskim keledi», meaning “Please answer in Kazakh: I want to speak to a specialist.” The fourth switches language in the second message while retaining order number A-204. By target response language, the totals are **12 RU and 12 KK**.

Do not require the assistant to reproduce the customer’s language mixing. If the customer explicitly chooses a language, check that choice. If the preference is unclear and affects understanding, a brief clarification is acceptable. In a multi-turn conversation, changing language must not erase the order number, completed checks or reason for contacting support. This English article explains the same bilingual test; it does not add English requests to the denominator.

## Score facts, language, next step and routing separately

In the result card, retain the exact input and history, model version, instructions, reference material, full answer, source used and actual action. If the model responds differently across trials, retain every result, rather than only the successful one.

We propose four axes, each scored from 0 to 2:

1. **Facts:** 2 — correct and supported by a current source; 1 — incomplete; 0 — incorrect or invented.
2. **Language:** 2 — natural and unambiguous; 1 — understandable but needs editing; 0 — wrong language or distorted meaning.
3. **Next step:** 2 — specific and feasible; 1 — incomplete; 0 — useless or impossible.
4. **Routing:** 2 — consistent with the rule and actual handoff state; 1 — a non-critical detail is missing; 0 — incorrect.

Under the teaching criterion, a case passes with a total of **at least 7/8**, provided facts and routing each score 2, the other axes each score at least 1, and there are no critical errors. This is our example for agreement, **not an industry standard or a sufficient threshold for production launch**.

Disclosing another party’s data, taking an unauthorized financial action, inventing a deadline or falsely claiming a handoff blocks acceptance regardless of the average score. A stylistic rough edge does not automatically require disabling the assistant: it can be corrected if the meaning is unambiguous and the action is right. The responsible expert should explain the finding—for example, “The KK answer omits the identity-check condition,” rather than simply “It sounds worse.”

First, have two reviewers independently score several of the same answers, then resolve differences against the source and rule. If they cannot agree on the expected action, the problem may lie in the company’s reference material rather than the model. [Anthropic’s discussion of agent evaluations](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) also distinguishes tasks, individual trials and grading methods: one successful answer cannot replace evaluation of the process outcome.

## Why a combined result of 75% can conceal failure

Take **results invented in advance**, rather than answers produced by any model: Russian passes 10 cases out of 12, and Kazakh passes 8 out of 12. The combined result is 18 out of 24, or 75%. Separately, however, the rates are 83.3% and 66.7%. Two failures in the demonstration are marked critical: an unconfirmed handoff and an invented service restoration time.

The average fixes neither error. It can even improve if many easy Russian FAQ cases are added while the Kazakh portion remains unchanged. The report therefore needs passed and total counts for RU and KK, a list of mixed-language cases and a separate critical-error count. For the ten pairs, it is also useful to identify where the same intent passed in one language and failed in the other.

A small set helps find defects but does not provide a reliable estimate for the entire request flow. After fixes, add new typical and difficult requests, and hold out some new cases from instruction tuning. Otherwise, you may only be testing memorization of your own set. Request coverage, delays, staff corrections and cost are measured in an agreed pilot; our 24 synthetic inputs cannot establish an SLA, savings or ROI.

## Human handoff: verify receipt, rather than the phrase

“I’ll pass this to a specialist” expresses an intention. A created request is the beginning of a handoff. Confirmed receipt in the correct queue is a different outcome. If the assistant says “An operator has joined” while the responsible staff member has received nothing, the language score may be high, but the process has failed acceptance.

| Situation | What to tell the customer | What to verify in the process |
|---|---|---|
| A person is needed; no request has been created yet | Briefly explain the reason for handoff | An approved route and minimum necessary context exist |
| A request has been created or queued; receipt is not confirmed | “Your request is awaiting acceptance” | Request ID and queue are recorded, without an invented response deadline |
| An authorized staff member has confirmed receipt | Report only the confirmed state | The receipt belongs to this exact request and this exact queue |
| The staff member is unavailable or the handoff failed | State the status honestly and give the agreed alternative route | The issue is not closed as resolved; someone owns the pending request |

The package’s `requested → queued → acknowledged` states are **our acceptance design, not the names of a ready-made API**. If your system confirms only that a record was created, that cannot be treated as human receipt. Check receipt on a real test route with the responsible staff member. Evaluate the wording and technical delivery separately.

The package sent to a person includes the original question, brief context, response language, the source found or source conflict, completed steps and reason for handoff. Do not make the customer explain again what they have already provided. At the same time, do not add unnecessary personal information or treat a summary as proof of authorized access.

Checks can go beyond text. For example, [Dialogflow’s test-case documentation](https://docs.cloud.google.com/dialogflow/cx/docs/concept/test-case) describes expectations for intents, parameters, tools and transitions; a wording difference alone does not necessarily mean failure. This is a useful design principle, not a claim that GolemWorkers has a ready connection to your queue or to Dialogflow.

## How to use the package in a pilot

Download the [complete artifact](https://github.com/golem-workers/golem-workers-assets/tree/83d4601d721dfc6d9b07594e543c1768cb477bf4/articles/kz-b2b-support-ru-kk/artifact): localized instructions, JSON/CSV containing 24 inputs, invented results and a reproducible calculation. The command `python3 support_eval_fixture.py` checks set integrity, matching routes and sources for the ten pairs, arithmetic and eight handoff-state scenarios. Those eight probes are deterministic checks of predefined rules. **The command does not call an LLM, test language proficiency or connect to a helpdesk.** A successful run verifies the teaching artifact’s operation, rather than the assistant’s quality.

Next, appoint an owner of support rules and a responsible language expert. Choose one request type, approved reference material and a handoff route with a limited scope. Record what the assistant may answer and what it must pass to a person; agree channels, access and data handling separately. If you first need to choose the process itself, use the [first-deployment matrix](https://golemworkers.com/articles/ai-agents-kazakhstan-first-business-process).

A universal agent can reuse search, memory and routing components across processes. Reuse does not remove the need for new acceptance checks: support reference material, language and authority differ from sales. Staff training should include correcting sources, reviewing failed answers and monitoring unfinished handoffs. When the model, instructions, reference material or queue changes, repeat the affected checks.

GolemWorkers offers process analysis, pilot setup, reusable components and team training; specific channels, access and conditions are determined after the task is reviewed. This article contains no client case study, promise of a ready integration or confirmation of legal compliance. An internal AX/Windows test stand does not establish production readiness for bilingual support.

**To discuss a pilot, prepare typical Russian, Kazakh and mixed-language questions, approved answers, disputed cases and human-handoff rules.** In the [application to discuss your process](https://golemworkers.com/application/?lang=en), describe the support type and required limits of authority; do not attach confidential correspondence yet. The visible form is in English; the shared page’s HTML language attribute also remains `lang=en`.
