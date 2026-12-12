# Two prices for one SKU: which line belongs on the quote?

An Almaty buyer asks for a quote on 12 boxes of fasteners for dispatch on 15 December. The sales rep finds the same SKU twice: KZT 18,000 per box on one line and KZT 19,200 on the other. Which should go on the quote? In this example, neither yet. Both lines cover the dispatch date. Sorting the spreadsheet differently should not change what the buyer pays.

## Establish which date controls the price

The email date, the day someone prepares the quote and the dispatch date can be different. Our exercise uses the **dispatch date**, with both ends of each validity period included. That is a test assumption, not a rule for trading in Kazakhstan. Ask the price-list owner what controls their actual decision: a contract clause, an approved sales policy or an identified edition of a price list. If nobody can say, changing the lookup formula will not settle the question.

Here is the entire fictional price list for December 2026. Both rows refer to SKU K-12, the same customer group and a box as the selling unit. Prices are in tenge. We do not model VAT, delivery or discounts; the result is a line amount, not an invoice total.

| Line | Effective from | Valid through, inclusive | Price per box |
|---|---|---|---:|
| A | 1 December | 15 December | KZT 18,000 |
| B | 15 December | 31 December | KZT 19,200 |

On 14 December only A applies: 12 × 18,000 = **KZT 216,000**. On 16 December only B applies: **KZT 230,400**. On the 15th either amount can appear. The KZT 14,400 difference is neither a demonstrated loss nor a discount the customer is entitled to. It tells the price-list owner how much the unresolved choice changes this quote.

## A test that does not require knowing the right price

Reverse A and B without changing a cell. A lookup that returns the first matching SKU now picks a different price. Microsoft's [XLOOKUP documentation](https://support.microsoft.com/en-us/office/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929) describes that first-match behaviour. Excel did what it was asked. The sales rep needed a different answer: **all eligible lines**, and whether exactly one remained.

Filter for SKU, customer group, unit, currency and applicable quantity conditions before checking the dates. [Business Central's pricing documentation](https://learn.microsoft.com/en-us/dynamics365/business-central/sales-how-record-sales-price-discount-payment-agreements) illustrates why minimum quantities and validity dates belong in that decision. It does not establish an integration with your ERP. If the buyer wrote “12 pieces” but the price is per box, stop before the date test: someone needs to confirm the pack size.

## Put the exception on the worksheet, not on the buyer's quote

Record the price-list edition, chosen date and reason for using it, candidate IDs and outcome. **No matches:** ask for a current list and leave the amount blank. **One match:** show the rep the source line, quantity and multiplication. **Multiple matches:** return the IDs and periods to the price-list owner without a sendable total. On 1 January neither line applies; silently reusing the last known price would turn missing evidence into a promise.

The [worksheet](control.en.csv) gives four dates and their expected outcomes. The [small test program](replay.py) runs the same cases with the rows reversed. If the owner formally changes A's end date to 14 December, test the revised edition: only B should remain on the 15th. Do not edit the source on the owner's behalf. A company with an approved contract-price precedence rule should test that rule instead of treating every overlap as an error.

An agent can extract the request from an email and draft a useful question: “A and B both cover 15 December. Which document establishes precedence?” Leave the filtering and multiplication to a reproducible calculation. Have a sales rep run the four dates without the pilot developer present. Selecting a price is not authority to send it; [quote approval](https://golemworkers.com/articles/customer-email-to-quote-pricebook-approval) is a separate step.

[Describe how your team prepares quotes](https://golemworkers.com/application/?lang=en). An anonymised request, two disputed lines and the pricing-date rule are enough to discuss a pilot. Keep the full customer price book in-house.
