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

**Copy:** Today's plan, the specialist letter that came in last month, and the follow-up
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
| Visit | Transcribes; writes the note as a card per problem (from reading the code: research notes A3) | Record, review the note, sign with **Attest and Copy**, paste it into your EHR (from reading the code: `frontend/src/components/pages/Encounter/AttestEncounterModal.vue` L29) |
| Follow-ups | Proposes **Suggested Tasks** from the plan (from reading the code: `frontend/src/components/shared/SuggestedTasks.vue`) | Accept the ones you want; they aren't tasks until you do |
| Outside records | Reads the upload and files excerpts under problems, each marked **Pending review** (from reading the code: `frontend/src/components/ClinicalReadiness/ExcerptRowCard.vue`). Turned on practice by practice | **Accept**, **No action** or **Re-tag** each one |
| Next visit | Huddle, Timeline and Recap are ready (from reading the code: research notes A8) | Open the patient |

### How Stream sits beside your EHR

Rebuilt from the owner's concept image A, with the claims made true.

| Stream does | You do | Your EHR does |
|---|---|---|
| Writes the note by problem | Review the note and the excerpts | Stays the official record |
| Files outside-record excerpts under problems, waiting for you (turned on practice by practice) | Accept what belongs | Orders, prescribing, billing, as now |
| Keeps each problem's plan, letters and open follow-ups over time | **Copy the signed note into your EHR** (every visit) | |

Line under the strip: **There is no sync.** Stream doesn't connect to your EHR or write
into it. You copy the note in.

(No integration or write-back: from reading the code, research notes A1 and A5;
`src/config/faqs.ts:110`.)

### Four questions before you start

**What do I set up?**
Add your patients by hand, or upload a CSV of name and date of birth (from reading the code:
`BulkUploadPatients.vue` L4–8). Before your first recording there's a short settings
walkthrough (from the brief/docs: `ai-scribe/docs/features/first-run-activation.md`,
Draft, which describes a 7-step wizard).

*Flag:* the current homepage says "Set up in under three minutes" (`index.astro:728`).
Nothing sources that. Drop it unless someone times it.

**Can I use the records I already have?**
Yes. Upload PDFs (from the brief/docs: `ai-scribe/docs/features/multi-document-upload.md`,
Shipped). Stream summarises each one. Filing excerpts under problems is turned on practice
by practice. Each excerpt waits for you to **Accept** it (from reading the code:
`api/src/services/db/documentExcerpts.ts` L18). Incoming fax is Stream Inlet, a paid
add-on (from reading the code: `api/src/services/billing/faxBilling.ts`).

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

**Below the price:** the compact packaging table from 01: included / paid add-on / turned
on practice by practice / not yet.

**What Stream doesn't do (limits box):**
- No write-back to any EHR, and no sync. You copy the note in.
- Not a complete copy of the patient's record. It holds what you record and what you
  upload.
- Fax intake (Inlet or Connect) is a paid, metered add-on.
- No SOC 2.
- Every outside-record excerpt and every suggested task waits for you.

## 6. Final CTA: copy

**Headline:** Try it on your next visit.

**Copy:** 30 days free, no credit card. Or book 20 minutes and we'll walk through a
return visit with you. ("20 minutes" not checked against the `/book-demo/` Calendly
event; use the real length.)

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
| FAQ, five items (:711) | Keep three; cut the "standalone" line at `faqs.ts:43` | *Owner's call* |

## Owner's calls in this outline

1. Lead with the return-visit short instead of the Huddle demo. Changes what the page shows
   first.
2. Cut or move the "standalone documentation layer" FAQ line.
3. Put a limits box on the homepage. Today limits live on `/faq/`, `/pricing/` and the
   comparison pages.
4. Drop the revenue section from the homepage.
