# 03: Return-visit storyboard

**One synthetic patient, one problem carried through, three scenes.** Every frame carries a
"Synthetic patient" banner.

**Record from real screens.** The owner's concept images are invented mock-ups. Don't build
from them; see the list at the end. Record in a demo practice with `document_excerpts`
switched on.

## The synthetic patient

**Test Patient A (synthetic), 62.** Problems:
- **Type 2 diabetes.** This is the one we follow.
- **Hypertension**, stable.
- **CKD stage 3a**, stable.

The clinical content is deliberately ordinary. No drug doses are shown.

**Recording note: date order matters.** The outside letter must be dated *after* visit 1,
and visit 2 must come soon enough after the letter. Otherwise the excerpt counts as stale
and drops off the Huddle. It stays in the Timeline and the document view. (From reading
the code: `ai-scribe/api/src/services/db/documentExcerpts.ts` L596, `isExcerptStale`.) The
length of the freshness window was not checked; confirm it before choosing dates.

---

## Scene 1: First visit

**What's on screen:** the encounter. The note appears as a card per problem (from reading
the code: research notes A3).

**Diabetes A&P (synthetic):**
> **Type 2 diabetes.** A1c 8.1%, up from 7.4%. Discussed options; she prefers to work on
> diet and activity before adding a medication. Recheck A1c in 3 months. Refer to diabetes
> education.

**Suggested Tasks (2):** "Recheck A1c, 3 months" and "Diabetes education referral". The
clinician accepts both. Until accepted, they aren't tasks (from reading the code:
`frontend/src/components/shared/SuggestedTasks.vue`).

**Sign-off:** the clinician signs with **Attest and Copy** and pastes the note into the EHR
(from reading the code: `frontend/src/components/pages/Encounter/AttestEncounterModal.vue`
L29). On-screen caption: "You paste it into your EHR. There is no sync."

| Automatic | Clinician acts |
|---|---|
| Transcript; note card per problem; suggested tasks | Records; reviews the note; accepts tasks; Attest and Copy; pastes into EHR |

## Scene 2: Between visits, an outside letter arrives

**Action:** staff upload a diabetic eye exam report (synthetic ophthalmology clinic).

**On screen:** an excerpt arrives under **Type 2 diabetes** with:
- **Source line:** "Per Diabetic eye exam, [synthetic ophthalmologist], [synthetic eye
  clinic], [date]" (from reading the code: `frontend/src/utils/excerptFormatting.js`,
  `formatAttribution`)
- **Facts:** "No diabetic retinopathy. Repeat dilated exam in 12 months." (Status / Data /
  Mgmt / Next sections: from reading the code, `excerptFormatting.js` L79)
- **Status:** a **Pending review** chip (from reading the code:
  `frontend/src/components/ClinicalReadiness/ExcerptRowCard.vue`)

The clinician taps **View source**. The PDF opens with the sentence highlighted (from
reading the code: `frontend/src/components/shared/DocumentReviewPanel.vue` L181; highlight
per research notes A7). Then they tap **Accept**. They could have chosen **No action** or
**Re-tag** instead (from reading the code: `DocumentReviewPanel.vue` L206; research notes
A6).

**Caption:** "Each excerpt waits for you. Filing by problem is turned on practice by
practice."

| Automatic | Clinician acts |
|---|---|
| Reads the document; files the excerpt under diabetes; attaches the source line | Uploads (or staff upload); View source; Accept |

Not shown: fax. Fax intake is Stream Inlet, a paid add-on. Upload keeps the demo true for
every Pro practice.

## Scene 3: The return visit

**Huddle** (from reading the code: research notes A8; tabs Active Now / Falling Off / HCC
Due / Review Required). The Type 2 diabetes row shows:
- the last A&P, from visit 1
- the accepted eye-exam excerpt, with its source line
- the open task "Diabetes education referral". Stream doesn't know whether she went; it
  stays open until someone marks it.

Before the excerpt was accepted, it showed on this row with a dashed border and the
**Pending review** chip (from reading the code: research notes A6). One cut can show this.

**Timeline** for Type 2 diabetes: visit 1 A&P, then the eye exam excerpt, dated, with the
**External** chip (from the brief/docs: research notes A7; confirm the chip on screen
when recording).

**Recap:** a short summary of the problem. Label it AI-generated on screen (from reading
the code: `promptLLMGenerateRecap`, research notes A8; Pro only).

**In today's note:** the clinician can pull the excerpt in with **↪ Include in note** (from
reading the code: research notes A6). The visit's problem rail shows only accepted or
re-tagged excerpts (from reading the code: research notes A6).

| Automatic | Clinician acts |
|---|---|
| Huddle row, Timeline, Recap assembled | Opens the patient; decides; marks the education task done when it is |

---

## The short overview (60–90 seconds)

| # | Shot | On-screen caption | Secs |
|---|---|---|---|
| 1 | Banner, then patient header | "Synthetic patient. Real screens." | 5 |
| 2 | Visit 1 recording, then note cards appear | "Record the visit. The note is written by problem." | 12 |
| 3 | Diabetes A&P card, zoom on the decision line | "The decision and why, under the problem." | 8 |
| 4 | Suggested Tasks, Accept | "Follow-ups are suggested. You keep the ones you want." | 8 |
| 5 | Attest and Copy, paste into a generic EHR field | "You copy it into your EHR. There is no sync." | 8 |
| 6 | Upload, excerpt with Pending review | "An outside letter is filed under diabetes and waits for you." | 10 |
| 7 | View source, highlighted sentence, Accept | "Every excerpt links to the page it came from." | 10 |
| 8 | Visit 2: Huddle row | "Next visit: last decision, new letter, open follow-up." | 12 |
| 9 | Timeline with External chip | "The problem, in order." | 7 |
| 10 | End card | "Try it on your next visit." | 5 |

About 85 seconds.

## The walkthrough (4–5 minutes)

**0:00–0:20, opening.** "This is a synthetic patient: type 2 diabetes, hypertension, CKD.
We'll follow her diabetes across two visits and one outside letter."

**0:20–1:30, scene 1.** Record a short visit. Show the note arriving as cards, then the
diabetes A&P. "The decision and the reason sit under the problem, not in a block of text."
Show Suggested Tasks; accept two. "These aren't tasks until you accept them." Then Attest
and Copy, and the paste into the EHR. "This is the step you do every visit. Stream doesn't
connect to your EHR."

**1:30–2:45, scene 2.** Upload the eye exam report. Show the excerpt under diabetes, the
source line, and the Pending review chip. Then View source and the highlighted sentence.
"You check it against the page." Then Accept. Mention No action and Re-tag. "Filing by
problem is turned on practice by practice. If you want faxes to arrive this way, that's
Stream Inlet, a paid add-on."

**2:45–4:15, scene 3.** Open the Huddle. Walk the diabetes row: last A&P, accepted excerpt,
open education task. "Stream doesn't know whether she went. The task stays open until
someone closes it." Then the Timeline and its External chip, then Recap, labelled as
AI-generated. Include the excerpt in today's note.

**4:15–4:40, close.** "Your EHR keeps the record. Stream keeps the project: the plan, the
letters and what's still open, under each problem." Show the About-the-data card.

---

## About the data (footer card on both videos)

> Synthetic patient; no real patient data. Filing outside-record excerpts under problems is
> turned on practice by practice. Fax intake (Stream Inlet or Connect) is a paid add-on.
> Stream works alongside your EHR. It is not a complete or synchronised copy of the
> patient's record: it holds what you record and what you upload, and you copy notes into
> your EHR.

---

## Claims in the concept images that don't hold

- **"Labs: results and trends."** There's no lab results ingestion and no trend view. Lab
  values are text facts on an excerpt (from the brief/docs:
  `ai-scribe/docs/features/clinical-data-elements.md`, Draft).
- **Imaging and faxes as generic inputs.** Outside imaging reports are documents like any
  other (from the brief/docs: research notes A4). Fax needs the paid Inlet or Connect
  add-on (from reading the code: `api/src/services/billing/faxBilling.ts`). Show "uploaded
  documents", with the fax caveat.
- **"Outside record added (Early access: Inlet)."** Wrong label. Inlet is a paid add-on and
  isn't labelled early access in the product (from the brief/docs: research notes A4). The
  per-practice part is excerpt filing.
- **"Review status: Needs review" / "Reviewed".** The real labels are **Pending review** and
  accepted. Use **Pending review** and **Accept**.
- **"No ongoing synchronization required."** Say "There is no sync."
- **The unticked "copy or transfer the note" box.** Keep it. It's the most honest thing in
  the images. Label it "Copy the signed note into your EHR".
- **Nav "Patient, Huddle, Encounter, Timeline, Documents" (image C).** Not checked against
  the real nav. Use the real screens.
- **The images disagree with each other:** two different patients, semaglutide in one and
  metformin in the other. The storyboard uses one synthetic patient and shows no drug.
- **Don't show:** "New since last visit" (`huddle_new_since`), what_did_i_miss, plan item
  tracking, loop closure, large uploads, Form Filler, or the v2.19.0 inbox names. All of
  these are dark or not shipped (from the brief/docs: research notes A2, A8, B13;
  `docs/internal/release-plans.md`).
