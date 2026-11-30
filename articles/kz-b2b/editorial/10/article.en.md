# AI agent hosting in Kazakhstan: map the data path

“We will put the agent on a server in Almaty, so the data will stay here.” That skips the model request. An agent can read a file on your server, send an excerpt to an external model, save the answer locally and later attach the original text to a support ticket. You know the server address. You do not yet know the data path.

**Choose AI agent hosting for a Kazakhstan business by mapping one process, not by checking one machine's country.** Before a pilot, establish where the agent runs, where inference happens, where copies remain and who can access content during support. The example and worksheet below give IT, security and an integrator a concrete deployment decision to review before connecting working documents.

## The runtime is not the model

The agent runtime starts tasks, calls tools and retains some working context. The model processes the request it receives. They can be separate systems in different countries. Knowledge storage, search, document recognition and speech services can introduce further processing destinations.

“Your server or ours?” is therefore an incomplete question. Owning a server does not rule out an external API. Hosting with a contractor does not reveal which model or account the contractor uses. Model subscriptions, rented compute and integration work are separate purchasing and ownership decisions; one hosting line item cannot settle them.

The [current GolemWorkers service description](https://golemworkers.com/?lang=en) separates server placement from model-provider selection and the data being sent. The working environment is general-purpose: after configuring a first process, employees can learn other tasks and reuse components. That does not make the first process's data map an approval for every future task. Adding email or voice requires checking the new paths and training employees on their boundaries.

## One summary, eight content paths

Consider a **synthetic example, not a customer deployment**. A trading company wants an internal summary of fictional training enquiries that contain no identifying personal information. Its agent and memory are in Kazakhstan. Inference uses an external provider; the support diagnostic bundle's destination is unknown. These eight rows model this particular exercise. They are not a universally complete inventory.

| Path | Content sent or retained | Declared location | Evidence needed for the next step |
| --- | --- | --- | --- |
| Intake → agent | Enquiry text and attachment | Internal KZ environment | Named source and minimum required fields |
| Runtime | Temporary file and task context | KZ server | Verified directories and deletion period |
| Agent → model | An enquiry excerpt | External provider | Processing region, account terms and transfer approval |
| Memory and retrieval | Chunks, index, history | Internal KZ environment | Actual stores and embedding service checked |
| Logs | Error, possibly request text | Internal KZ environment | Recorded fields and deletion behavior shown |
| Backup | File and memory snapshot | Internal KZ environment | Copy location and restoration verified |
| Support | Diagnostic bundle or screen | Unknown | Recipient, access location and bundle contents named |
| Result → employee | Draft summary | Internal KZ environment | Named channel with no untracked forwarding |

Six paths are declared internal. The whole design is still not local-only: one path is external and another is unknown. Replacing the external model with a local model leaves the support question unresolved. Prohibiting provider training on requests does not change where those requests are processed.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/df9be44aa439488b129defbeefc8c6d648a0bba4/articles/kz-b2b-hosting-data-flow/boundary.webp" alt="A local server connects to an external model and a separate support path" width="960" height="540" loading="lazy"><figcaption>Agent location does not define every content path. Conceptual illustration.</figcaption></figure>

For a real map, add the exact service and region, data categories, retention period, accountable owner and evidence: a setting, contract term or verification result. “Cloud,” “Europe” and “with us” do not identify a specific recipient. Include OCR, embeddings, web search, messaging and error forwarding if they actually participate in the process.

## Compare three architectures on the same workload

**Runtime and inference inside the agreed environment.** Consider this when content must not be sent to an external model. It requires suitable compute, operations and quality checks on the actual task. Locality does not guarantee accurate Kazakh document interpretation or sufficient speed. Software updates also need a path designed separately from working-data processing.

**Runtime in Kazakhstan, inference outside it.** A hybrid keeps the working environment under your control, but requests and responses cross its boundary. Field minimization helps only after inspecting the actual request. Removing a name does not eliminate identification through free text, a document number or a combination of details. Do not call the remaining packet anonymous without checking it.

**Runtime and inference with agreed providers.** You can allocate operations differently, but still need processing and backup regions, support-access conditions, account terms, export and deletion procedures. Managed hosting is not a promise of a particular SLA, price or legal compliance.

Use the same workload and data requirements for all three options. If a local model fails the quality check, change the task or architecture; do not silently enable an external fallback. Action permissions and human approvals are a separate question. This decision concerns where content is processed and copied, even when every business action is read-only.

## Kazakhstan: storage and transfer are separate questions

The current [Law on Personal Data and their Protection](https://adilet.zan.kz/eng/docs/Z1300000094), checked on 23 November 2026, addresses storage in a database and/or digital storage facility in Kazakhstan in Article 12(2). Article 16 separately governs cross-border transfer. A local database does not by itself establish that sending an excerpt to an external model is permissible. The official site's English text is labelled an unofficial translation; the Russian and Kazakh texts were also checked.

Neither “all external AI is prohibited” nor “consent permits everything” follows from those provisions. Before using working data, the person responsible for personal data and legal counsel should check applicable grounds, purposes, recipient categories, restrictions and contractual terms. Sector-specific requirements need their own review. This article supplies technical facts for that review, not a legal opinion.

Separate provider promises as carefully. [OpenAI's API documentation](https://developers.openai.com/api/docs/guides/your-data) distinguishes training use, abuse-monitoring logs and application state. “Not used for training” does not mean “not retained.” Conditions depend on the feature and account controls. API documentation is not automatically the contract for a consumer ChatGPT subscription.

[Microsoft's documentation](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) also distinguishes prompt processing and stores for stateful features. Check the chosen deployment type rather than a cloud brand. Neither reference proves that your required region is available or that GolemWorkers has a ready-made integration with it.

## A deployment passport you can actually review

[Download the English deployment passport](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/df9be44aa439488b129defbeefc8c6d648a0bba4/articles/kz-b2b-hosting-data-flow/artifact/deployment-passport.en.md). It includes the eight training paths, fields for your own values, three architecture options and a verification sequence. For each path, name the owner, processing and storage location, content, deletion period and approval evidence. An unknown field is an unresolved question, not evidence that no data exists.

The companion local exercise runs with `python3 flow_fixture.py`. It checks 12 synthetic map variations, including an unknown inference region, an external backup, missing support ownership and a missing path. It runs no AI, inspects no network and establishes neither security nor legal compliance. `ready` means only that this exercise's declared fields are complete and approved. `local_only` means that all its content paths are declared KZ.

<figure><img src="https://raw.githubusercontent.com/golem-workers/golem-workers-assets/df9be44aa439488b129defbeefc8c6d648a0bba4/articles/kz-b2b-hosting-data-flow/passport.webp" alt="A deployment passport compares data paths and unresolved destinations" width="960" height="540" loading="lazy"><figcaption>Record the recipient, processing location and owner of each path. Conceptual illustration.</figcaption></figure>

Before a real pilot, demonstrate an actual model request and an error-log sample using synthetic content. Check the backup, perform a trial restore and inspect a support ticket's contents. [Ollama documents a separate control to disable cloud features](https://docs.ollama.com/faq), but a local inference-engine setting does not disable every external tool used by an agent. Configuration inspection and observation of the particular process are still needed.

If any content recipient remains unknown, keep working data out until that path is clarified or removed. If a hybrid is approved, record it as a hybrid; do not rename it “fully local” for a presentation. Separately agree who administers the server, whose model account is used, who pays consumption charges and who deletes copies when the engagement ends.

## Bring one process, not your confidential files

Start with one process, a system sketch without secrets and a completed passport with open questions. If the process is still undecided, use the [first-business-process guide](https://golemworkers.com/articles/ai-agents-kazakhstan-first-business-process). Employee access to source documents is covered separately in the [internal-document AI article](https://golemworkers.com/articles/internal-document-ai-access-citation-test).

[Describe the process and discuss a permissible pilot architecture](https://golemworkers.com/application/?lang=en). The initial enquiry does not need customer personal data, passwords, API keys or internal documents. It needs the task, likely data categories and transfer constraints. The form opens in English; submitting an enquiry does not approve an architecture or start processing working data. Main fields are localized; the shared cookie banner and document language attribute remain English.
