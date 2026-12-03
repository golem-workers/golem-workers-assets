# Your server, their AI subscription: a handover test

The server invoice was paid on Friday. On Monday the agent still drafts email, and the supplier is about to leave. Is that enough to sign for the service? A working draft tells you the *old* access still works. If the supplier owns the model project, the next failed-payment notice may go to them rather than to your IT lead.

Consider a fictional trading LLP in Almaty. Sales uses an agent to draft replies about delivery dates; a manager reads each draft before sending it. The LLP pays for the server, calls to the model run through the supplier’s project, and the company keeps a copy of the instructions. The buyer wants to take over this process. No customer correspondence, confidential rate card or production shutdown is needed to rehearse it.

## Put three names next to the invoice

Finance can prove it paid without being able to appoint an administrator. The person who can restart a server may not be able to stop model charges. Sales can recognise a good draft without knowing which copy of the instructions produced it. Use the [handover sheet](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/d19977c6a068c4d36dc074e8286af82ca715562f/articles/kz-b2b/editorial/18/control.en.csv) to name the payer, the person who grants access and a deputy who must perform the test. Record evidence as an internal ticket or dated reference, never a password.

|Resource|Payer|Access owner|Tester|Evidence|Result|
|---|---|---|---|---|---|
|Server console|LLP|Company administrator|Duty IT operator|Independent sign-in with own identity|Pass|
|Instruction archive|LLP|Process owner|Sales deputy|Restored instruction; no date promised|Pass|
|Model project|Supplier|Supplier administrator|Company finance lead|Charge on supplier project, not company project|Fail|

![Access to the server does not establish control over the bill.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/d19977c6a068c4d36dc074e8286af82ca715562f/articles/kz-agent-handover/billing.webp)

The role names in the sheet describe jobs, not universal cloud permissions. For example, [Google Cloud distinguishes billing account roles](https://docs.cloud.google.com/billing/docs/how-to/billing-access); being allowed to view costs does not by itself establish the authority to relink a project. Its [billing change guide](https://docs.cloud.google.com/billing/docs/how-to/modify-project) lists permissions on the project and the billing accounts. For your own provider ask “Who on our staff can make this specific change under their own identity?” rather than “Who is an admin?”

## Rehearse one order without disconnecting the live service

Agree a test window and a spending ceiling with the supplier. Do not disable the working key to make the experiment convincing. Use a separate environment with no customers, no outbound email delivery and no ERP write permission. Retrieve one approved instruction from the company archive: “If the delivery date is missing, ask for it; do not promise a date.” Give the agent a fictional enquiry with an empty date field. Record the instruction version and expected behaviour before the test.

Have the deputy, not the integration engineer, restore the instruction. Connect the model using access and a payment arrangement the company has approved. For API use that might mean a separate company project with narrowly scoped access. [OpenAI’s project documentation](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform) describes project members, service accounts and usage tracking. Do not ask for someone's personal API key or assume a personal subscription is transferable. Confirm the arrangement with the provider before agreeing to take it over.

Run **one** test request. Record Almaty time, a request identifier if available, and whether the reply asked for a date and remained a draft. A correct question proves the instruction worked. It does not identify the payer. A second person should locate the call in the agreed project's usage records. If accounting data arrives late or only in aggregate, isolate the test in its own project or a window with no other traffic. Mark the row pending until the evidence is sufficient.

![A deputy restores the operating instructions from a checked copy.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/d19977c6a068c4d36dc074e8286af82ca715562f/articles/kz-agent-handover/restore.webp)

## When two green rows still mean “not accepted”

In the example, the deputy signs into the server console and restores the approved instructions. Sales gets the right draft. The charge, however, appears under the supplier's project. Two of three checks pass. An offer to invoice the LLP in tenge does not give the LLP independent control. After moving the model connection to the agreed account, repeat the billing check; do not move a working server merely to clear the failed row.

Buying a managed service is also a valid decision. If the supplier will continue to pay for model use, document who renews access, who gets alerts, how the buyer obtains its instructions and what happens at termination. Sign for *that service*, not for an independent operation the buyer cannot run. Technical evidence is not a licence: have the contract owner resolve any question about exporting instructions or reusing components.

Only after the rehearsal passes should the parties schedule the cutover, withdrawal of old access and a confirmation request. Agree who can restore the old route if the switch fails. The transferable part is not just the archive: a second employee can now use the same test for another workflow. To [discuss a pilot](https://golemworkers.com/application/?lang=en), describe one draft, the person who reviews it and who holds the three responsibilities in the table. Leave out passwords, contracts and customer data.

For the separate question of where data travels, see the [Kazakhstan agent hosting guide](https://golemworkers.com/articles/ai-agent-hosting-kazakhstan-data-flow-map).
