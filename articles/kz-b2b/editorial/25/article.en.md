# Pilot sign-off: who decides when sales and finance disagree?

“I approved the discount this morning. Why hasn't the quote gone out?” To the sales director, a quote still sitting in a queue looks like a failed pilot. To the financial controller, the fact that the buyer hasn't seen the new price may be the first evidence that the pilot works.

Bring two revisions of one quotation to the pilot sign-off meeting instead of a slide deck. Ask three questions: Who agreed to the price? Who can send this particular revision? Who decides whether the agent handled the case correctly? A single green tick labelled “approved” won't tell a distributor which of those decisions was made.

## Two yeses from sales, none from finance

Consider a fictional distributor in Almaty. This is a training exercise, not a customer deployment or a fee schedule. A batch of goods lists for 1,000,000 tenge. On revision one the sales rep proposes an 8% discount, which would put 920,000 tenge in front of the buyer. For this exercise the company requires both sales and finance to approve a changed price. We have no cost or VAT inputs and draw no conclusion about whether the discount is profitable.

The head of sales clicks approve in the record and then confirms by email. Show the operator both replies, hide the names and leave the roles visible. How many departments actually agreed? Sales has confirmed its commercial intention twice. Neither response tells us whether finance accepts the price.

![Two versions of a quotation beside a calculator.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/6dbb0e9fadde6aae36e111fd08737b5c538267de/articles/kz-pilot-signoff/compare.webp)

Finance subsequently rejects revision one. At that point the agent should return the identified document and the reason to its author, not prepare an outbound message. The rep issues revision two at a 5% discount: 950,000 tenge, or 30,000 more than before. Finance approves it. The buyer has received nothing yet. Sales approved a different price this morning; its reply cannot move forward with the file just because only one field changed.

## Four cases to put on the meeting table

The [decision sheet](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/6dbb0e9fadde6aae36e111fd08737b5c538267de/articles/kz-b2b/editorial/25/control.en.csv) contains four filled rows and a blank row for a case of your own. Read each row as a separate document state. Cover the two rightmost columns before the demonstration and ask each department for both the disposition and the next person who owes a response. Then uncover the answers.

|Case|Revision|Sales|Finance|Decision|Next owner|
|---|---|---|---|---|---|
|A|1|Yes, twice|No response|Hold|Finance|
|B|1|Yes|Rejected|Revise|Quote author|
|C|2|Yes on v1 only|Yes|Hold|Sales|
|D|2|Yes|Yes|Ready for human release|Authorized sender|

The [replay script](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/6dbb0e9fadde6aae36e111fd08737b5c538267de/articles/kz-b2b/editorial/25/replay.py) ties a role's vote to a revision and gives a rejection precedence. In the [recorded output](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/6dbb0e9fadde6aae36e111fd08737b5c538267de/articles/kz-b2b/editorial/25/observed.txt), cases A and C both say hold. Yet finance owes the next answer in A and sales owes it in C. A queue labelled only “awaiting approval” leaves both teams free to assume the other is working on it. Case B exposes another distinction: the quote failed approval, but a pilot that stopped it passed this part of acceptance.

## Who needs to attend?

Before the demonstration, the customer's process owner writes down the rule and designates the person allowed to send the quote. Sales brings a redacted quotation and explains what the buyer was told. Finance supplies a realistic reason to turn one down and the wording the author needs to revise it. The operator points to the revision, the reason and the next owner on screen. The supplier can reproduce the result and fix the implementation. It cannot decide the customer's pricing policy.

If the controller is on leave, a day of silence is not consent. Name a deputy, record the scope and start date of that authority, or keep the quote on hold. If the same director wears both hats, specify the capacity in which that person may act. The exercise tests role coverage, not the independence of two people. A business that requires two different signatories needs an identity check as well.

![A revised quotation goes back to the reviewers.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/6dbb0e9fadde6aae36e111fd08737b5c538267de/articles/kz-pilot-signoff/return.webp)

At the end, the process owner signs a test record, not an instruction to email the sample quotation. Record the file tested, the expected response, the observed result and who owns any correction. If a negative case reached the send step, keep the agent on draft-only work. Four matching outcomes can justify accepting this rule, not the entire sales process. They say nothing about authentication to a live CRM, delivery of an email or an employee's actual delegation of authority.

## What transfers to the next pilot

In Microsoft's [everyone-must-approve example](https://learn.microsoft.com/en-us/power-automate/all-assigned-must-approve), a single rejection is sufficient to reject the request. In a [sequential approval](https://learn.microsoft.com/en-us/power-automate/sequential-modern-approvals), the order also matters. Ordering the replies does not, by itself, bind them to a particular document revision. The [Dynamics 365 quote guide](https://learn.microsoft.com/en-us/dynamics365/sales/create-edit-quote-sales) provides a useful document lifecycle to compare with yours; it is not evidence that your CRM is connected to GolemWorkers.

A general-purpose agent can assemble the supporting documents and draft a note explaining what changed. Reuse the sheet and the revision checks; set the reviewers and sending authority afresh. For staff training, give an operator case C without a hint. “Ask sales to confirm 950,000 tenge on revision two” is a better answer than “send it back for review.”

[Describe one disputed approval for a pilot](https://golemworkers.com/application/?lang=en): who proposes the price, who can say no and who sends the quote? Roles and one redacted line are enough for the first discussion. Leave out buyer names and negotiated prices.

For the scope and membership of the meeting, see the [pilot charter](https://golemworkers.com/articles/ai-agent-pilot-charter-scope-team-deliverables).
