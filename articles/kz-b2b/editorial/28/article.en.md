# Cost per accepted document: split the bill, not the retries

An Almaty distributor closes the month with a KZT 150,000 bill and 200 requests to a model. That works out at KZT 750 per request. When the sales director asks what another hundred quotes would cost, it is tempting to multiply by 750. The trouble is that the company buys capacity and model usage, not approved quotes. A second attempt can cost money without producing a second document.

This **synthetic month-end exercise** is for a finance lead and two department heads. It is not a vendor price, customer result or tax calculation. It answers two questions that often get mixed together: does the management ledger reconcile to the bill, and which department has agreed to carry each part? Neither answer alone tells you whether a pilot is worth expanding.

## Match the bill before counting the output

Suppose infrastructure and support cost KZT 120,000 together. The model-usage lines add a further KZT 18,000 for sales and KZT 12,000 for purchasing. All figures are already in tenge. There is no model usage hidden in the shared line. The three amounts tie to KZT 150,000. Initial integration, training and the reviewers’ time are outside this bill, so do not present the result as fully loaded process cost.

For sales, count a quote once a reviewer accepts an identified version. For purchasing, count an accepted purchase requisition. Keep a document ID, department, acceptance timestamp and status. Three requests to correct one quote belong on the usage side three times if they were billed; the accepted document appears on the output side once. A draft left in someone’s inbox does not count. A document started in November but accepted in December is work carried forward, not November output. Record that timing difference before comparing two months.

| Month-end measure | Sales | Purchasing | Control total |
|---|---:|---:|---:|
| Model requests, including retries | 120 | 80 | 200 |
| Distinct accepted documents | 90 | 30 | 120 |
| Direct model cost, KZT | 18,000 | 12,000 | 30,000 |
| Shared cost by reserved capacity, KZT | 80,000 | 40,000 | 120,000 |
| Total charged to department, KZT | 98,000 | 52,000 | 150,000 |

## Change the allocation key; keep the invoice fixed

Before the month began, suppose sales reserved twice as much capacity as purchasing. Under that 2:1 agreement, sales carries two thirds of the shared bill. Its cost per accepted document is 98,000 / 90, about **KZT 1,089**. Purchasing gets 52,000 / 30, about **KZT 1,733**. Across the company the figure is **KZT 1,250**, calculated as 150,000 / 120. An unweighted average of the two department rates would give purchasing the same influence as sales despite accepting only a third as many documents. Keep the unrounded amounts in the ledger and round the display only.

Now let finance allocate the same shared cost by request count. Sales made 60% of requests and purchasing 40%, so their shares become KZT 72,000 and KZT 48,000. Add direct model costs back: KZT 90,000 for sales and KZT 60,000 for purchasing. That gives **KZT 1,000 and KZT 2,000** per accepted document. No supplier charged an extra tenge. Reserved capacity assigns the cost of keeping a service available; request count assigns it by share of attempts. Sales still made more requests than purchasing, yet its share falls from two thirds to 60%. Neither rule, on its own, demonstrates that the more expensive team does worse work.

The FinOps Foundation distinguishes [allocation of shared costs](https://www.finops.org/framework/capabilities/allocation/) from [unit economics](https://www.finops.org/framework/capabilities/unit-economics/). Those are useful methods, not a prescribed allocation ratio. The amounts and the 2:1 reservation here are assumptions you can replace.

## What to take into the monthly review

Download the [KZT allocation worksheet](control.en.csv) and [calculation check](replay.py). Keep the agreed basis in one copy and run the alternative in another. Have each department sign off the accepted-document list; ask finance to check that a subscription was not charged both directly and through the shared pool. If retries cluster in one workflow, inspect a few document histories before changing anyone’s budget.

Leave an untagged charge unallocated until someone identifies it. If the team has costs but accepts no documents, report the spend and leave unit cost undefined, not zero. For an actual foreign-currency invoice, record the conversion date, rate and basis separately. Do not mix currency amounts. A reusable agent workspace can support different tasks, but that does not make their costs interchangeable. As a handover exercise, ask a second employee to reconcile the same bill without help from the person who built the worksheet.

For a decision before purchase, see [how to compare an estimate for reusable components](https://golemworkers.com/articles/ai-agent-reuse-component-estimate-kzt). For a decision about an existing monthly bill, [describe one workflow for a pilot discussion](https://golemworkers.com/application/?lang=en). An anonymised example, an owner and an acceptance rule are enough. Do not send customer records or bank details.
