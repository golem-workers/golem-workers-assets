# Quote turnaround time: what was the buyer waiting for?

At 09:00 an Almaty distributor receives a request for a price on twelve packs. At 11:00 the sales rep sends the quote. Seeing a two-hour gap, the sales director considers an AI writing assistant. Before buying one, ask the rep a different question: what information, if it had arrived earlier, would have let you send the quote sooner?

**Q-17 is a synthetic request**, not a customer deployment. All times fall on one working day in Almaty. The clock starts when the request arrives and stops when the first checked quote goes out. It does not run until the buyer accepts or pays. Both boundaries matter: timing from the first keystroke would hide part of the buyer's wait.

## Reconstruct the request before timing the writer

The price list uses individual units. The email asks for packs but does not say how many units each pack must contain. The rep asks the buyer to confirm the pack size. While the buyer checks, the rep fills in the company details and saves the draft with the total blank.

| Interval | What happened | Evidence to look for |
|---|---|---|
| 09:00–09:10 | Rep read the request and asked for units per pack | Incoming email and outgoing question |
| 09:10–10:40 | Buyer checked the quantity; the rep could not calculate the total | Question and first reply specifying a quantity |
| 09:20–09:35 | Rep completed the independent part of the draft | Start and finish in the exercise work log |
| 10:40–11:00 | Rep applied the confirmed quantity, checked the total and sent the quote | Calculation version and outgoing email |

An email timestamp establishes when a message went out, not how long someone spent composing it. On a real pilot, substantiate the first and last work intervals with a rep's time record or direct observation. If neither exists, mark the effort unknown. Gaps between emails are a poor way to rate individual performance.

## The fifteen minutes that count twice

The buyer experienced **120 minutes** of quote turnaround time. The rep spent **45 minutes** on this request: 10 + 15 + 20. The clarification took **90 minutes** from question to usable reply, but it overlapped the drafting work by 15 minutes. That leaves **75 minutes** with no work on this request. The timeline reconciles: 45 + 90 − 15 = 120. If two people work concurrently, their person-minutes add up for labour costing, not for measuring elapsed time.

Suppose an assistant cuts the independent drafting step from 15 minutes to 5. With everything else unchanged, it frees ten minutes of the rep's time; the quote still goes out at 11:00. Now hold drafting time constant and move the buyer's usable reply from 10:40 to 10:10. The draft is ready. Allow the same twenty minutes for calculation, checking and dispatch: the quote goes out at 10:30, **90 minutes** after receipt. Neither calculation predicts savings across a sales team or sets a service-level commitment.

## Choose a pilot that can change the finish time

Give the rep and sales lead separate copies of the [timing worksheet](control.en.csv). Ask each to identify the start, finish, owner and evidence for each interval. When the answers differ, ask: What fact was missing? Who could supply it? What work could already proceed? Use the [replay script](replay.py) to check the arithmetic. A polite reply without the pack size does **not** close the clarification interval.

If missing pack sizes recur, first try a units-per-pack field on Russian and Kazakh intake forms. A general-purpose agent could flag the omission and draft a question using wording the team can reuse across product lines. It should not invent a quantity or send a price unapproved. Teach a second rep to reproduce the timing analysis without the pilot designer. In the next sample, separate complete requests from those requiring clarification; compare elapsed time and labour time separately. One request is not a departmental benchmark.

The method draws on [Microsoft's event-log data requirements](https://learn.microsoft.com/en-us/power-automate/process-mining-processes-and-data) and the [Lean Enterprise Institute's explanation of current-state mapping](https://www.lean.org/lexicon-terms/value-stream-mapping/). For a different failure at the pricing step, see [how to resolve overlapping price-list dates](https://golemworkers.com/articles/overlapping-price-list-dates-sales-quote). To [discuss your quotation process](https://golemworkers.com/application/?lang=en), bring an anonymised sequence of events and one disputed interval. There is no need to share a customer's correspondence.
