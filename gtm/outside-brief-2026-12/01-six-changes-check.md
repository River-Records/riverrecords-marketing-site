# 01: The six changes, checked against the live site

Site lines are from marketing site `main` at 199e9aa. Product facts are from ai-scribe
`main` at 37572e1. Every product claim is graded inline.

---

## 1. The "second chart" objection: **partly holds**

**What the site says now**
- Hero, `src/pages/index.astro:374`: "It works alongside your EHR."
- Trust row, `index.astro:382`: "Pastes into any EHR".
- Thesis small print, `index.astro:433`: "doesn't replace your EHR or integrate with it.
  The note pastes in".
- Only one page admits what that costs. `/longitudinal-patient-tracking/` :174–176 says
  "the note lives in two places… If write-back is a requirement, Stream is the wrong
  choice today."

**Where it holds:** we say "alongside" early. The gaps are three:
- **Setup.** Nothing anywhere says how patients get into Stream.
- **Day-one history.** Nothing says what happens to the records a practice already has.
- **The copy step.** It appears as a feature ("pastes into any EHR"), not as something the
  clinician does at every visit.

The value is framed in months ("Six months in…", `src/config/faqs.ts:62`) and never in
first-week terms.

**Two lines contradict the posture**
- Homepage FAQ, `faqs.ts:43`: "Some clinicians use Stream as their standalone documentation
  layer instead." That reads as "replace your EHR", which is the opposite of the thesis.
- `src/content/features/integrations.md:21–25`: "deeper EHR options vary by vendor" and "Can
  I integrate later? Yes. Start lightweight and deepen integration as you grow." There is
  no integration to deepen. No EHR creates patients in Stream: Redox was never live and
  its entry points were retired (from the brief/docs: `ai-scribe/docs/features/ehr_roadmap.md`
  track 5). Elation write-back is a Draft brief (from the brief/docs:
  `ai-scribe/docs/features/elation-note-writeback.md`).

**What would change**
- **Homepage:** add the workflow strip and the four adoption questions (see 02). Make the
  copy step an explicit clinician action.
- **`faqs.ts:43`:** cut the "standalone" sentence. **Decided: cut** (owner, 5 Dec 2026,
  decision 85).
- **`integrations.md`:** rewrite both FAQ answers. Suggested: "Nothing to install. Stream
  runs in the browser beside your EHR. There is no integration today: you copy the signed
  note into your EHR."
- The true workflow, for reference:
  - Patients go in by hand or from a CSV of name and date of birth (from reading the code:
    `ai-scribe/frontend/src/components/pages/Patients/BulkUploadPatients.vue` L4–8).
  - Notes leave Stream by **Attest and Copy** (from reading the code:
    `frontend/src/components/pages/Encounter/AttestEncounterModal.vue` L29).
  - Nothing goes to the EHR automatically: no write-back (`src/config/faqs.ts:110`; from
    the brief/docs: `ai-scribe/docs/features/ehr_roadmap.md` L92–102).

## 2. Show the return visit: **holds**

**What the site says now:** three Loom walkthroughs (intake 3:35, scribe 3:09, huddle 4:19,
`src/config/videos.ts`) and five Vue demos in `src/components/demos/`. Each shows one
screen. None follows a patient from one visit to the next.

**Specific problems**
- The demo dates disagree with each other: the Huddle shows a last A&P of 4/15/2026, and
  the intake document is dated 3/15/24.
- No demo shows review status (pending or accepted). The `/intake/` mock at :942 says
  "Awaiting confirmation", which is not a label in the product.
- The Recap panel isn't labelled as AI. The surrounding copy says "AI-generated" at
  `index.astro:528`.

**What would change:** record one return-visit demo from real screens with a synthetic
patient. See 03. It replaces the hero demo, or sits directly under it.

## 3. Simplify the homepage: **holds**

**What the site says now:** the homepage has 13 sections (`index.astro`). Limitations get
one pointer, at :712. Of the four adoption questions, only setup is answered, at :728
("Set up in under three minutes."), and that line is unverified (**decided: it comes
off**, owner, 5 Dec 2026, decision 86), as is the FAQ's
"Minutes… record your next visit" (`src/config/faqs.ts:38`). Signup today runs a
seven-step settings walkthrough before the first recording: note type, shape, length,
history fields, default visit type (from reading the code:
`ai-scribe/frontend/src/components/pages/Settings/Setup.vue` L5–11).

**What would change:** see 02. Six sections in the brief's order. Founder quote, research
and revenue move to their own pages.

## 4. Clarify packaging: **holds**

**What the site says now**
- `index.astro:575–581`, "Also in every subscription", lists "External records summarized
  & filed", "Referrals & fax on your letterhead" and "Automatic tasks".
- `/pricing/` :207, "The one thing that costs extra", names Inlet only. Connect appears
  on `/pricing/` once, at :229, as a Lite exclusion, and is never priced there.
- `/intake/` (:21 "Now on Stream Pro", :25 plan "Stream Pro.") reads as if Inlet were
  included.

**Three different things are being blurred**
- **Filing from uploads.** Upload a PDF and Stream files excerpts under problems. This is
  Pro, behind `document_excerpts` (from reading the code:
  `db/migrations/master/20260716000100_rename_flag_visit_zero_to_document_excerpts.ts`).
  On for every practice (owner's statement, 5 Dec 2026; not checked against production). The brief's status still reads
  `tenant_list`, off (`docs/features/document_excerpts.md` L3); the brief is out of date or
  production differs.
- **Inlet and Connect fax.** These are paid, metered add-ons with their own subscription
  and a page meter, Pro only (from reading the code:
  `api/src/services/billing/faxBilling.ts` L427). Inlet is $89/$199/$349 plus a $299
  setup fee and $0.14 per page over. Connect is $59/$119/$199, no setup fee, $0.08 per
  page over (`src/config/pricing.ts`).
- **Tasks.** AI task suggestions from the note wait for you to accept them (from reading
  the code: `frontend/src/components/pages/Encounter/TaskSuggestions.vue` L96–117). They
  need `tasks_module`, a flag that is global by default with per-practice overrides, off
  by default in the code (from reading
  the code: `db/seeds/master/seed_feature_flags.ts` L24–28) and on for every practice
  (owner's statement, 5 Dec 2026; not checked against production). "Automatic tasks" overstates it for
  tasks from the note. Rule-made tasks can be automatic where `task_rules` is on (from
  reading the code: `api/src/services/clinical-tasks/taskRulesGate.ts`).

**Smaller mismatches**
- "per clinician" vs "per user" (`pricing.ts` cardPeriod).
- "HCC support" (`index.astro:581`) vs "HCC coming soon!" elsewhere. The Huddle does have
  an HCC Due tab (from reading the code:
  `frontend/src/components/ClinicalReadiness/ClinicalReadinessView.vue` L22–32). Vera to
  confirm which line is true for coding support.
- `/for/primary-care` :222 "every loop is tracked" vs :223 "Coming soon: referral loop
  tracking".
- `administrative-automation.md` says "FMLA forms… automatically". Form Filler is dark.
- **"Early access" on live pages, after decisions 83–84.** `/connect/` (`index.astro:30`,
  `:31`, `:37`, `:92`) and `/intake/` (`intake.astro:72`, `:76`, `:92`, `:968`, `:1209`)
  still say excerpts, document medications and proposed tasks are early access, turned on
  practice by practice. The owner says excerpts and task suggestions are on for all
  clients; owner to confirm document medications are covered by decision 83 before those
  lines change. They change in the same site PR as the packaging table, not in this
  planning PR.
- **"Verbatim" wording on live pages.** `src/content/features/record-ingestion.md:54`
  ("checked against a verbatim span of the source") and the post
  `filed-isnt-the-same-as-read.md:49` describe excerpt facts as extracted and grounded in a
  verbatim span. Morgan's reading of the code (5 Dec 2026): excerpts are model-written and
  smoothed, not word-for-word quotes. Settled by Vera (6 Dec 2026): neither live claim is
  true. Facts are model-extracted, then rewritten by a second model that doesn't see the
  document (`api/src/services/visit-zero/factSmoothing.ts` L9–36); the rewritten text is
  what's shown (`orchestrator.ts` L955–957). The check on each fact only asks whether its
  numbers and longer words appear somewhere in the document; the code says it is not a
  containment check and does not see "no" or "not" (`verbatimCheck.ts` L232–252). Both
  pages also say "extracted, not written" / "not composed", which the rewrite pass makes
  untrue. Suggested replacement for both: "Stream pulls the facts out of the document and
  files them by problem, in its own tidied wording. A fact whose numbers or key words don't
  appear in the document is dropped. That catches invented content, not every misreading,
  which is why each excerpt waits for you to accept it against the highlighted source."
  These live pages change in a site PR, not this one.

**What would change:** one packaging table as the single source, in the style of
`pricing.ts`, e.g. `src/config/packaging.ts`. The homepage strip, `/pricing/`,
`/features/` and `/intake/` all read from it.

| Included in Pro | Paid add-on | Not yet |
|---|---|---|
| Scribe, note by problem | Inlet: fax on a River number, metered, Pro only | Write-back to any EHR |
| Huddle, Timeline, Recap | Connect: fax on your Spruce number, metered, Pro only | Form Filler |
| Uploading documents | Extra staff seats, $25/month | Plan item tracking (early access) |
| Filing outside-record excerpts under problems (you accept each) | | Lab results or trends |
| AI task suggestions (you accept) | | |

The "turned on practice by practice" column is gone: the owner says both of its items are
on for all clients (5 Dec 2026, decisions 83 and 84).

Sources:
- Huddle, Timeline and Recap are Pro, not Lite (site: `src/pages/pricing/index.astro:229`;
  not checked in code beyond Recap).
- Recap is Pro only (from reading the code: `api/src/services/auth/endpointPermissions.ts`
  L30).
- Uploading documents is in Pro (from the brief/docs:
  `ai-scribe/frontend/src/CHANGELOG.md` v2.13.0 L223, "Upload multiple documents at once").
- AI task suggestions: `tasks_module`, off by default in the code
  (`db/seeds/master/seed_feature_flags.ts` L24–28); on for all clients
  (owner's statement, 5 Dec 2026; not checked against production), so "Included in Pro".
- Excerpt filing: on for all clients (owner's statement, 5 Dec 2026; not checked against production), so "Included in Pro".
- Staff seats (`pricing.ts:41`).
- Plan item tracking is off (from reading the code: `db/seeds/master/seed_feature_flags.ts`
  L151–155).
- No lab results (from the brief/docs: `ai-scribe/docs/features/clinical-data-elements.md`,
  Draft).

*Positioning or copy:* copy, once the owner confirms the table.

## 5. Specific, supportable claims: **holds** (for Lane)

*For Lane: regulatory review, not legal advice.* These are the strongest lines, highest
traffic first.

| Where | Says | Suggested |
|---|---|---|
| `index.astro:471` | "every other AI scribe is architecturally blocked from building" | "Because the note is filed by problem, the next visit can start from the last decision." |
| `index.astro:622` | "fewer denials" | Cut, or: "documentation that shows the complexity of the visit" |
| `index.astro:453` | "Filed under diabetes, linked to the page it came from." | Add: "Waits for you to accept it." |
| `comparison/freedai` meta :14 | "the only AI scribe that outputs Assessment & Plan per medical problem" | "Writes the Assessment & Plan per medical problem" |
| `comparison/freedai` :1064 | "things other scribes architecturally can't" | Name the specific capability, drop "can't" |
| `/for/primary-care` :15, :222, :246 | "nothing falls through the cracks", "every loop is tracked", "extracted from every note automatically" | "Stream suggests follow-ups from the note; you keep the ones you want." |
| `/for/primary-care` :245, `/for/snf` :246 | "complete, structured note" | "a structured note, by problem, for you to review" |
| `/for/snf` :248 | "Accurate coding" | "Coding suggestions you review" |
| `/for/pediatrics` :308 | "does the thing no scribe does" | Say the thing |
| `/for/complex-chronic` :323 | "Nothing falls through a long interval." | "The last decision is there after a long interval." |
| ProofStrip on `/for/*`, `for/dpc:28`, `for/pediatrics:70`, `/security/` :52 | "HIPAA Compliant", "fully HIPAA compliant" | "BAA on every plan, including trials" (PR 151 already drops it from `/security/`) |
| `product-overview` :107 | "Every extracted fact links back to its source page. Nothing enters the chart without clinician review." | "Each excerpt links to the page it came from and waits for you to accept it." |
| `/intake/` :1045, :1182, :97 | "verified against the source", "What we do so you don't have to check", "Facts that can't be grounded… are dropped" | Say what the clinician checks. The last line is supported (from the brief/docs: `frontend/src/CHANGELOG.md` v2.13.2 L199; from reading the code: `api/src/services/visit-zero/cardAssembly.ts` L197–204); keep it, but don't let it imply the clinician needn't check |
| `/intake/` :772 | "reads and summarizes every fax and upload" | "reads and summarizes the faxes and uploads it receives" |
| `features/huddle` :267, `videos.ts:78` | "Nothing is lost." | Cut |
| `task-management.md` | "never lose track", "Automatically identifies actionable follow-ups" | "Suggests follow-ups from the note; you accept them." |
| `security-privacy.md` | "Retention policies are configurable per organization", "HIPAA-minded" | Cut until sourced (not checked) |
| Blog, 2024–25 posts | "eliminates the need for manual note-taking", "Stream ensures" | Separate sweep; low traffic |

The rule behind each row: describe what the clinician sees on screen, and say what they
must check. Customer results only where they're documented and qualified.

## 6. Consolidate trust: **holds**

**What the site says now:** trust content is spread across eight places: `/security/`,
`/privacy-policy/`, `/baa/`, `/features/security-privacy/`, the security FAQs,
product-overview, the `/for/*` FAQs and `/terms-of-service/`. They disagree on:
- **Audio.** "Stored" (`/security/` :46, privacy :83) vs PR 144: "not saved on our
  servers".
- **Training.** "Never train" (`/security/`, `faqs.ts`) vs privacy :111 "refine our
  algorithms".
- **Retention.** "Until deleted" vs "configurable" vs Lite's literal 48 hours.
- **Data location.** "US and Canada" vs "region-appropriate".

The privacy policy also describes a consumer app (effective April 2024).

**Work already in flight. Don't duplicate it.**
- **PR 151** (draft, owner approval, decision 51): rewrites the privacy policy to match
  Stream. Audio held only in memory, BA role, deletion by email, never trains, analytics
  disclosed, "fully HIPAA compliant" removed from `/security/`. Target merge 8 Dec.
- **PR 143:** v2.18.0 alignment. `store:false`, recorded audio opted out of the
  transcription service's model-improvement program, provider-only recording.
- **PR 144:** audio not saved on our servers. Conflicts with PR 88.
- **PR 88** (unmerged): `/your-data/`.

**Proposal:** one trust page, `/your-data/` (or `/security/` if PR 88 is dropped). It holds
one table, and every other page links to it rather than restating it. Status comes from
the PRs and code cited in each row; rows marked "(from the brief/docs)" were not checked
against code for this draft.

| Topic | Status | Source |
|---|---|---|
| BAA, every plan incl. trials | Implemented | `/security/` :52 (from the brief/docs) |
| SOC 2 | Not held; say so | `faqs.ts` limits (from the brief/docs) |
| Audio | Not saved on our servers | PR 144 (from the brief/docs) |
| Model provider stores requests | No (`store:false`) | PR 143 (from the brief/docs) |
| Model provider use beyond `store:false` (training, retention at provider) | Not stated | gap |
| Transcription provider's model improvement | Recorded audio is opted out of the transcription service's model-improvement program (set on every transcription request, not a user opt-out) | `api/src/functions/speech/deepgram.ts` L54 (from reading the code); `frontend/src/CHANGELOG.md` v2.18.0 L12 |
| Who can record | Providers only, since v2.18.0 | `frontend/src/CHANGELOG.md` v2.18.0 L13 (from the brief/docs) |
| Other access controls (roles, audit log) | Not stated | gap (not checked) |
| Training on patient data | Never | PR 151 (from the brief/docs) |
| Retention, Pro | Until deleted | PR 151 (from the brief/docs) |
| Retention, Lite | Visit rows deleted at 48–72h by a nightly sweep; documents, provider copies and backups not covered. **See below** | `api/src/functions/db/encounters.ts` L1356–1359, `api/src/functions/cron.ts` L60–65 (from reading the code) |
| Deletion | By email request | PR 151 (from the brief/docs) |
| Export | Not stated | gap |
| Subprocessors list | Not stated | gap |
| Data location | Conflicting today | gap (not checked) |
| Certifications | None claimed beyond BAA | PR 151 (from the brief/docs) |

**What PR 151 doesn't cover:** a subprocessors list, export, model-provider data use beyond
`store:false`, and access controls beyond provider-only recording. Those are the four rows
to source before the page ships.

**Flag for Vera / engineering: Lite 48 hours.** Main deletes Lite visit rows at 48–72h via
a nightly sweep (#1705; from reading the code: `ai-scribe/api/src/functions/db/encounters.ts`
L1356–1359, `api/src/functions/cron.ts` L60–65), not yet confirmed in production. Uploaded
documents, AI-provider copies and backups are not covered. PR 151's "not enforced" was true
before the sweep. Neither supports the site's literal `RETENTION_CONFIRMED` claim (48 hours,
including at providers and in backups). Resolve before the trust page states it.
