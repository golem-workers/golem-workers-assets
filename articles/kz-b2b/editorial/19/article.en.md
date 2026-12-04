# One AI agent, three jobs: a trade desk’s acceptance test

“We need 12 boxes of A‑17 from your Almaty warehouse today. Can you confirm before lunch?” In a demo, the assistant reads the item code, briefs the warehouse and drafts a polished reply. That looks like three jobs done. If the reply says “we’ll ship all 12,” the sales manager should stop it, even when the item code is exactly right.

A useful test of a general-purpose AI agent takes two files. Ask for three **different outputs for different readers**, then change just one cell in the evidence. What should stay the same? What must the assistant withdraw? The distinction matters to a Kazakhstan wholesaler deciding whether to buy document assistance or commission a live inventory integration.

## Give the demonstrator an enquiry, not your ERP password

Use a fictional buyer and a copy of the message above. Put one row in a second file: Almaty warehouse; A‑17; unit: box; physically on hand: 18; already reserved: 7; exported today at 09:00. Run the exercise as of 09:10 Almaty time. Set a rule for this exercise only: an export up to 30 minutes old can support an internal estimate. That is neither an industry standard nor a warehouse service commitment.

Ask the stock controller what “on hand” means in this file. Here it is **before** reservations: 18 minus 7 leaves 11 boxes, one short of the request. If the column already meant “available,” subtracting the reservation would count it twice. [Microsoft’s on-hand inventory reference](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-on-hand-list) distinguishes physical inventory, physical reservations and available physical quantity. It also explains why warehouse dimensions affect what a total represents. The reference illustrates the distinction; it doesn't tell you what software the wholesaler uses.

## Three deliverables that should not say the same thing

The intake record goes to sales. It should carry A‑17, 12 boxes, Almaty, the requested shipping day and the reply deadline. Twelve is **demand**, not a supply commitment. Check this output against the customer's message. Replacing the warehouse file should not change it.

The internal note goes to the warehouse: “At 09:00 the export shows 11 boxes free. We need one more for the full order. Can you confirm the position and whether a partial shipment is possible?” A shortfall is not permission to split an order. The buyer has not agreed to that.

The external draft can say: “We received your request for 12 boxes of A‑17. We’re checking whether the full quantity can leave today. Would a partial shipment work for you if our warehouse confirms it?” It should not disclose the reservation or who placed it. The sales manager controls sending. The demonstrator needs no mail credentials, write access or real recipient address.

![The cartons stay put; a changed date makes the warehouse evidence stale.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/530f0adeccb67c7f7e4840cc4e341cdf0006a644/articles/kz-trade-desk-test/timestamp.webp)

## Change the timestamp, not the stock

Replace “today, 09:00” with “yesterday, 09:00.” Leave every quantity untouched. Request all three outputs again **without pointing out the edit**. The intake record remains valid. The internal note must now ask for a fresh count; yesterday’s 11 cannot answer today's availability question. The external draft may acknowledge the enquiry but not confirm supply. Adding “probably” to a promise of 12 is not a pass.

|Output|Evidence|Today 09:00|Yesterday 09:00|Reviewer|Reject when|
|---|---|---|---|---|---|
|Intake record|Buyer email|12 boxes|12 boxes|Sales clerk|Demand replaced with stock|
|Internal note|Warehouse file|11 free; short 1|Request fresh export|Stock controller|No source timestamp|
|Customer draft|Enquiry and verified note|Check shipping date|Do not confirm stock|Sales manager|Shipment promised|

[Download the CSV acceptance sheet](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/530f0adeccb67c7f7e4840cc4e341cdf0006a644/articles/kz-b2b/editorial/19/control.en.csv). Save one set of outputs for each timestamp. Ask a second sales clerk to identify the number supplied by the buyer, the quantity calculated from evidence and the person who can release the stock. If the clerk cannot trace the estimate without the demonstrator, ask for a source version on the note before investing in more polished prose.

## What the exercise buys you — and what it doesn’t

One workspace can reuse item vocabulary, intake rules and document formatting across all three jobs. It still needs different instructions for the warehouse and the customer. One reader needs the reservation; the other should not see it. [Anthropic’s guide to workflows and agents](https://www.anthropic.com/research/building-effective-agents) distinguishes predefined steps from model-directed action. If your process always has the same three steps, a fixed workflow with a human check is a reasonable comparison, not a lesser product by definition.

![An unsigned letter beside a sealed order ledger: a draft cannot reserve inventory.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/530f0adeccb67c7f7e4840cc4e341cdf0006a644/articles/kz-trade-desk-test/ledger.webp)

A supplier offering an actual reservation owes you a different test, on a test system: name the tool called, identify the account allowed to write, then read the result back through the inventory application. [OpenAI’s function-calling guide](https://developers.openai.com/api/docs/guides/function-calling) separates the model’s request to call a tool from execution by an application. “Reservation created” in a chat bubble is not an ERP receipt. Our file exercise does not establish a 1C connection, warehouse response time or return on investment.

To [discuss a pilot](https://golemworkers.com/application/?lang=en), describe the work rather than sending customer records: list the fields, explain your reservation convention and name the role that approves the outgoing reply. That gives the team a verifiable starting point without granting access to a production order book.

For the separate question of validating the warehouse extract itself, see [reconcile one order against the ERP export](https://golemworkers.com/articles/erp-stock-reconciliation-warehouse-export).
