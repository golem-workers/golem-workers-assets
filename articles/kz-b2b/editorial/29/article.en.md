# The order request timed out. Should dispatch send it again?

At 09:14 a sales manager in Almaty asks an agent to send the warehouse a request for eight bearings. Thirty seconds later the screen says the request timed out. The picker may already have a printed job. Click again and a second shift could start picking the same order. Close the window and the buyer might never get the parts. **Check the receiving system before sending anything else. A missing reply is not evidence that the warehouse rejected the request.**

The company and order are fictional. This exercise is about a shift supervisor making a decision with incomplete evidence, not a claim about a particular CRM integration. An agent knows only what the receiving system returns and what its account is allowed to read.

## Look for the order at the receiving end

Before anyone retries, write down the original intent: request A-17, Almaty warehouse, part B-04, eight units, buyer reference R-41, one person responsible. Record the time and time zone. Keep the first attempt’s technical identifier if available. Do not copy access tokens or the buyer’s correspondence into the handover card.

Open the warehouse intake register, not the manager’s outbox. Check the organization and warehouse before searching by the stable external reference. For a single match, compare the part, quantity and recipient. In our example, warehouse record W-308 carries R-41, part B-04 and eight units. The supervisor links W-308 to A-17 and tells sales: “The warehouse accepted the job. Do not resend.” That is evidence of acceptance, not shipment.

Now give the next shift a dashboard that only shows yesterday’s receipts. A blank search tells them nothing about today's order. If they cannot read the primary register, ask someone at the warehouse to check it and agree when to follow up. Leave the status open rather than marking it “not created.”

## Four entries for the shift card

| Evidence at the warehouse | Decision | Hand over |
|---|---|---|
| One exact match | Link it to the request; do not resend | Receiving record ID |
| No match in a delayed view | Hold the retry; ask the warehouse | Source checked, time and owner |
| Receiver confirms no record exists | Check retry rules and authorize one attempt | Who confirmed absence and on what evidence |
| Two records or a different quantity | Stop processing and refer to the process owner | Both references and discrepancies; no automatic deletion |

Some APIs recognize repeated attempts by an idempotency key. A retry depends on the receiver’s contract: the key must still be valid, the account must match and the parameters must remain unchanged. [Stripe’s documentation](https://docs.stripe.com/api/idempotent_requests) describes its own service, not your CRM. A fresh key for every click does not protect against duplicates. If sales changes eight units to ten, handle it as an amendment, not as the same attempt.

[RFC 9110, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) explains why a client should not automatically retry a non-idempotent request without knowing that it is safe to do so. [AWS’s engineering account](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) distinguishes a retry from two genuinely separate operations that happen to look alike. Matching names and amounts cannot establish intent. Without a verified duplicate-prevention mechanism, assign one person to handle a manual resend after the receiver’s confirmation; do not let an agent retry on a timer.

## Test the handover, not just the button

[Download the shift card](control.en.csv). Give one employee the sales role and another the warehouse register. In round one, hide the reply but leave W-308 in the register. In round two, remove the visible row and disclose that the view is delayed. In round three, add an entry with R-41 but ten units. In the first round the operator must link the records; in the second, name the person who will check; in the third, point out the quantity discrepancy. All three rounds should produce zero new submissions.

The same card can serve another department. What must be checked afresh is the authoritative register, read access and who can stop a resend. Access to a test server is no proof of access in production. Start on a test system without customer data. To [discuss a pilot](https://golemworkers.com/application/?lang=en), describe where the external reference appears and who can stop the next submission. For a related but different test, see [replaying a delivery note in an ERP system](https://golemworkers.com/articles/erp-go-live-checklist-delivery-note-retry).
