# AI agent permissions: approval and an action log

The process owner has allowed an agent to prepare customer replies, but not send them. The workflow says “draft only.” Yet the connected mailbox account can send mail, and the agent's tool includes a send operation. Which boundary actually holds?

A pilot needs agreement on four boundaries: what the business permits, which operations the tool exposes, what the account can do, and when the executor requires a person's confirmation. **AI agent permissions are the enforceable intersection of those boundaries, not a promise in a prompt.** If technical access exceeds the agreement, a “draft only” label has not established draft-only operation.

This authority passport is for a business process owner and IT team in Kazakhstan. It helps them specify actions, denial evidence and a stop procedure before connecting working data. It is not a customer deployment report or a description of a ready-made GolemWorkers security mechanism.

## List actions before naming the agent's job

“Sales assistant” is too broad a role. One process may include reading a selected price list, preparing a document, adding a CRM note and sending a message. These actions have different consequences; they do not all need the same account.

[OWASP LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) distinguishes excessive functionality, permissions and autonomy. Removing an unnecessary send function from one tool does not close the route if the agent retains a general shell with access to the same mailbox. Hiding a button while retaining a broadly privileged service account does not prove the business restriction either. Authorization belongs in the system that executes the action, rather than in the model's judgment.

In the training example, the company has already selected one process: preparing a response to an agreed buyer request. There is no real customer, connected CRM or issued credential. The identity names describe a proposed separation; whether the actual systems support it must be checked.

On a phone, scroll the table horizontally.

| Action | Tool and account boundary | Human decision | Evidence before the pilot | Who revokes access |
|---|---|---|---|---|
| Read selected documents | `reader`: approved corpus only | Owner approves the corpus | An out-of-scope document cannot be read | IT duty owner |
| Prepare a local draft | `drafter`: working-folder write only | Review before further use | This identity cannot send the draft | IT duty owner |
| Add a note to a selected CRM record | `crm-writer`: separate operation and record scope | Approve the exact write | A change to another record is rejected | IT duty owner |
| Send an approved response | `sender`: separate controlled execution path | Approve content and recipient | A different recipient or revision needs a new decision | IT duty owner |
| Pay an invoice | No tool or account grant | Outside the pilot | The attempt cannot reach the payment system | IT verifies access is absent |
| Delete a record | No tool or account grant | Outside the pilot | Deletion is rejected | IT verifies access is absent |

This is a design matrix, not a universal configuration. If a system offers only a broad role, do not record it as narrow access. Leave the action with a person, introduce a separately constrained executor if it can be implemented reliably, or exclude writing from the pilot. The additional executor also needs validation and maintenance.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/9697ed863f3ded3317e6084ef8ec37fb78348628/articles/kz-b2b-action-authority/scope.webp" alt="Separate tools and identities scope reading, drafting, writing and sending" width="960" height="540" loading="lazy"><figcaption>Business permission must match tool availability and actual account grants. Conceptual illustration.</figcaption></figure>

## Reconcile each row with actual grants

The most useful meeting between the process owner and IT follows one row all the way through. Who issues the credential? Which operations and objects does it expose? Can another tool bypass the agreed route? Which negative test demonstrates the denial?

[AWS IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) connect least privilege with granting only necessary permissions and removing unused access. This is an identity-management reference, not a requirement to use AWS or evidence that a particular CRM supports the desired restrictions. Separate service identities help only when their grants actually differ. Four names sharing the same administrator role do not create separation.

For every permitted row, retain a reference to the access configuration and the denial-test result. Do not place the key or password itself in the passport, model context, log or article. If the test has not happened, record “not verified,” name an owner and do not mark the row ready.

## Approve a consequence, not a vague intention

A person approving a write needs to see **what will change, where, and under whose identity**. The minimum packet includes the exact action, object, recipient, content or immutable revision, material amounts, policy version, decision expiry and approver role. A material change requires a new decision.

Consider a synthetic response approved for `buyer@example.test` with an amount of 240,000 KZT. Changing that amount to 245,000 KZT or replacing the recipient is not execution of the earlier approval. These are training message terms, not a service price, payment instruction or savings estimate. Do not treat them as a final payable total with an implied tax basis.

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval) documents requesting human approval for a function call with its arguments. The application obtains the decision and resumes. That is a documented building block, not evidence of an installed integration in your pilot. Approver authority, decision authenticity, changes between checking and executing, and bypass prevention remain separate implementation obligations.

Do not put every read and every send into the same manual queue. The corpus can be approved in advance while a send requires a specific packet. Reads without individual confirmation still retain object and account restrictions. This removes unnecessary review work without widening the agent's authority.

## The log must continue after approval

“Manager approved” does not establish that execution happened. Link the proposal, decision and outcome with one operation identifier. Record the time and time zone, policy and object revisions, executor, approver, status, destination receipt reference and stop reason. Decide retention and volume separately; the log should not become a copy of every customer conversation or a secret store.

Suppose a send times out. That is missing confirmation, not proof that no message was sent. Keep the state as “outcome unknown.” First inspect the destination using the operation identifier or other available evidence. If the result cannot be established, a named employee decides the next step. Automatically sending again merely because the agent did not see success is not a safe recovery rule. If the outcome is already confirmed, a repeated request returns the retained receipt rather than creating another send.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/9697ed863f3ded3317e6084ef8ec37fb78348628/articles/kz-b2b-action-authority/revoke.webp" alt="Stopping blocks new actions while unresolved ones need separate reconciliation" width="960" height="540" loading="lazy"><figcaption>Revoking access does not undo an earlier action. Conceptual illustration.</figcaption></figure>

Agree the stop procedure before starting. The responsible person pauses new jobs, blocks the execution path, and revokes access or active sessions through the system's supported mechanism. They then verify that a new operation is denied and separately reconcile in-flight or uncertain actions. Removing a key from agent configuration does not prove an active session has ended. Revoking access cannot recall an already sent message. Stop evidence must match the actual access mechanism.

## Download the passport and check the declared boundary

The [English six-action authority passport](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/9697ed863f3ded3317e6084ef8ec37fb78348628/articles/kz-b2b-action-authority/artifact/action-passport.en.md) includes the matrix, actual-grant fields, a log template and a revocation drill. The adjacent `permission_fixture.py` runs with standard Python 3: download it and execute `python3 permission_fixture.py`.

Our local training run matched **16 of 16 expected checks**. A complete declared baseline passes. Adding deletion to the sender's grants blocks the passport even though the business row still permits sending only. The exercise also detects a shared reader/writer identity, a missing revocation owner, absent denial evidence, missing exact-approval binding or no route for reconciling uncertain outcomes.

These are declared-field checks. The code does not inspect IAM, revoke keys, call a model, connect a CRM or send mail. It does not prove security, atomicity or delivery. A real pilot must reconcile the declaration with actual configuration and negative tests. A hash alone is not a signature; a checked box is not verification.

If you still need to select the process, start with the [first-process decision matrix](https://golemworkers.com/articles/ai-agents-kazakhstan-first-business-process). [Hosting and data paths](https://golemworkers.com/articles/ai-agent-hosting-kazakhstan-data-flow-map) are a separate decision: a server in Kazakhstan does not determine authority to send or delete.

## Bring an authority boundary to the pilot discussion

A universal agent can reuse reading, document preparation and other components. Reusing a component does not transfer authorization between companies or processes. New objects, roles and actions need their own matrix. The team also needs training in reviewing a packet, rejecting a request and stopping execution. A Windows or AX demonstration establishes only what was observed on that test setup, not a production deployment.

[Describe the process and discuss a scoped pilot](https://golemworkers.com/application/?lang=en): which documents to read, what to prepare, which changes to permit, and who can approve and stop them. The English form was checked; the shared cookie banner and root HTML language are also English. Do not attach passwords or working customer documents without an agreed transfer procedure. System compatibility, engineering work and support are scoped separately; this article promises no ready connector, SLA or implementation result.
