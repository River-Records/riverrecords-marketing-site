# 04: Product questions

The brief's four questions, plus a fifth: whether Stream holds a complete or synchronised
record. Each answer gives a grade, its sources, and what the site may say today. Sources
are ai-scribe `main` at 37572e1.

Grades: **Code** = from reading the code. **Docs** = from briefs/changelog only. **Not
answerable** = nothing in the code does it.

---

## 1. How does Stream show incomplete or outdated information?

**Short answer:** partly, for outside-record excerpts only. A reviewed excerpt goes stale
when it was added to Stream more than 90 days ago, or before your last signed visit and not
reviewed since. The window runs from intake (upload), not from the letter's own date, and is
set per clinician (90 days by default). A stale excerpt drops off the Huddle but stays in the
Timeline and the document view. Pending excerpts never go stale. The document view marks these "Not on your Huddle · reviewed
bef…". There is no whole-chart "as of" or completeness indicator.

**Grade:** Code.

**Sources:** `api/src/services/db/documentExcerpts.ts` L502, L521–556, L566–578, L596–618
(`isExcerptStale`). `avs_staleness_indicator` applies to the after-visit summary only.

**The site may say:** "Older outside-record excerpts drop off the Huddle and stay in the
problem's Timeline." Don't imply Stream knows what's missing from the record.

## 2. How does Stream handle conflicting records?

**Short answer:** it doesn't, today. No check compares one document with another. The
checks and prompt instructions that exist hold the model's output to the transcript or its
own draft (the model is told to drop earlier note content only when the transcript
contradicts it), not one source against another.

**Grade:** Not answerable from the code. Nothing compares documents today.

**Sources:** `api/src/services/visit-zero/cardAssembly.ts` ~L205 and `api/src/services/llm/refreshCard.ts`
L825/L982 (model output against the transcript). The reconciled medication list
(`medication-statements`) has no migration in `db/migrations`, and MedRecView is hidden (`frontend/src/components/ClinicalReadiness/ClinicalReadinessView.vue` L624).

**The site must not imply:**
- reconciliation
- "single source of truth"
- conflict detection or flagging
- a reconciled medication list
- "extracted and reconciled", the brief's own phrase

What the site may say is the true part: each excerpt keeps its own source line, so two
letters that disagree both show under the problem, each with its source.

## 3. How does Stream support corrections?

**Short answer:** several targeted tools. There is no general "this is wrong" button.

| Situation | What exists | Grade, source |
|---|---|---|
| Document filed to the wrong patient | Move it to the right patient; tasks it created on the first patient are closed | Code + docs: `document-reassignment.md` (Shipped), CHANGELOG v2.16.0 |
| Excerpt under the wrong problem | **Re-tag** | Code: `frontend/src/components/shared/DocumentReviewPanel.vue` L206 |
| Excerpt not relevant | **No action** | Code: `DocumentReviewPanel.vue` L198 |
| Whole document wrong | **Return to admin**; accepted excerpts set aside | Docs: `frontend/src/CHANGELOG.md` v2.13.2, L194 |
| Duplicate patients | Admin patient merge | Docs: `patient-merge-tool.md` (Shipped) |
| Problem no longer active | Resolve it, including problems that exist only in outside records | Docs: CHANGELOG v2.16.0 |

**Limit:** Accept and No action are final today. Re-tag is available while an excerpt is
pending. Once reviewed, the buttons go away (from reading the code:
`DocumentReviewPanel.vue` L184–206; a single Accept on the Huddle has no Undo,
`frontend/src/components/ClinicalReadiness/ClinicalReadinessView.vue` L2942–2995). The bulk Undo toast exists only with
`plan_item_tracking` on, which is off (from reading the code:
`frontend/src/utils/nextStepTracking.js` L52–54). A one-click "this is wrong" is a principle, not a feature
(from the brief/docs: `docs/features/document_import_ladder.md` L29).

**The site may say:** "While an excerpt is pending, re-tag it to the right problem or mark
it No action. A document filed to the wrong patient can be moved." Don't say "edit
anything", "undo" or "fully correctable".

## 4. How does Stream separate proposed follow-up from completed work?

**Short answer:** clearly, by state.
- At the visit, AI-proposed follow-ups appear as **AI Suggestions (N)**, drawn from the
  note and the transcript. The save icon accepts one; Edit changes the wording first; delete is No action. On the documents
  side and the Huddle's Review Required tab, the same idea is **Suggested Tasks (N)**, with
  Add / Accept / No action. Either way, they aren't tasks until accepted.
- The visit suggestions depend on `tasks_module`, a flag that is global by default with
  per-practice overrides, off by default in the code and on for all clients (owner's statement, 5 Dec 2026; not checked against production).
- Accepted tasks are *active* until marked *completed*. Other states: snoozed,
  needs_review, missed, withdrawn.
- **Remove** sets *withdrawn*, with Undo and Reopen.
- Stream doesn't detect that a follow-up happened from the note. Someone marks it
  complete. (Rule-made tasks can be created automatically where `task_rules` is on:
  `api/src/services/clinical-tasks/taskRulesGate.ts`.)

**Grade:** Code.

**Sources:** `frontend/src/components/pages/Encounter/TaskSuggestions.vue` L96–117;
`Encounter.vue` L434 (`tasks_module` gate); `api/src/functions/llm/promptLLMTaskSuggestions.ts` L26–27
(note plus transcript); `frontend/src/components/shared/SuggestedTasks.vue` L3;
`db/seeds/master/seed_feature_flags.ts` L24–28 (`tasks_module` off by default);
`api/src/services/clinical-tasks/taskInput.ts` L53 (states); CHANGELOG v2.17.0 (Remove →
Withdrawn; undated when no timeframe).

**Dark, don't describe:** `plan_item_tracking` (tracks plan lines with no accept step; off,
from reading the code: `db/seeds/master/seed_feature_flags.ts` L151–155) and
`document_loop_closure` (from reading the code:
`db/migrations/master/20260909000100_seed_document_loop_closure_flag.ts`).

**The site may say:** "Stream suggests follow-ups from the note. You keep the ones you want,
and they stay open until someone closes them." No "every loop is tracked" and no "nothing
falls through".

## 5. Is Stream a complete or synchronised record?

**Short answer:** no. There's no sync with any EHR. Stream holds what is recorded in it and
what is uploaded to it. Notes leave by copy and paste. Two-way exchange is a future item on
the internal roadmap, and nothing toward it is built.

**Grade:** Code + docs.

**Sources:** `src/config/faqs.ts:110`; `docs/features/ehr_roadmap.md` L92–102 and D8;
`elation-note-writeback.md` (Draft).

**The site may say:** "There is no sync. Stream works alongside your EHR, and you copy the
note in." (Kept on the homepage: owner, 5 Dec 2026, decision 86.) Don't say "complete picture", "full chart", "everything in one place", or
"standalone documentation layer".

---

## For the owner

**a) "Alongside" vs the roadmap.** `docs/features/ehr_roadmap.md` D1 (decided 2026-10-21)
says Stream will replace the clinical EHR and scheduling, gated on a pilot. It's internal.
None of it is live for customers; some groundwork is merged dark (`ehr_roadmap.md`
L69–80). **Decided (owner, 5 Dec 2026, decision 86): keep "works alongside your EHR" on the
homepage.** Same answer removes "Set up in under three minutes". If D1 ships, the site
changes then.

**b) The homepage FAQ "standalone documentation layer" line** (`src/config/faqs.ts:43`). It
contradicts the thesis directly beneath it. **Decided: cut** (owner, 5 Dec 2026, decision
85: "It's fine to cut.").

**c) Per-excerpt Accept.** Removing it is the adopted principle
(`document_import_ladder.md`, 2026-11-10). The replacement (`excerpt_sections`) is built but
off for everyone. Until you decide, the demo and all copy describe today: each excerpt waits
for **Accept**. No "verified", "clinician-reviewed" or "nothing reaches the chart
unreviewed". If you remove it, the review wording in 02 and 03 has to be rewritten before
recording.

**d) Is excerpt filing on for any customer?** **Answered (decision 83):** on for all
clients (owner's statement, 5 Dec 2026; not checked against production). The brief's status still reads `tenant_list`, off
(`docs/features/document_excerpts.md` L3), so the brief needs updating. The drafts now
describe filing as included in Pro. **Copy caution:** excerpts are model-written summaries,
smoothed rather than quoted, so no copy may call them "verbatim", "exact quotes" or "word
for word" (from Morgan's reading of the code, 5 Dec 2026).

**e) Is `tasks_module` on for every Pro practice?** **Answered (decision 84):** on for all
clients (owner's statement, 5 Dec 2026; not checked against production). The seed default is off
(`db/seeds/master/seed_feature_flags.ts` L28). Whether a new practice gets it
automatically depends on how it was turned on in production, which isn't checked. The drafts describe AI task suggestions as included in Pro.

**f) Record-first onboarding** (`docs/features/first-run-activation.md`, Draft). Today
signup runs a 7-step settings wizard before the first recording. If record-first ships,
"When does it become useful?" gets a better answer, and the setup line in 02 changes. One
lost trial (owner's read) points the same way: the user went straight to uploading
documents and stalled before writing a note.
