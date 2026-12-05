# 04: Product questions

The brief's four questions, plus a fifth: whether Stream holds a complete or synchronised
record. Each answer gives a grade, its sources, and what the site may say today. Sources
are ai-scribe `main` at 37572e1.

Grades: **Code** = from reading the code. **Docs** = from briefs/changelog only. **Not
answerable** = nothing in the code does it.

---

## 1. How does Stream show incomplete or outdated information?

**Short answer:** partly, for outside-record excerpts only. An excerpt goes stale when it is
older than a freshness window, or when it predates the clinician's last signed visit. A
stale excerpt drops off the Huddle but stays in the Timeline and the document view. Pending
excerpts never go stale. The document view marks these "Not on your Huddle · reviewed
bef…". There is no whole-chart "as of" or completeness indicator.

**Grade:** Code.

**Sources:** `api/src/services/db/documentExcerpts.ts` L596 (`isExcerptStale`); research
notes B10. `avs_staleness_indicator` applies to the after-visit summary only.

**The site may say:** "Older outside-record excerpts drop off the Huddle and stay in the
problem's Timeline." Don't imply Stream knows what's missing from the record.

## 2. How does Stream handle conflicting records?

**Short answer:** it doesn't, today. Nothing compares one document with another. The only
contradiction check runs on the model's own output, not across sources.

**Grade:** Not answerable from the code. Nothing compares documents today.

**Sources:** `api/src/services/visit-zero/cardAssembly.ts` ~L205 (checks the model's own
output only). The reconciled medication list (`medication-statements`) has no migration on
`main` (research notes B11).

**The site must not imply:**
- reconciliation
- "single source of truth"
- conflict detection or flagging
- a reconciled medication list
- "extracted and reconciled", the brief's own phrase

What the site may say is the true part: each excerpt keeps its own source line, so two
letters that disagree both show, side by side, with their sources.

## 3. How does Stream support corrections?

**Short answer:** several targeted tools. There is no general "this is wrong" button.

| Situation | What exists | Grade, source |
|---|---|---|
| Document filed to the wrong patient | Move it to the right patient; tasks it created on the first patient are closed | Code + docs: `document-reassignment.md` (Shipped), CHANGELOG v2.16.0 |
| Excerpt under the wrong problem | **Re-tag** | Code: `frontend/src/components/shared/DocumentReviewPanel.vue` L206 |
| Excerpt not relevant | **No action** | Code: `DocumentReviewPanel.vue` L170 |
| Accepted too fast | Undo on the Huddle (back to pending); Undo on Accept all / No action all | Code + docs: research notes A6, B12 |
| Whole document wrong | Send back to filing / Return to admin; accepted excerpts set aside | Docs: CHANGELOG v2.13.2 |
| Duplicate patients | Admin patient merge | Docs: `patient-merge-tool.md` (Shipped) |
| Problem no longer active | Resolve it, including problems that exist only in outside records | Docs: CHANGELOG v2.16.0 |

**Limit:** an accepted excerpt can't be changed afterwards, except by the Huddle's
immediate Undo (from reading the code: research notes A6). One-click "this is wrong" is a
principle, not a feature (from the brief/docs: research notes B12).

**The site may say:** "Re-tag an excerpt to the right problem, mark it No action, or move a
document to the right patient." Don't say "edit anything" or "fully correctable".

## 4. How does Stream separate proposed follow-up from completed work?

**Short answer:** clearly, by state.
- AI-proposed follow-ups appear as **Suggested Tasks (N)**, with Add / Accept / No action.
  They aren't tasks until accepted.
- Accepted tasks are *active* until marked *completed*. Other states: snoozed,
  needs_review, missed, withdrawn.
- **Remove** sets *withdrawn*, with Undo and Reopen.
- Stream doesn't detect that a follow-up happened. Someone marks it complete.

**Grade:** Code.

**Sources:** `frontend/src/components/shared/SuggestedTasks.vue` L3;
`api/src/services/clinical-tasks/taskInput.ts` L53 (states); CHANGELOG v2.17.0 (Remove →
Withdrawn; undated when no timeframe).

**Dark, don't describe:** `plan_item_tracking` (tracks plan lines with no accept step; on
for no customer) and `document_loop_closure` (from the brief/docs: research notes B13).

**The site may say:** "Stream suggests follow-ups from the plan. You keep the ones you want,
and they stay open until someone closes them." No "every loop is tracked" and no "nothing
falls through".

## 5. Is Stream a complete or synchronised record?

**Short answer:** no. There's no sync with any EHR. Stream holds what is recorded in it and
what is uploaded to it. Notes leave by copy and paste. Two-way exchange is a future item on
the internal roadmap, and nothing toward it is built.

**Grade:** Code + docs.

**Sources:** research notes A1, A5, B14; `docs/features/ehr_roadmap.md` D8;
`elation-note-writeback.md` (Draft); `src/config/faqs.ts:110` (site's limits FAQ).

**The site may say:** "There is no sync. Stream works alongside your EHR, and you copy the
note in." Don't say "complete picture", "full chart", "everything in one place", or
"standalone documentation layer".

---

## For the owner

**a) "Alongside" vs the roadmap.** `docs/features/ehr_roadmap.md` D1 (decided 2026-10-21)
says Stream will replace the clinical EHR and scheduling, gated on a pilot. It's internal
and nothing is built. **Recommend the homepage keep "alongside".** It's what's true today,
and the copy has to describe today. If D1 ships, the site changes then.

**b) The homepage FAQ "standalone documentation layer" line** (`src/config/faqs.ts:43`). It
contradicts the thesis directly beneath it. **Recommend cutting it**, or moving it to `/faq/`
with the copy step stated.

**c) Per-excerpt Accept.** Removing it is the adopted principle
(`document_import_ladder.md`, 2026-11-10). The replacement (`excerpt_sections`) is built but
off for everyone. Until you decide, the demo and all copy describe today: each excerpt waits
for **Accept**. No "verified", "clinician-reviewed" or "nothing reaches the chart
unreviewed". If you remove it, the review wording in 02 and 03 has to be rewritten before
recording.

**d) Record-first onboarding** (`docs/features/first-run-activation.md`, Draft). Today
signup runs a 7-step settings wizard before the first recording. If record-first ships,
"When does it become useful?" gets a better answer, and the setup line in 02 changes. One
lost trial (owner's read) points the same way: the user went straight to uploading
documents and stalled before writing a note.
