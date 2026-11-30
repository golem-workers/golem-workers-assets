# Component register and matched-scope estimate

A template, not a supplier offer. All records and amounts are synthetic, before applicable taxes and without currency conversion.

## Fields

Output; prohibited actions; component/version; licence/owner/term; compatibility; permitted evidence/date/expected and actual result; remaining work/hours/rate; acceptance/training/manual route/handover; one-time and recurring costs/limits/taxes/exclusions; unknown/owner/response date.

## Examples

Example1:file reading from a permitted export, hypothetical synthetic-v1. Rights and compatibility are merely declared:clarify until a real record exists. Example2:live-ERP-adapter without version,licence or evidence:clarify,not ready and not zero-cost unknown work.

## KZT

A:52h ×15000 =780000KZT. B:36h ×15000 +30000 =570000KZT. Setup difference210000KZT. At Bmonthlyfee delta20000KZT:advantage after6months90000KZT;after12months Bcosts30000KZTmore. Common costs cancelled from comparison,not zero. Not fullTCO/ROI or observed savings.

## Check

Run python3 estimate_fixture.py beside estimate-example.json. Only arithmetic and declared fields are checked;not evidence authenticity,code,languages,LLM or integration.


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
