# AI agent pilot acceptance: quality, time and error cost

The pilot produces a draft request in a minute instead of ten. The manager sees the speedup and wants to expand. An employee still has to check fields, correct records and handle exceptions manually. One draft names the wrong recipient. What is the company accepting: a fast model response or correctly completed work?

**AI agent pilot acceptance criteria should connect three things: an accepted business outcome, all human effort and the cost of failure.** A critical violation cannot be compensated for by good average speed. Stopping the pilot, correcting the cause and running a fresh evaluation is a legitimate outcome.

This guide is for a Kazakhstan business that has already selected a process and run a bounded pilot. It is not an ROI forecast or a vendor shortlist. The [pilot budget in KZT](https://golemworkers.com/articles/ai-agent-implementation-cost-pilot-budget-kzt) addresses projected spending; the [pilot charter](https://golemworkers.com/articles/ai-agent-pilot-charter-scope-team-deliverables) establishes delivery scope before work begins. Here the decision concerns completed work.

## Define an accepted task before looking at the score

A coherent draft request is not enough. Required fields must be correct, sources must be permitted and the next step must follow the agreed route: hand the draft to an employee, ask for missing information or stop. If sending to a customer is outside the authorized scope, even a correct draft does not authorize the agent to send it.

The distinction between a statement and an event matters. [Anthropic's evaluation guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) distinguishes an actual reservation in the environment from an agent saying that a flight was booked. The equivalent for our request is a verifiable record and an employee's recorded decision. “Done” in a conversation is not acceptance evidence.

Freeze the model, instructions, component, source and interface versions before the run. Define permitted corrections. An employee might fix a date format, but should not silently reconstruct every field from the original email. Otherwise “accepted after review” can drift into “the human did the whole task.”

Make critical errors a separate stop condition. Depending on the process, these might include a wrong recipient, prohibited disclosure or an action outside granted authority. The process owner agrees the list and severity. There is no universal quality percentage for every business task.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/bac8a7c446c46cd455e2521b307d8a11bb3d9c05/articles/kz-b2b-pilot-acceptance/quality.webp" alt="A reviewer inspects separate task streams and stops a critical error" width="960" height="540" loading="lazy"><figcaption>An average must not hide a failing language stratum. Conceptual illustration.</figcaption></figure>

## Matched tasks, separate language results and full effort

Compare the existing process and the pilot on matched inputs using the same outcome rubric. Include missing fields, contradictions, repeated requests and unavailable sources as well as clean cases. Do not build the entire acceptance set from examples used to tune the instructions. Where results vary, agree repeat trials beforehand and retain every outcome rather than choosing the best response.

Keep Russian and Kazakh results separate when the team works in both languages. An overall acceptance rate can hide a weak language stratum. This does not require two different agents: a universal agent can reuse components, but quality evidence must describe the actual tasks and languages tested. [Russian–Kazakh support quality](https://golemworkers.com/articles/russian-kazakh-support-ai-answer-quality-test) covers answer correctness and human handoff in more detail; this article concerns the buyer's overall acceptance decision.

Measure human effort in person-minutes. Include reading the output, checking sources, correcting it and manually completing failures. Two employees each spending three minutes on the same record consume six person-minutes, not three. Record model waiting and elapsed turnaround separately. Faster generation does not necessarily shorten an approval queue.

[Microsoft's observability guidance](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-approach-gen-ai) distinguishes task and tool-call evaluation from tracing and production monitoring. That is a useful distinction, not a requirement to use Azure. A single acceptance run does not replace monitoring the working system later.

## A teaching calculation: cheaper does not mean accepted

**Every figure below is synthetic.** These are not measurements of GolemWorkers, a customer, a model or Kazakh-language quality. We created a ledger to inspect the arithmetic and decision. It contains 40 matched tasks: 20 RU and 20 KK. The baseline process accepts all 40 and consumes 400 person-minutes.

The assisted process accepts 36 results after the agreed review: 19 of 20 RU and 17 of 20 KK. Four results are not accepted as agent work and are handled manually. One contains a critical error: the draft names the wrong beneficiary, and the employee blocks sending. Total human effort across all 40 attempts, including manual fallback, is 220 minutes.

| Measure | Baseline | Agent-assisted | Decision implication |
| --- | --- | --- | --- |
| Accepted results | 40/40 | 36/40, or 90% | Keep the four failures in the ledger |
| RU / KK | 20/20 and 20/20 | 19/20 and 17/20 | Do not replace 95% and 85% with an average |
| Human effort | 400 minutes | 220 minutes | Includes review, correction and fallback |
| Services for all attempts | 0 KZT in this model | 2,400 KZT | Assumed expense, not a service price |
| Critical errors | 0 | 1 | Stop regardless of speed or price |

Assume labor costs 3,000 KZT per hour, or 50 KZT per minute. This is a calculation input, not a market salary estimate:

- Baseline: 400 × 50 / 40 = **500 KZT per accepted task**.
- Assisted: (220 × 50 + 2,400) / 36 = **372.22 KZT per accepted agent result**.
- Dividing the same 13,400 KZT by 40 gives **335 KZT per attempt**. It is not the cost of a successful task.

The denominators intentionally differ. The baseline completes 40 tasks; the agent supplies only 36 accepted results. Manual completion of the other four remains in the cost numerator but does not increase agent success. Therefore 372.22 KZT does not establish that the whole service is equivalent and cheaper.

The example releases 180 minutes, or 45% of baseline human effort. That is team capacity, not demonstrated cash savings: fixed salaries have not automatically fallen. Development, training, maintenance, downtime and damage are excluded. Without separate lines for them, this is neither full total cost of ownership nor ROI.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/bac8a7c446c46cd455e2521b307d8a11bb3d9c05/articles/kz-b2b-pilot-acceptance/cost.webp" alt="A reviewer connects effort and expense to genuinely accepted results" width="960" height="540" loading="lazy"><figcaption>Count all attempts in costs and only accepted results in the denominator. Conceptual illustration.</figcaption></figure>

## Error cost is more than correction time

For a critical case, record what was wrong, who intercepted it and where, whether an external action occurred, the confirmed damage and the exposure that remains. In our example no payment was executed, and monetary damage was not modeled. That does not imply zero risk.

Assess potential loss, probability, investigation, recovery and downtime separately. Write “not assessed” when evidence is missing, rather than zero. Correction effort is already included in the 220 minutes; do not add it again as new labor. Potential loss and expense actually incurred also belong on different lines.

Finding no critical errors in a small set would not prove their absence in production. Forty tasks is the size of our teaching file, not a justified sample size for every risk. The [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) is not a universal checklist. Citing it does not establish certification or compliance with Kazakhstan law.

## Record stop, retest or bounded expansion

[Download the English acceptance record](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/bac8a7c446c46cd455e2521b307d8a11bb3d9c05/articles/kz-b2b-pilot-acceptance/artifact/acceptance-record.en.md). The adjacent CSV contains 40 synthetic rows, and `python3 acceptance_fixture.py` reproduces the arithmetic and 17 local checks. It does not run a model, CRM, integration, language evaluation or security audit, and cannot authenticate the evidence entered into the record.

The teaching record sets its conditions before calculation: at least 95% accepted tasks **in each language stratum**, zero critical errors and no more than 450 KZT per accepted result. These are illustrative conditions, not industry standards or supplier commitments.

The unit cost passes its illustrative threshold. But the critical error requires **STOP_CRITICAL**, while KK at 85% fails the quality threshold. Even removing the critical flag leaves **RETEST_QUALITY**. The current version has not earned expanded authority.

Preserve the original run, rejection reason and owner of the fix. After changing instructions or a component, use a new held-out set and check that other cases have not regressed. Train employees to recognize a refusal and return to the manual process. If the evaluation passes, separately agree the next boundary, access, owner and stop conditions. Acceptance of a bounded scenario does not automatically authorize payments, bulk sending or production rollout. Ongoing support is a separate agreement.

### Discuss a pilot that can be evaluated

The [GolemWorkers offer](https://golemworkers.com/?lang=en) includes reviewing working examples, recording time and errors, testing with the team, training and expanding based on results. Component reuse can reduce repeated work, but cannot replace evaluation of your process. Interface readiness, scope, price and model subscriptions must be agreed separately. This article promises neither a ready-made integration nor an SLA.

[Describe your process and acceptance conditions for a pilot discussion](https://golemworkers.com/application/?lang=en). Bring an anonymized example, current effort and an error that must not happen. The English form was opened and checked without submitting a lead. Shared cookie notices and the root page's technical language are English. Do not submit secrets or customer documents without permission.
