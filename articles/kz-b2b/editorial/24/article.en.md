# Voice notes to CRM: was Friday a call or a contact?

A sales rep leaves a meeting and dictates a reminder: “Call on Friday. The order is not confirmed. They asked for fifteen boxes.” That should make a useful follow-up. In our synthetic audio test, though, the recogniser turned the instruction to call into *paula on friday*. A CRM assistant that treats Paula as a person could create a perfectly tidy record for somebody the rep never mentioned.

For a sales lead, the useful question is not whether the summary reads well. It is **which fields the assistant can propose, and which fields it must leave alone even with a perfect transcript**. Fifteen boxes requested is not fifteen boxes ordered. A rep’s recollection after a meeting is not a confirmation from the buyer.

## Listen before looking at the proposed fields

The [audio clip is 7.51 seconds long](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-b2b/editorial/24/note.wav), including silence at the end. It contains a synthetic voice, not a customer recording. Write down the next action, the quantity and the order status. Then open the [text used to generate the audio](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-b2b/editorial/24/reference.txt). Notice what is missing: no contact name, calendar date, price or delivery deadline.

The [raw recognition output](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-b2b/editorial/24/recognition.txt) retained *fifteen boxes* and the negation in *not confirmed*. But the opening was *paula on friday*. Two runs with the same settings returned the same output. Reproducibility is not accuracy: in this case the mistake was reproducible. We used English because a local English model was available. Publishing this exercise in three languages does not make it a benchmark of Kazakh or Russian speech recognition.

![A headset and three draft fields to compare against the original audio.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-voice-crm/listen.webp)

|Field|Intended meaning|Recognised words|Draft decision|Reviewer|Do not|
|---|---|---|---|---|---|
|Task|Call on Friday|paula on friday|Clarify action and date|Memo author|Create a contact called Paula|
|Request|Asked for 15 boxes|fifteen boxes|Requested: 15 boxes|Sales rep|Book an order|
|Stage|Order not confirmed|not confirmed|Leave stage unchanged|Deal owner|Confirm from the rep’s recollection|

## Give each field its own release rule

Allow the assistant to propose “requested quantity: 15 boxes”, linked to the source. Keep booked quantity untouched. The task needs a different check: the rep replays the words, confirms the verb, names an owner and specifies which calendar Friday they meant. Do not calculate the date from the upload time. A note recorded yesterday may only have arrived today. If nobody owns the action yet, leave a question for the rep rather than assigning a task to the nearest plausible colleague.

The deal stage stays unchanged throughout this exercise. Cover the word *not* and read the sentence again: the meaning reverses. This is a deliberate test edit, **not** an error observed in the audio run. Even if the rep had actually said “confirmed”, the deal owner would still need whatever evidence the company accepts for a stage change. The memo can point to the evidence to request; it cannot supply the buyer’s agreement.

## Test the transcription and the handover separately

The [replay commands](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-b2b/editorial/24/replay.sh) synthesise the reference text and pass the audio to the local English [PocketSphinx](https://pocketsphinx.readthedocs.io/en/latest/) model through [FFmpeg’s asr filter](https://ffmpeg.org/ffmpeg-filters.html#asr). The recognised words come from frame metadata, not a prepared summary. The installed FFmpeg version was 6.1.1. A different model, voice or software version may produce different words. One clean clip tells you nothing about recognition on a noisy street in Almaty, in a sentence that switches languages, or when someone dictates a part number.

Now test the handover without writing to a live CRM. [Dynamics 365 Sales documents calls and tasks as activities](https://learn.microsoft.com/en-us/dynamics365/sales/manage-activities) that can be tracked against the customer. That distinction helps design a field map; it is not evidence that a connector is installed. Give a colleague the draft and ask them to show where they can hear the source, correct the action and verify that the deal stage has not changed. If they cannot tell a proposed change from a committed one, stop the pilot there.

![Two colleagues replay the memo before approving the CRM draft.](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-voice-crm/approve.webp)

## Hand the next memo to someone who did not configure the agent

Give the colleague the [review sheet with a blank case](https://raw.githubusercontent.com/golem-workers/golem-workers-assets/0622a9b7969c3137d3e9ee2e508eef702db660a4/articles/kz-b2b/editorial/24/control.en.csv) and a fresh, authorised practice clip. Do not tell them where the trap is. Ask them to distinguish the rep’s task from the customer’s promise, identify the words supporting each field and name the person who can resolve a doubt. A purchasing team could reuse the worksheet and recording workflow, but would need its own field meanings and approval rules.

For a Kazakhstan pilot, collect separate anonymised samples in the team’s working languages, including examples of switching between them. There is no need to record customer negotiations for this exercise. Have the rep dictate their own note using invented details. To [discuss a pilot, describe the workflow](https://golemworkers.com/application/?lang=en): who dictates, which three fields matter, and which field must never change without approval. Real customer voices are not required.

For written enquiries, use the [separate CRM intake field map](https://golemworkers.com/articles/ai-crm-lead-intake-field-map-duplicate-check).
