# Can sales trust this ERP stock export? Reconcile one order first

A salesperson in Almaty needs to confirm 12 filters for collection from the local warehouse. The AI assistant reads the stock export: 14 available. The warehouse lead opens the standard ERP report: eight available. Both reports show the same company total. Which number belongs in the customer’s reply?

Neither source gets a casting vote just because it came from the ERP. Sales needs a quantity that can actually be released from a named warehouse at a stated time. IT needs to show that its export measures exactly that. A Windows login proves access to a machine; opening a file proves it is readable. Here is a synthetic acceptance test for the missing step. It describes no customer deployment.

## Two credible reports, one short order

Fictional trading company T1 has two warehouses, ALA and KSK. Take one snapshot at 09:00 Almaty time on 2 December 2026, for item F-17 in pieces. For this test, available means physical stock minus physical reservations. Exclude incoming purchases and assume no transfer between warehouses. Have the inventory owner confirm the equivalent measures before using the test elsewhere.

|Warehouse|Physical pieces|Reserved in report|Free in report|Free in faulty file|
|---|---|---|---|---|
|ALA|30|22|8|14|
|KSK|20|2|18|12|

In the faulty extract, six reserved pieces have moved between warehouse rows. ALA shows 16 reserved instead of 22; KSK shows eight instead of two. Both files add up to 26 available. At ALA the reference calculation is 30 − 22 = 8. The local order is four pieces short. Offering stock from KSK would require a transfer decision, a delivery date and the buyer’s agreement. It is not the same promise.

![The banded cases are reserved. Physical stock includes pieces that sales cannot offer.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/f29f66f0172643770b05d3eb79f03f5b00cf0274/articles/kz-erp-stock-control/reserved.webp)

The banded cases are reserved. Physical stock includes pieces that sales cannot offer.

## Ask for two files before asking for access

Request the standard report with its parameters and a trial export taken from the **same snapshot**. Record the ERP build, legal entity, report name, warehouse filters, unit, as-of time with offset and the fields used for availability. An unlabelled screenshot makes a useful conversation starter, not a reference. If someone reserves stock while IT is preparing the second file, the reports no longer describe the same moment. Reordering spreadsheet columns will not fix that difference.

Define one comparable row. Here its key is entity, warehouse, item, unit and snapshot time. If the real report distinguishes batches, bins or quality status, ask the warehouse lead which dimensions must remain visible. A duplicate key may mean a dimension was dropped: do not take the first match. A missing row is not a zero balance either. An access restriction or filter can hide stock without changing the quantity held.

## A Windows login is not an ERP acceptance test

On a legacy Dynamics AX installation, separate three observations. A login shows that the machine is reachable. Running the report with a test role establishes that this role can read the specified data. Only row-level reconciliation shows that an approved extraction route reproduces the report. Record the role, the test database and the route used for each file. If IT approved only an export, stop at the file boundary; do not broaden production permissions to make a demonstration work.

[Microsoft’s on-hand guide](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/inventory-on-hand-list) explains physical reservations and the effect of displayed dimensions in Dynamics 365 Supply Chain Management. Use it to frame questions, not as the specification for an older AX installation. Microsoft’s [integration overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/integration-overview) covers current finance and operations apps. It does not establish that the same interface exists in a particular AX build. A working test environment is not evidence of a production connector.

![Both sets of trays hold the same total; their warehouse balances differ.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/f29f66f0172643770b05d3eb79f03f5b00cf0274/articles/kz-erp-stock-control/balance.webp)

Both sets of trays hold the same total; their warehouse balances differ.

## Give the warehouse a control it can rerun

[Download the sign-off sheet](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/688f5acfd463fa9bb0733747ae81add688d6ce86/articles/kz-b2b/editorial/17/control.en.csv). The example column provides a reference; the blank column is for your own result. Keep two warehouses, a nonzero reservation and an order between the two competing quantities. Export both sides with identical parameters. Compare the sets of row keys, then physical and reserved quantities per row, then the total. Attach the discrepant pair, name the person who will resolve it and specify a retest. If someone fixed the CSV by hand, generate a fresh export and rerun the comparison without the edit.

The [reproducible fixture](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/688f5acfd463fa9bb0733747ae81add688d6ce86/articles/kz-b2b/editorial/17/fixture.py) moves part of a reservation. The total check passes; the warehouse check fails. Switching pieces to boxes or changing the snapshot time also prevents a valid match. This tests the arithmetic and the key, not anyone’s network, access rights or live stock.

## What exactly can the owner sign off?

If all controls match, the inventory lead and IT can approve **reading this report within the tested scope** to draft a response. On a mismatch, the assistant should identify the item, warehouse, time and unresolved figure. Sales asks the report owner instead of promising shipment. Even the correct eight pieces are not a future reservation. The warehouse sets the recheck time; posting an order requires separate authority.

Use ordinary code for the comparison. A general-purpose agent earns its place by interpreting the salesperson’s question, locating the disputed row and drafting the explanation. Train the operator to repeat the control without the agent. To scope a pilot, bring the name of one report, its owner and the question sales needs answered. [Describe the process in English](https://golemworkers.com/application/?lang=en); do not send passwords, customer records or production exports.

Still choosing a read-only route? See the [1C pilot access guide](https://golemworkers.com/articles/ai-1c-read-only-pilot-report-access).
