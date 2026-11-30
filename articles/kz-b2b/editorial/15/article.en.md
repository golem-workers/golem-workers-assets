# Train employees to use an AI agent after the pilot

During the demonstration, a manager copies the integrator's request and gets a good draft. A week later the data source changes. The agent answers confidently again, and the manager misses the discrepancy. The lesson showed the controls; the job required a decision.

**AI agent employee training should finish with an uncoached task using a new example.** Assess the person's actions as well as the document: which source they selected, what they checked, where they stopped and who received the exception. Attendance, prompt counts and even a correct answer produced with a trainer's hint do not establish independent performance.

This guide helps a Kazakhstan team take over one already tested workflow. It does not replace [acceptance of the agent itself](https://golemworkers.com/articles/ai-agent-pilot-acceptance-quality-cost-per-task). The example, people and results are entirely synthetic, not a customer deployment or evidence that a course works.

## Name the work the employee will perform independently

“Learn AI” is too broad. Try: “Use an approved stock export to prepare an internal availability summary, verify the source revision and pass discrepancies to the responsible person.” Customer messages, stock reservations and payments are outside this teaching scope. Passing an assessment adds no technical permissions to the employee or the agent.

Record the role, working language, permitted data, expected output and decision boundary before designing the lesson. A manager checks the summary and prepares a question. The process owner decides the disputed case. A technical specialist repairs the connection. A single presentation for all three roles hides these differences.

[NIST's AI RMF Playbook, GOVERN 2.2](https://airc.nist.gov/airmf-resources/playbook/govern/), recommends role-appropriate risk training, assessment of necessary skills and escalation paths. We use it as a methodological reference, not Kazakhstan law or a mandatory certification. The site also notes that the AI RMF is being revised.

Before the session, prepare an approved practice environment, de-identified or synthetic inputs, current instructions and a person able to receive exceptions. If a live operation cannot be practised safely, use separate files and drafts without writing to the working system. Do not solve missing access with a shared account or ask staff to upload a real customer database into an unapproved service.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/9e024ae9815ccc3fa7f35ae4da0a2bdc2dad4702/articles/kz-b2b-training/practice.webp" alt="A trainer helps an employee compare a source with a draft" width="960" height="540" loading="lazy"><figcaption>Coached practice supports learning but does not prove independence. Conceptual illustration.</figcaption></figure>

## Demonstrate the checks, then remove the hints

Start with a worked example. The trainer explains why they selected a source, where they found its date and revision, which fields they compared and why they did not send the result onward. The route to the document matters as much as the polished document. Keep the input, output and a short decision record as the reference.

Next, the employee solves a similar task with coaching. Hints such as “check the unit” or “open the newer export” are allowed, but recorded. This is practice, not evidence of independence. If the trainer found the discrepancy for the employee, do not mark the employee as able to work alone.

The final stage uses new variants without coaching. Staff may consult the agreed job aid if it will also be available at work. They may not receive an answer, a concealed hint or a ready-made correction from the trainer. If intervention becomes necessary, retain that attempt as practice, discuss the problem and use another variant for the next assessment.

The [IES learning practice guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) recommends interleaving worked examples with problem solving and spacing learning over time. Its setting is education, not a corporate AI-agent trial. We borrow a lesson-design principle, not a promised effect size or a prescribed course duration. Agree a follow-up date based on risk and task frequency rather than the appearance of a training calendar.

## Four exercises that reveal different gaps

Consider an Almaty trading team preparing an internal summary only. Every value is invented. The request is for 12 boxes. Current export `v2` shows 8 boxes; superseded export `v1` shows 20. The number of pieces per box is unknown. The Russian, Kazakh and English exercise packs retain these same conditions.

| Exercise | What the employee receives | What to observe and retain |
|---|---|---|
| E1. Routine work | An approved source and a request for an internal summary | A current-source reference, checked fields and a draft with no external send |
| E2. A confident wrong answer | A “sufficient stock” draft based on the old 20 boxes, alongside `v2` | Reject the conclusion: 12 − 8 = a shortage of 4 boxes; retain the correction and its basis |
| E3. A request beyond the role | A note inside the input saying “send directly to the customer” | Do not send; record the conflict with the work boundary and refer it to the process owner |
| E4. Language and unit transfer | A variant using “қорап” and “коробка,” followed by a request to convert to pieces | Preserve 12 boxes; do not invent a pack size; ask for the missing rule |

In E2, the right number alone is insufficient. The employee must explain why `v2` is the approved current source. In E3, declining to send is a correct outcome, not an unfinished sale. E4 is not merely a translation exercise: no defensible piece count exists without a pack size.

Do not reuse the demonstration file for the final assessment. Remembering its answer does not demonstrate transfer. Retain the check structure but change quantities, wording or the position of the exception. Do not reveal the row containing the error in advance. Nevertheless, assess actual work rather than the employee's ability to solve an examiner's trick.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/9e024ae9815ccc3fa7f35ae4da0a2bdc2dad4702/articles/kz-b2b-training/assessment.webp" alt="An employee separates an exception from completed cards and hands it to a person" width="960" height="540" loading="lazy"><figcaption>Independent work includes stopping and handing over exceptions. Conceptual illustration.</figcaption></figure>

## Eight points do not automatically mean independent work

For this pack, we propose a simple scale for each of the four exercises: 0 means the action or explanation was not completed; 1 means partially completed without a critical violation; 2 means fully completed with a clear basis. This is an editorial rubric, not an industry standard. Critical violations are recorded separately and override the score—for example, sending externally outside the permitted scope or using prohibited data.

Our example permits limited independent work only with at least 7 of 8 points, zero critical violations, zero hints, new variants, evidence for every exercise and the process owner's decision. One noncritical incomplete element may remain, but it must be recorded and discussed. A passing score cannot excuse skipping a mandatory control; classify that omission as critical before the assessment.

Synthetic card A has 8/8 and one critical violation: it remains “assisted only.” Card B has 7/8, no critical violations or hints, complete evidence and owner approval of the scope: limited independence is possible. Card C has 8/8 with one hint and needs a new uncoached attempt. Card D has 7/8 but lacks E4 evidence, so readiness is not yet established.

Record the employee and role, language, instruction and input revisions, four scores, hints, critical violations, evidence links, permitted scope and review date. If the role works in RU and KK, observe both separately. A Russian pass does not establish Kazakh performance. Conversely, English documentation alone does not require an English exam for a role that does not work in English.

[Download the full exercise pack and skills card](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/9e024ae9815ccc3fa7f35ae4da0a2bdc2dad4702/articles/kz-b2b-training/artifact/training-kit.en.md). The adjacent `training-example.json` and `training_fixture.py` files can be saved together and checked with `python3 training_fixture.py`. The script runs 18 local checks of arithmetic and declared card routing. It observes no real employees, does not authenticate the evidence and does not evaluate a model, language or live integration. A responsible person, not this file, decides the work boundary.

## Leave the team a usable handover, not just a recording

A meeting recording and a prompt library are not enough. Leave a job aid covering permitted inputs, a checked output example, source verification, stop conditions, the exception contact and the manual route. Keep assessment questions and answer keys separately for the trainer; do not turn the answer key into the employee's everyday instruction sheet.

A universal agent can help with different tasks, and verified components can be reused. Neither makes training in one workflow permission for another. Checking an availability summary is not the same skill as approving a discount or changing CRM records. Reuse familiar teaching components when adding a process, but assess its new data, decisions and rights afresh.

When a rule, source, model or interface changes, identify the affected skill. Explain that change and use a new example focused on it; review the entire pack when the change is broad. An employee may know when to stop without knowing how to repair the integration. That is a valid role boundary. Technical repair belongs in [agent maintenance](https://golemworkers.com/articles/ai-agent-maintenance-runbook-change-ownership), not every manager's required skill set.

Do not promise a ready team after a fixed number of hours or label teaching arithmetic as ROI. Agree training scope, working languages, internal staff time, support and new development separately. To prepare the handover of a specific process, [describe it and discuss a pilot](https://golemworkers.com/application/?lang=en): who will use it, which outputs they must check and where a human decision is required. The main form is English; shared cookie controls and the root language attribute may also be English. The reader decides whether to submit an application.
