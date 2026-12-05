# Delivery fee calculation: when a rate card beats an AI agent

“The packed parcel weighs 5.001 kg. Please send it to the shop. Actually, the warehouse might take it.” A dispatcher in Almaty has a rate card and two delivery addresses in the email thread. A fluent assistant could quote a plausible fee before anyone notices that the buyer never settled the destination.

Ask for two different outputs. With one confirmed address, return a fee and the tariff row behind it. With two possible addresses, return **a question and no fee**. A system that always supplies a number fails this test, even if its arithmetic is impeccable. You can run the exercise without connecting a CRM or sharing a customer address.

## Make one gram matter

Use this fictional rate card, version V1, for a single packed parcel. Zone A costs KZT 2,000 up to and including 5,000 g, plus KZT 350 for each additional kilogram or part thereof. Zone B starts at KZT 3,200 and adds KZT 500 on the same basis. Assume each address has already been mapped to a zone and the dispatcher knows the gross weight in whole grams. These are not carrier rates. The exercise excludes taxes, dimensions, insurance and other charges.

The structure has real counterparts: [Adobe Commerce](https://experienceleague.adobe.com/en/docs/commerce-admin/stores-sales/delivery/basic-methods/shipping-table-rate) describes table rates based on weight and destination. [WooCommerce's table-rate guide](https://woocommerce.com/document/table-rate-shipping/) recommends writing down sample carts and their expected charges before setting up rules. Neither source supplies these numbers or demonstrates a connection to a Kazakhstan carrier.

![A rate-card row selected by zone and shipment weight.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/bdae449af0c0b927f14c59e13a7757075afc31dd/articles/kz-delivery-fee-test/tariff.webp)

## Three requests, three different jobs

Start with a confirmed zone A address and a parcel weighing exactly 5,000 g. A filtered sheet returns the V1 base row: KZT 2,000. For a small, stable rate card, an exact lookup will do. Have the dispatcher point to the row rather than summarise the tariff from memory. If two active rows fit equally well, the lookup is not complete. The rate owner has a conflict to fix.

Add one gram without changing the address. Only 1 g sits above the allowance, but it triggers a full increment: **2,000 + 350 = KZT 2,350**. At 6,000 g the fee is still KZT 2,350. At 6,001 g it becomes KZT 2,700. A spreadsheet formula or a small script can reproduce all three results. Keep the weight in grams: round 5.001 kg to 5 kg before applying the rule and you lose the entire surcharge.

Now keep the weight at 5,001 g and restore the customer's ambiguous wording. The shop is in zone A; the warehouse is in zone B. The two calculations yield KZT 2,350 and KZT 3,700. Neither the cheaper price nor the last address mentioned tells you where the parcel is going. A good draft says: “Should this parcel go to the shop or the warehouse? We'll confirm the fee once we know which address to use.” Leave the amount **blank, not zero**. A downstream order form may interpret zero as free shipping.

|Case|Zone|Weight, g|Expected KZT|Method|Acceptance check|
|---|---|---|---|---|---|
|At the limit|A|5000|2000|Lookup|Limit is inclusive|
|One gram over|A|5001|2350|Formula|One started kg|
|Two addresses|A / B|5001|—|Clarification|No amount returned|

![Two destinations in one enquiry: the buyer must settle which one applies.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/bdae449af0c0b927f14c59e13a7757075afc31dd/articles/kz-delivery-fee-test/exception.webp)

## Does the exception even need an agent?

Try two buttons labelled “shop” and “warehouse” first. If buyers choose from a list, there is nothing for a model to interpret. Where sales staff read long Russian or Kazakh email threads, a language assistant might locate both statements and draft the question in the buyer's language. Compare that draft with a fixed bilingual template. Count missed contradictions and the time someone spends checking each reply. A polished paragraph that takes longer to correct loses to the template.

[Anthropic's distinction between workflows and agents](https://www.anthropic.com/engineering/building-effective-agents) is useful here: code can prescribe a sequence, while an agent can choose its next step. A single clarification does not require autonomous planning. If staff already use a general-purpose assistant, they can reuse its document reader and draft editor. That does not grant access to today's rate card, certify the zone mapping or authorise the assistant to send a price. Train the reviewer to locate the address in the source, identify the rate row and then approve the reply.

## Take a boundary case to the demonstration

[Download the test sheet](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/bdae449af0c0b927f14c59e13a7757075afc31dd/articles/kz-b2b/editorial/20/control.en.csv) and fill the empty row with one anonymised order of your own. Agree on the expected outcome with dispatch **before** showing the input to a vendor. Also try a missing weight, an unknown zone and an enquiry naming both addresses. None should get a fee under this exercise. Before a live pilot, name the tariff owner, the person who confirms the destination and the person allowed to quote the customer.

This replay selects tools; it does not measure savings. Keep the lookup for the base charge, keep arithmetic in a formula, and test language assistance only where someone must interpret a message. To [discuss a delivery pilot](https://golemworkers.com/application/?lang=en), describe one ambiguous enquiry and the field that must stay empty. The first discussion needs no real customer names or street addresses.

For a buying decision rather than a rate calculation, use the [vendor offer comparison](https://golemworkers.com/articles/chatgpt-automation-ai-agent-compare-offers).
