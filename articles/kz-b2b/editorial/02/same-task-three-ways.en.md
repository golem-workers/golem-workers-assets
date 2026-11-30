# One synthetic input: three ways to produce a checked draft

Input in Kazakh: “Сәлеметсіз бе! 15 дана А тауары керек. Астанаға 28 қарашаға дейін жеткізе аласыздар ма?”
English translation: “Hello! We need 15 units of product A. Can you deliver to Astana by 28 November?”
The goal in every option: extract items, quantity, city and requested deadline; flag the missing year and SKU; do not confirm delivery or send anything. This is an author-created framework, not a completed pilot.

1. Chat: an employee supplies text approved for processing, asks for the field template to be completed, checks it against the source and manually saves the draft. Available apps may help, but their availability and permissions are checked separately.
2. Fixed AI workflow: an agreed source supplies the email; one step extracts fields; programmatic checks and a manager check the result; the draft is saved to an approved destination. The route is predefined; integration with the source and save destination needs verification.
3. Agent: receives the same goal and restricted tools; for this email there is no useful reason to select new sources or steps. It too must return the same draft and stop. An agent loop is therefore not justified for this bounded task. It becomes a separate testable hypothesis only when the task expands, for example to investigating a discrepancy, and does not inherit permission to write.

Selection criterion: whether a verifiable draft produced with manual initiation is sufficient, or a regular managed flow is required. The number of integrations alone does not establish a need for agent planning.
