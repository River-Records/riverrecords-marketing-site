# 03: Return-visit storyboard

**One synthetic patient, one problem carried through, three scenes.** Every frame carries a
"Synthetic patient" banner.

**Record from real screens.** The owner's concept images are invented mock-ups. Don't build
from them; see the list at the end. Flag settings for the demo practice are in the
recording notes below.

## The synthetic patient

**Test Patient A (synthetic), 62.** Problems:
- **Type 2 diabetes.** This is the one we follow.
- **Hypertension**, stable.
- **CKD stage 3a**, stable.

The clinical content is deliberately ordinary. No drug doses are shown.

## Recording notes

**Flags for the demo practice** (each is a per-practice row; from reading the code: `tasks_module` and
`plan_item_tracking` in `ai-scribe/db/seeds/master/seed_feature_flags.ts`; the rest in
`ai-scribe/db/migrations/master/`: `20260716000100_rename_flag_visit_zero_to_document_excerpts.ts`,
`20261113120100_seed_excerpt_sections_flag.ts`, `20261129120000_seed_huddle_new_since_flag.ts`,
`20261129120000_seed_follow_up_auto_close_flag.ts`, `20261005000200_seed_what_did_i_miss_flag.ts`):
- **On:** `document_excerpts` (excerpt filing) and `tasks_module` (task suggestions).
- **Off:** `plan_item_tracking` (it swaps Accept for Track), `excerpt_sections` (no Pending
  review / Accept), `huddle_new_since`, `follow_up_auto_close` and `what_did_i_miss`.

**Timing.** Upload the letter after visit 1's visit time. The letter's own date doesn't
matter. The excerpt leaves the Huddle 90 days after upload, or once the clinician signs a
later visit. So capture the Huddle at visit 2 *before* signing it. It stays in the
Timeline and the document view. (From reading the code:
`api/src/services/db/documentExcerpts.ts` L502, L521–556, L566–578, L596–618.)

**Tasks on the Huddle.** A task attaches to a Huddle row by problem title, and only if it
is due within 90 days. Give the education referral a due date inside that window, and
keep the problem title identical. (From reading the code:
`api/src/services/patientContext/views/huddleView.ts` L22, L688–720.)

**Upload step.** To show Confirm, have a front-desk account upload in a demo practice with
two or more providers: an admin then confirms the patient (pre-filled) before the document
reaches the clinician. A provider's own upload with a patient selected, or an upload with a
patient selected in a one-provider practice, skips Confirm. An upload with no patient
selected always waits for an admin. (From reading the code:
`api/src/functions/storage/documentUpload.ts` L1195–1203.)

**Labels.** Document page labels change around 16 Dec (v2.19.0). Don't caption either
version of the document-page labels.

---

## Scene 1: First visit

**What's on screen:** the encounter. The note appears as a card per problem (from reading
the code: `frontend/src/components/shared/CardGallery/`).

**Diabetes A&P (synthetic):**
> **Type 2 diabetes.** A1c 8.1%, up from 7.4%. Discussed options; she prefers to work on
> diet and activity before adding a medication. Recheck A1c in 3 months. Refer to diabetes
> education.

**AI Suggestions (2):** "Recheck A1c, 3 months" and "Diabetes education referral", drawn
from the note and the transcript. The clinician accepts both with the save icon. (Edit changes
the wording first; delete is No action.) Until accepted, they aren't tasks. (From reading the code:
`frontend/src/components/pages/Encounter/TaskSuggestions.vue` L96–117;
`api/src/functions/llm/promptLLMTaskSuggestions.ts` L26–27. Needs `tasks_module`:
`Encounter.vue` L434.)

**Sign-off:** the clinician signs with **Attest and Copy** and pastes the note into the EHR
(from reading the code: `frontend/src/components/pages/Encounter/AttestEncounterModal.vue`
L29). On-screen caption: "You paste it into your EHR. There is no sync."

| Automatic | Clinician acts |
|---|---|
| Transcript; note card per problem; AI Suggestions | Records; reviews the note; accepts tasks; Attest and Copy; pastes into EHR |

## Scene 2: Between visits, an outside letter arrives

**Action:** a front-desk account uploads a diabetic eye exam report (synthetic
ophthalmology clinic) and an admin confirms the patient.

**On screen:** an excerpt arrives under **Type 2 diabetes** with:
- **Source line on the card:** "From [synthetic ophthalmologist] · [synthetic eye clinic] ·
  [date]", with no document name (from reading the code:
  `frontend/src/components/ClinicalReadiness/ExcerptRowCard.vue` L126–130;
  `frontend/src/utils/excerptFormatting.js` L37–60). The "Per …" form appears only when the
  excerpt is included in the note (`Encounter.vue` L3892).
- **Facts:** "No diabetic retinopathy. Repeat dilated exam in 12 months." (Status / Data /
  Mgmt / Next sections: from reading the code, `excerptFormatting.js` L79). This is
  Stream's model-written summary of the letter, not a quotation. Never caption or narrate
  it as "verbatim", "exact quotes" or "word for word". The original wording is what
  **View source** highlights.
- **Status:** a **Pending review** chip (from reading the code: `ExcerptRowCard.vue`
  L11–18)

The clinician taps **View source**. The PDF opens with the sentence highlighted (from
reading the code: `frontend/src/components/shared/DocumentReviewPanel.vue` L181; highlight
from the brief/docs: `frontend/src/CHANGELOG.md` L220). Before recording, check the demo letter's excerpt has a page location: one without shows the PDF with no highlight (`DocumentReviewPanel.vue` L1643). Then they tap **Accept**. They could
have chosen **No action** or **Re-tag** instead (from reading the code:
`DocumentReviewPanel.vue` L198, L206). Accept and No action are final; Re-tag is available
only while the excerpt is pending (from reading the code: `DocumentReviewPanel.vue`
L184–206).

**Caption:** "Each excerpt waits for you. View source shows the original page."

| Automatic | Clinician acts |
|---|---|
| Reads the document; files the excerpt under diabetes; attaches the source line | Front desk uploads; an admin confirms the patient; clinician View source, Accept |

Not shown: fax. Fax intake is Stream Inlet or Connect, a paid add-on. Upload avoids the fax
add-on.

## Scene 3: The return visit

**Huddle** (from reading the code: tabs Active Now / Falling Off / HCC Due / Review
Required, `frontend/src/components/ClinicalReadiness/ClinicalReadinessView.vue` L22–32). The Type 2 diabetes row shows:
- the last A&P, from visit 1
- the accepted eye-exam excerpt, with its source line
- the open task "Diabetes education referral" (due within 90 days, so it shows). Stream
  doesn't know whether she went; it stays open until someone marks it.

Before the excerpt was accepted, it showed on this row with a dashed border and the
**Pending review** chip (from reading the code: `ExcerptRowCard.vue` L11–18;
`ClinicalReadinessView.vue` L714–722). One cut can show this.

**Timeline** for Type 2 diabetes: visit 1 A&P, then the eye exam excerpt, dated, with the
**External** chip (from reading the code: `ExcerptRowCard.vue` L16, timeline variant).

**Recap:** the clinician opens Recap and Stream generates a short summary of the problem
then. Label it AI-generated on screen. (From reading the code:
`frontend/src/components/shared/CardGallery/RailCardGallery.vue` L105, L723–737; Pro only,
`api/src/services/auth/endpointPermissions.ts` L30.)

**In today's note:** the clinician can pull the excerpt in with **↪ Include in note** (from
reading the code: `ExcerptRowCard.vue` L25–27). The visit's problem rail shows only accepted
or re-tagged excerpts (from reading the code: `Encounter.vue` L5940).

| Automatic | Clinician acts |
|---|---|
| Huddle row and Timeline assembled | Opens the patient; opens Recap; decides; marks the education task done when it is |

---

## The short overview (60–90 seconds)

| # | Shot | On-screen caption | Secs |
|---|---|---|---|
| 1 | Banner, then patient header | "Synthetic patient. Real screens." | 5 |
| 2 | Visit 1 recording, then note cards appear | "Record the visit. The note is written by problem." | 12 |
| 3 | Diabetes A&P card, zoom on the decision line | "The decision and why, under the problem." | 8 |
| 4 | AI Suggestions, save icon to accept | "Follow-ups are suggested. You keep the ones you want." | 8 |
| 5 | Attest and Copy, paste into a generic EHR field | "You copy it into your EHR. There is no sync." | 8 |
| 6 | Upload, an admin confirms the patient, excerpt with Pending review | "An outside letter is filed under diabetes and waits for you." | 10 |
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
Show AI Suggestions; accept two. "These aren't tasks until you accept them." Then Attest
and Copy, and the paste into the EHR. "This is the step you do every visit. Stream doesn't
connect to your EHR."

**1:30–2:45, scene 2.** Upload the eye exam report; an admin confirms the patient. Show the excerpt under diabetes, the
source line, and the Pending review chip. Then View source and the highlighted sentence.
"You check it against the page." Then Accept. Mention No action and Re-tag, and that
Accept is final. "The excerpt is Stream's summary; the highlighted page is the original. If
you want faxes to arrive this way, that's Stream Inlet or Connect, a paid add-on."

**2:45–4:15, scene 3.** Open the Huddle. Walk the diabetes row: last A&P, accepted excerpt,
open education task. "Stream doesn't know whether she went. The task stays open until
someone closes it." Then the Timeline and its External chip. Open Recap; it's generated
when you open it, labelled as AI-generated. Include the excerpt in today's note.

**4:15–4:40, close.** "Your EHR keeps the record. Stream keeps the project: the plan, the
letters and what's still open, under each problem." Show the About-the-data card.

---

## About the data (footer card on both videos)

> Synthetic patient; no real patient data. Outside-record excerpts are Stream's summaries,
> each linked to the document it came from. Fax intake (Stream Inlet or Connect) is a paid add-on.
> Stream works alongside your EHR. It is not a complete or synchronised copy of the
> patient's record: it holds what you record and what you upload, and you copy notes into
> your EHR.

---

## Claims in the concept images that don't hold

- **"Labs: results and trends."** There's no lab results ingestion and no trend view. Lab
  values are text facts on an excerpt (from the brief/docs:
  `ai-scribe/docs/features/clinical-data-elements.md`, Draft).
- **Imaging and faxes as generic inputs.** Outside imaging reports are documents like any
  other (not checked). Fax needs the paid Inlet or Connect
  add-on (from reading the code: `api/src/services/billing/faxBilling.ts`). Show "uploaded
  documents", with the fax caveat.
- **"Outside record added (Early access: Inlet)."** Wrong label. Inlet is a paid add-on and
  isn't labelled early access in the product (not checked in the UI; billing treats it as
  a product: `api/src/services/billing/faxBilling.ts` FAX_PRODUCT_NAMES). Excerpt filing
  isn't early access either: on for all clients (owner's statement, 5 Dec 2026; not checked against production).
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
  these are dark or not shipped (from reading the code:
  `db/seeds/master/seed_feature_flags.ts`, `plan_item_tracking` at L151–155; from the
  brief/docs: `docs/internal/release-plans.md` for v2.19.0).
