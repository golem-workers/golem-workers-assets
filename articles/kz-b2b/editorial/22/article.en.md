# An ERP go-live checklist that starts with one missing receipt

The IT lead can sign in to the server. A delivery note made it into the test company. Both are useful milestones. Neither tells a warehouse supervisor what to do when the ERP posts an issue of 12 cartons and the operator never gets a receipt. Will pressing Retry send another 12 cartons out of stock?

For a distributor in Almaty, an ERP go-live checklist can start with one training note in two versions and a clerk who can look up a posting without asking the assistant. The evidence that matters is on the receiving side, in the stock register. The example below is fictional, not a claim about a customer or a connector.

## Five decisions, not five ways of saying “ready”

**Access:** an administrator can log in to Windows. Record the environment, account owner and expiry. This authorizes an inspection of the test environment. It does not show that the integration can even read the intended legal entity in the ERP.

**Sandbox:** the administrator identifies the training company and a clerk finds the starting stock balance in sanitized data. Stop here if the test company still sends real warehouse notifications or staff cannot tell it apart from production.

**Integration:** IT submits a note and reconciles the receiving record. **User acceptance:** the warehouse clerk handles a missing receipt using the shift instructions, without coaching from the developer. **First live posting:** a named operations owner authorizes a limited run, assigns an observer and gives someone the authority to stop further submissions. Access to an old AX system on a Windows server is not evidence that a connector works there, let alone that it has gone live.

## AL-41: one note, three attempts, one stock issue

Assume a single training company and warehouse. AL-41 identifies one dispatch. A delivery-note number alone may not be unique across legal entities or calendar years. Agree the fields that identify an operation and how long the receiver recognizes a retry before running the exercise. The quantity is part of the content, not a reason to mint a new dispatch identity.

![Two copies of the same delivery note arrive in separate trays; only one belongs in the register.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/519891daec0af9939bc97001d427d53e542025b7/articles/kz-erp-retry/replay.webp)

|Attempt|Key|Cartons|Event|Total postings|Decision|
|---|---|---|---|---|---|
|1|AL-41|12|Receipt lost|1|Check the register|
|2|AL-41|12|Unchanged retry|1|Return original reference|
|3|AL-41|14|Changed quantity|1|Stop for review|

On the first attempt the clerk sees a timeout. The person running the exercise can find the 12-carton issue in the register and note its document reference. The second attempt should return that original reference. Check **both the posting count and the posted quantity**: a single record silently updated to 24 cartons fails just as surely as two records. On the third attempt, 14 cartons is a disagreement, not permission to amend the first posting. Leave the 12-carton issue intact for a person to reconcile.

Download the [shift acceptance sheet](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/519891daec0af9939bc97001d427d53e542025b7/articles/kz-b2b/editorial/22/control.en.csv). Use its blank row for a local case; add the actual ERP reference, timestamp and observer to the internal copy. The worksheet and its short reference program exercise the expected decisions only. They do not test concurrency, long outages or an actual connector. If the receiver cannot identify retries reliably, let the assistant prepare a draft. Leave posting to the clerk after reconciliation.

## Who can stop the first shift?

![The shift lead pauses the import until the disputed note can be reconciled.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/519891daec0af9939bc97001d427d53e542025b7/articles/kz-erp-retry/stop.webp)

Before the first live note, the shift supervisor names an observer and agrees with IT how to pause **new submissions**. Give the clerk a precise instruction: if the result is unknown, look up the original transaction instead of sending the next note. Two stock issues, or no way to tell whether the first one exists, are reasons to stop automatic posting. The process owner reconciles the register before clearing the queue to resume. Pausing an import will not undo a stock movement; a person with accounting authority must correct it under the company's own procedure.

A second warehouse can reuse the exercise and the operator card. It cannot inherit the first warehouse's sign-off: numbering, permissions and correction procedures can differ. A practical end to training is a new clerk finding the original issue unaided and explaining why the 14-carton note was held.

The [AWS Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains why a caller-supplied request identifier matters when a response goes missing. Microsoft distinguishes [testing strategy](https://learn.microsoft.com/en-us/dynamics365/guidance/implementation-guide/testing-strategy) from [go-live readiness](https://learn.microsoft.com/en-us/dynamics365/guidance/implementation-guide/prepare-go-live-checklist). These are design references, not promises about an AX installation. To [discuss a pilot](https://golemworkers.com/application/?lang=en), describe one document type, who posts it and how your shift finds the result after a connection drops. You do not need to send live delivery notes or server credentials.

If the assistant only reads stock, use the [separate inventory reconciliation exercise](https://golemworkers.com/articles/erp-stock-reconciliation-warehouse-export).
