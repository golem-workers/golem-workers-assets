# Sales report reconciliation: which number goes on the slide?

At Monday’s trading meeting, the director asks where sales stood at Friday close. The slide says KZT 1,090,000. Friday’s email says KZT 1,130,000. Picking the newer file would be a mistake: the slide promises a figure **as of 18:00 Almaty time on Friday, 4 December**. Which entries had been posted by then?

Take a fictional distributor. Its internal weekly measure is the value of posted sales less posted returns. It is neither cash collected nor a definition of revenue for statutory accounts. An AI assistant can draft the slide. The sales lead still owns the definition and decides whether the figure is fit to present.

## Rebuild the slide from four postings

Open the [sample ledger](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/5c580277f2d2224ddec01f9106b370f2ed556cc9/articles/kz-b2b/editorial/23/ledger.csv). There was no activity earlier in this reporting week. Sale S1 posted at 10:00 for KZT 820,000; S2 followed at 15:00 for KZT 380,000. Return R1 for KZT 70,000 posted at exactly 18:00. R2 for KZT 40,000 posted at 18:01. Returns already carry a minus sign. Subtracting these signed amounts again would increase sales.

The cutoff includes a posting stamped exactly at close. Start from KZT 1,200,000 and add the signed R1 amount, not R2. The last row is a valid transaction, not a mistake to delete from the workbook. If the director asks for the latest position as well, show it alongside the closing figure and label each time separately.

![Sales slips and a separate return slip beside the calculator.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/5c580277f2d2224ddec01f9106b370f2ed556cc9/articles/kz-sales-slide/register.webp)

|Cutoff|Posting IDs|Amount, KZT|Meaning|Fits 18:00 slide?|Action|
|---|---|---|---|---|---|
|17:59|S1 S2|1200000|Before returns|No|Reject gross figure|
|18:00|S1 S2 R1|1130000|Includes first return|Yes|Label time and source|
|18:01|S1 S2 R1 R2|1090000|Includes second return|No|Show separately|

## Ask for the posting IDs, not just the total

For 18:00 you should get S1, S2 and R1. Move the cutoff back one minute: the total should rise by KZT 70,000. Move it forward to 18:01: the total should fall by KZT 40,000 from the closing figure. This catches a strict “before” filter where the business meant “up to and including”. Both filters would look fine in a week with no entry on the boundary.

In a workbook, [SUMIFS](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b) lets you apply multiple criteria. Set the start of the week and the inclusive upper bound on the posting-time column, then sum the signed amounts. Check that the timestamps are date/time values rather than strings that happen to look like dates. The [reference calculation](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/5c580277f2d2224ddec01f9106b370f2ed556cc9/articles/kz-b2b/editorial/23/reconcile.py) uses an explicit +05:00 offset; the [Python datetime documentation](https://docs.python.org/3/library/datetime.html) explains the distinction between aware and naive timestamps. The exercise checks three totals and their constituent IDs. It says nothing about whether an export from your system captured every transaction.

## Keep the evidence with the speaker notes

Save a copy of the input and note when it was extracted. That is a different field from the time the figure describes. Record the copy’s name, the timestamp field, the return rule and the owner in the notes. For this slide, a useful caption is “Posted sales less posted returns, 4 December, 18:00 Almaty time”. Versioning matters if someone can enter a Friday-dated transaction on Monday. Reopening an overwritten workbook may not reproduce what Friday’s team actually saw.

![Two colleagues check the slide caption against the review sheet before the meeting.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/5c580277f2d2224ddec01f9106b370f2ed556cc9/articles/kz-sales-slide/review.webp)

If the original file is gone, do not put Friday’s label on a fresh calculation. Hold the figure back or mark it as a restatement based on the new extract. The UK government’s [AQuA Book](https://www.gov.uk/government/publications/the-aqua-book-guidance-on-producing-quality-analysis-for-government) treats quality assurance as part of analytical work. In a small sales team, that need not mean another committee: one person drafts the slide, a colleague recomputes the three rows, and the lead decides whether to present it.

## Hand the next check to a colleague

Give the analyst the [reconciliation sheet with a blank case](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/5c580277f2d2224ddec01f9106b370f2ed556cc9/articles/kz-b2b/editorial/23/control.en.csv) and a different anonymised extract. Withhold the answer. Ask them to choose the cutoff, identify the boundary return and explain why the neighbouring figure does not belong. The sheet and calculation transfer to another department; the metric definition may not. Purchasing, for example, might care about when goods arrived rather than when a posting appeared. Let the assistant collect references and propose a caption. Leave the sum to a formula and the decision to distribute the slide to a person.

If two versions of the same number regularly reach your meetings, [describe the workflow for a pilot discussion](https://golemworkers.com/application/?lang=en): who prepares the extract, who signs off the slide, and what decision the director needs to make. Field names and a cutoff rule are enough to start; no customer figures are needed.

To assess the assistant rather than the slide, use the [separate pilot acceptance framework](https://golemworkers.com/articles/ai-agent-pilot-acceptance-quality-cost-per-task).
