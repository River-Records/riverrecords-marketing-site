# 02: Homepage outline

The brief's order: recognisable problem → visible product benefit → actual workflow →
credible evidence → pricing and limitations → primary CTA. Six sections, down from 13.

Each section is tagged **copy** (ours to write) or **owner's call** (it changes the
positioning). Prices come from `src/config/pricing.ts` and are never hardcoded. Rules that
apply throughout: "works alongside any EHR", never positioned against the EHR, no
"narrative".

**Primary CTA everywhere:** start the trial, `https://stream.riverrecords.ai/onboard/stream-pro`.
**Secondary:** `/book-demo/`.

---

## 1. The problem (hero): copy

**Purpose:** the visitor recognises their own morning.

**Headline (keep):** Stop carrying every patient in your head.

**Copy:** You open a chart you last saw in spring and re-read three notes to find what you
decided about her kidneys. Stream files every visit's plan under the problem it belongs
to, so the last decision is there when you open the patient. It works alongside your EHR.

**Asset:** a still of the Huddle row from the return-visit demo (03, scene 3). Not the
animated demo.

## 2. The benefit: what the next visit looks like: copy

**Purpose:** show the payoff before explaining anything.

**Headline (keep the thesis):** Your EHR keeps the record. Stream keeps the project.

**Copy:** Today's plan, the specialist letter you uploaded last month, and the follow-up
still open, all under the problem, each with its source. You'd otherwise keep this by hand
in your notes. Plenty of good clinicians do.

**Asset:** the 60–90 second return-visit short (03). It replaces the Huddle demo as the
first thing that moves on the page.

## 3. The workflow: who does what: copy

**Purpose:** answer the "second chart" objection by showing every step. Each step names who
acts.

**Headline:** What happens, step by step

| Step | Stream does | You do |
|---|---|---|
| Set up | | Add patients by hand or from a CSV of name and date of birth (from reading the code: `ai-scribe/frontend/src/components/pages/Patients/BulkUploadPatients.vue` L4–8) |
| Visit | Transcribes; writes the note as a card per problem (from reading the code: `frontend/src/components/shared/CardGallery/`) | Record, review the note, sign with **Attest and Copy**, paste it into your EHR (from reading the code: `frontend/src/components/pages/Encounter/AttestEncounterModal.vue` L29) |
| Follow-ups | Proposes **AI Suggestions** from the note and transcript (from reading the code: `frontend/src/components/pages/Encounter/TaskSuggestions.vue` L96–117; `api/src/functions/llm/promptLLMTaskSuggestions.ts` L26–27). On for every practice (owner's statement, 5 Dec 2026; not checked against production; the code default for `tasks_module` is off: `db/seeds/master/seed_feature_flags.ts` L24–28) | Accept the ones you want; they aren't tasks until you do |
| Outside records | Reads the upload and files excerpts under problems, each marked **Pending review** (from reading the code: `frontend/src/components/ClinicalReadiness/ExcerptRowCard.vue` L11–18). On for every practice (owner's statement, 5 Dec 2026; not checked against production; the brief's status reads off: `docs/features/document_excerpts.md` L3) | **Accept**, **No action** or **Re-tag** each one |
| Next visit | Huddle and Timeline are ready (from reading the code: `frontend/src/components/ClinicalReadiness/ClinicalReadinessView.vue` L22–32) | Open the patient; open Recap, which is generated when you open it (from reading the code: `frontend/src/components/shared/CardGallery/RailCardGallery.vue` L105, L723–737) |

### How Stream sits beside your EHR

Rebuilt from the owner's concept image A, with the claims made true.

| Stream does | You do | Your EHR does |
|---|---|---|
| Writes the note by problem | Review the note and the excerpts | Stays the official record |
| Files outside-record excerpts under problems, waiting for you | Accept what belongs | Orders, prescribing, billing, as now |
| Keeps each problem's plan, letters and open follow-ups over time | **Copy the signed note into your EHR** (every visit) | |

Line under the strip: **There is no sync.** Stream doesn't connect to your EHR or write
into it. You copy the note in.

(No integration or write-back: `src/config/faqs.ts:110`; from the brief/docs:
`ai-scribe/docs/features/ehr_roadmap.md` L92–102.)

### Four questions before you start

**What do I set up?**
Add your patients by hand, or upload a CSV of name and date of birth (from reading the code:
`BulkUploadPatients.vue` L4–8). Before your first recording, a seven-step settings
walkthrough: note type, shape, length, history fields, default visit type (from reading the
code: `frontend/src/components/pages/Settings/Setup.vue` L5–11).

**Decided (owner, 5 Dec 2026, decision 86):** "Set up in under three minutes"
(`index.astro:728`) comes off the homepage. No setup time appears in this outline. The
FAQ's "Minutes… record your next visit" (`src/config/faqs.ts:38`) is unsourced for the same
reason: drop it with the homepage line unless someone times it.

**Can I use the records I already have?**
Yes. Upload PDFs (from the brief/docs: `ai-scribe/frontend/src/CHANGELOG.md`
v2.13.0 L223, "Upload multiple documents at once"). Stream summarises each one and files
excerpts under problems (on for every practice: owner's statement, 5 Dec 2026; not checked against production). Each excerpt is
Stream's summary of a passage, not a quotation; **View source** shows the original page.
Each excerpt waits for you to **Accept** it (from reading the code:
`api/src/services/db/documentExcerpts.ts` L18). Incoming fax is Stream Inlet or Connect, a
paid add-on (from reading the code: `api/src/services/billing/faxBilling.ts`).

**What do I do during a visit?**
Record. Stream writes the note by problem. You review it, sign with **Attest and Copy**, and
paste it into your EHR (from reading the code: `AttestEncounterModal.vue` L29).

**When does it become useful?**
After the first visit you have a note organised by problem. The return-visit view fills in
as visits and records accumulate. The payoff starts at the second visit, or at the first
outside record you upload and accept. (Inference from the workflow above; not checked
against usage data.)

## 4. Evidence: copy

**Purpose:** proof a visitor can check, not more of us describing us.

**Headline:** See it for yourself

**Contents:**
- The three existing walkthroughs (`src/config/videos.ts`): scribe, Huddle, intake.
- The existing published testimonials, unchanged. No new figures unless documented and
  qualified.
- One line linking to `/research/` (the published note-duplication work) and to the
  interviews on `/about/`.

## 5. Pricing and limits: copy, once the packaging table is confirmed (01, point 4)

**Purpose:** the real number and the real noes, in one place.

**Headline (keep):** One flat rate. No per-note fees. No usage caps.

**Copy:** $149 per month, or $99 per month billed annually. 30-day trial, no credit card.
BAA on every plan, including trials.

**Below the price:** the compact packaging table from 01: included / paid add-on / not yet.

**What Stream doesn't do (limits box):**
- No write-back to any EHR, and no sync. You copy the note in.
- Not a complete copy of the patient's record. It holds what you record and what you
  upload.
- Fax intake (Inlet or Connect) is a paid, metered add-on.
- No SOC 2.
- Every outside-record excerpt and every AI task suggestion waits for you.

## 6. Final CTA: copy

**Headline:** Try it on your next visit.

**Copy:** 30 days free, no credit card. Or book 20 minutes and we'll walk through a
return visit with you. ("20 minutes": `src/pages/book-demo/index.astro:6`, `:82`.)

---

## What moves off the homepage

| Section now (`index.astro`) | Goes to | Why |
|---|---|---|
| "How Stream works" tour, four demos (:470) | `/product-overview/`, or one expandable section | The return-visit short does this job in one asset |
| Tour lede "architecturally blocked" (:471) | Cut | A claim we can't support (01, point 5) |
| Founder quote (:559) | `/about/` | Philosophy |
| "Also in every subscription" (:575) | Replaced by the packaging table | Lists two metered items and "automatic tasks" as included |
| Research (:610) | `/research/`, one line in Evidence | Architecture and philosophy |
| Revenue, incl. "fewer denials" (:621) | `/tools/undercoding-calculator/` | Different audience; claim to cut |
| Logo strip, specialties (off) | Leave off | |
| FAQ, five items (:711) | Keep three; cut the "standalone" line at `faqs.ts:43` | Decided: cut (owner, 5 Dec 2026, decision 85) |
| "Set up in under three minutes" (:728) | Cut | Decided (owner, 5 Dec 2026, decision 86); unsourced |

## Owner's calls in this outline

1. Lead with the return-visit short instead of the Huddle demo. Changes what the page shows
   first.
2. ~~Cut or move the "standalone documentation layer" FAQ line.~~ **Decided: cut**
   (owner, 5 Dec 2026, decision 85).
3. Put a limits box on the homepage. Today limits live on `/faq/`, `/pricing/` and the
   comparison pages.
4. Drop the revenue section from the homepage.

**Settled 5 Dec 2026 (decisions 83–86):** "works alongside your EHR" stays on the homepage
(86); "Set up in under three minutes" comes off (86); the "standalone documentation layer"
FAQ line is cut (85); excerpt filing (83) and AI task suggestions (84) are described as
included, on the owner's word.
