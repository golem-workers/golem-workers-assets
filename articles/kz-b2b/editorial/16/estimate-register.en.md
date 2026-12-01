# Component register and matched-scope estimate

A template, not a supplier offer. All records and amounts are synthetic, before applicable taxes and without currency conversion.

## Fields

Output; prohibited actions; component/version; licence/owner/term; compatibility; permitted evidence/date/expected and actual result; remaining work/hours/rate; acceptance/training/manual route/handover; one-time and recurring costs/limits/taxes/exclusions; unknown/owner/response date.

## Examples

1. A reader for a permitted export, labelled synthetic-v1. The supplier declares rights and compatibility but supplies no test record. Hold for clarification.
2. A proposed live ERP adapter has no version, licence or test evidence. Do not mark it ready or budget the unknown work at zero.

## Calculation in KZT

A: 52 hours × KZT 15,000 = KZT 780,000. B: 36 hours × KZT 15,000 + KZT 30,000 = KZT 570,000. B starts KZT 210,000 cheaper. If its monthly fee is KZT 20,000 higher, its advantage falls to KZT 90,000 after six months. At twelve months B costs KZT 30,000 more. Costs common to both options cancel out of the comparison; they are not zero. This is neither a total cost of ownership calculation nor a measured saving.

## Check

Download the [script](estimate_fixture.py) and [sample data](estimate-example.json) into the same folder and run `python3 estimate_fixture.py`. It checks arithmetic and whether declared fields are filled in. It cannot authenticate evidence or test a live integration.

## Reconcile the revised quotation before approving payment

Suppose procurement retains quote B at KZT 570,000. The next revision adds “file reader adaptation”: eight hours, another KZT 120,000. The agreed file format, columns and output document have not changed. The revised total is KZT 690,000. Being cheaper than A at KZT 780,000 is not a reason to approve the new charge.

Match revisions **by deliverable, not by line description**. B already allows eight hours to map the columns in that file and save a draft. If the new line delivers the same thing, hold the KZT 120,000 for clarification and ask for a corrected quote. If the buyer has now requested a second, different file format, that is a new deliverable: price it as a change, outside the original comparison. An unexplained line is neither an automatic deduction nor an approved expense.

| Reconciliation field | Entry for this example |
|---|---|
| Original line and boundary | B-02: one agreed format, mapped columns, saved draft |
| Difference on revised line | B-02a: same format and output; no distinct deliverable identified |
| Amount held for clarification | 8 × 15,000 = KZT 120,000; request a breakdown |
| Evidence that would change the decision | Sample of a second format, a new processing rule and a separately deliverable result |

The line identifiers are fictional. On a real order, retain the quote revision, the change requester and the agreed output. Reconciliation does not establish whether an invoice is legally payable; it records which amount needs an explanation and why.
