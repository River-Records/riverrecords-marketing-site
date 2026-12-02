# Fax handling and task tracking in Stream Pro: one-pager copy

Audience: operators and managers running several clinics, the people who own the fax line, the
front desk and the "did that referral ever happen" problem.

One idea: paper that arrives and plans that leave both go to a named person in one inbox and one
task list, instead of a fax machine and someone's memory.

The words below are what `generate_onepager.py` prints. Change both together.

---

**Eyebrow:** STREAM PRO · FOR PRACTICE MANAGERS AND OPERATORS

**Headline:** The fax that comes in and the referral that goes out should both belong to someone.

**Subhead:** In most practices the first waits in a tray and the second lives in someone's memory.
In Stream, outside paper goes to one Documents page, and each document filed to a patient goes to
a named clinician to review. In early access, the plan from each visit becomes one shared task
list, with a named person on each item. Your EHR keeps the record; Stream keeps the project. It
works alongside any EHR: no integration, no write-back.

**Status key:** PRO: on for every Stream Pro practice. · ADD-ON: metered, on top of Stream Pro. ·
EARLY ACCESS: built, and switched on practice by practice.

### Paper that arrives

- **Faxes, read on arrival.** `ADD-ON`
  On a number we provide (Inlet) or your own Spruce line (Connect). Each fax is read, summarized
  and matched to a patient for staff to confirm. A carrier retry is never billed twice.
- **Every patient document has a reviewer.** `PRO`
  Every document filed to a patient goes to a named clinician for review. Uploads take the same
  path.
- **One inbox, a queue per role.** `EARLY ACCESS`
  Front desk opens on To file, clinicians on To review, and each row shows how long it has waited.
- **Multi-patient faxes are held.** `PRO`
  When 40 pages look like three patients, Stream stops and asks a person instead of guessing.
- **Filed under the problem.** `EARLY ACCESS`
  The A1c in Tuesday's cardiology fax lands under diabetes, linked to its page. Nothing is filed
  into the chart without review.
- **Follow-ups the document asks for.** `EARLY ACCESS`
  Proposed with the exact quote behind each one. None becomes a task until someone accepts it.

### Plans that leave

- **One task list for the practice.** `EARLY ACCESS`
  Shared across the team and filtered by provider. A task linked to one of the patient's problems
  comes back up when that problem is next opened.
- **The plan becomes the list.** `EARLY ACCESS`
  Sign the note, and each referral, lab, imaging study, follow-up visit and outside visit in the
  plan becomes a task, assigned to the clinician who signed. The practice sets what is tracked;
  uncheck any line you don't want.
- **Overdue, and what closes it.** `EARLY ACCESS`
  Each task is flagged when it runs overdue. A referral is done when the consult note comes back, a
  lab when the result does.
- **Removed is not deleted.** `EARLY ACCESS`
  Removing a task moves it to Withdrawn, marked with who removed it and when. Closed tasks show why
  they closed.

Closing a task is still one click: when the report comes back, someone on your team marks it done.

### What it does not do

- **No EHR integration or write-back.** The note copies over in one click.
- **It does not read your EHR.** If a result arrives only there, Stream will not see it.
- **It sends no orders or referrals.** They go out the way they do today. Stream tracks them.
- **It does not close tasks for you.** Closing is one click, by a person.
- **No time-saved figure.** Nobody has measured one, so we don't quote one.
- **Not for health systems.** Built for independent practices, typically one to twenty clinicians.

### Price line

Fax intake is a metered add-on to Stream Pro. **Stream Inlet**, on a number we provide: from
$89/month for 500 pages, plus a $299 setup fee. **Stream Connect**, on your own Spruce line: from
$59/month for 500 pages, $0 setup; Spruce bills its own subscription separately. Junk faxes are
never billed.

### Footer

**CTA:** Bring your fax volume and your referral list. We'll show you both on a call.
**Early access line:** Early access means exactly that: ask on the call and we will tell you where
it stands for your practice.
**Printed URL / QR:** `https://www.riverrecords.ai/book-demo/?utm_source=onepager&utm_medium=print&utm_campaign=fax-tasks`
**Header, right:** Fax handling and task tracking / Built by physicians · Everything on this page
is Stream Pro

---

## Facts and status

Status values: **on for every Pro practice** · **add-on** (metered, on top of Pro; on for any Pro
practice that subscribes) · **early access** (behind a per-practice flag, switched on practice by
practice) · **not offered**. ai-scribe paths are relative to `/home/user/ai-scribe/`.

| Claim on the page | Status | Source |
|---|---|---|
| Faxes arrive on a River-provisioned number (Inlet) or the practice's own Spruce line (Connect) | add-on | `docs/features/fax-billing-inlet-connect.md` (Status: Shipped v2.16.0; Naming); `docs/features/spruce-fax-integration.md` (Shipped 2026-08-01); site `src/pages/intake.astro` FAQ "Which fax carriers"; `src/pages/connect/index.astro` |
| Each fax is read, summarized and matched to a patient for staff to confirm | add-on (fax path); reading/summary/match is unflagged | site `src/pages/intake.astro` description; `src/config/faqs.ts` "What happens to documents that arrive by fax?"; `CHANGELOG.md` v2.16.0 (summaries, weak match shown as suggestion) |
| A carrier retry is never billed twice | add-on | `docs/features/fax-billing-inlet-connect.md` §3 page metering: `fax_page_usage` is unique on (provider, external_id) "so webhook retries are no-ops", and the Stripe meter event uses the usage row id "so Stripe dedupes a retry". Billing only: the Spruce path also dedups the job (`spruce-fax-integration.md` step 4), the Inlet/Sinch path does not, so no "never a duplicate" claim (Vera, 2 Dec) |
| Documents inbox: front desk opens on To file, clinicians on To review; rows show how long a document has waited | early access (`documents_inbox`, tenant_list; the seed migration's list is empty, and it is not on in PROD: #1188) | `docs/internal/release-plans.md:166` ("`documents_inbox` not turned on (#1188)"); `docs/features/document-processing-inbox.md` (the launch decision to turn it on everywhere has not been carried out) |
| Every document filed to a patient goes to a named clinician for review | on for every Pro practice (unflagged) | `api/src/functions/storage/documentUpload.ts` `resolveDocumentReviewer` (line 1003); `CHANGELOG.md` v2.17.0 "Every filed document lands on a clinician"; nav gate `frontend/src/components/Navbar.vue:36` (Documents page shown to every non-Lite user) |
| Uploads take the same path | on for every Pro practice | `src/pages/intake.astro` S5 step 1 and FAQ "Can I upload documents that didn't come by fax?" |
| Multi-patient faxes are held for a person rather than split | on for every Pro practice | `src/pages/intake.astro` FAQ "40 pages covering three patients"; `docs/features/document_segmentation.md` Status (Shipped v1) |
| Clinical content filed under the problem, each fact one click from the source page | early access (`document_excerpts`, tenant_list, off by default) | `docs/features/document_excerpts.md` Status; `api/src/functions/db/documentExcerpts.ts:53`; site `src/pages/intake.astro` ("something we're turning on practice by practice"); `src/config/faqs.ts` fax answer |
| Nothing is filed into the chart without review | applies to all of the above | `src/config/faqs.ts` ("Nothing is auto-filed into the chart without review"); deck slide 6 |
| Follow-ups proposed from a document, with the quote; none is a task until accepted | early access | `src/pages/intake.astro` Output 3 and the `EA` line ("excerpts, document medications and proposed tasks on practice by practice") |
| One task list for the practice, filtered by provider; a task linked to a problem comes back up when that problem is next opened | early access (`tasks_module`; on for at least one production practice, not all) | route gate `frontend/src/router/index.js:180-183` (`requiresFeature: 'tasks_module'`); `Navbar.vue:34`; `src/content/features/task-management.md`; `src/pages/referral-tracking/index.astro` step 3; `CHANGELOG.md` v2.16.0 (Linked Problem picked from problem list) |
| At sign, referrals, labs, imaging, follow-up visits and outside visits in the plan become tasks; practice sets defaults; uncheck a line | early access (`plan_item_tracking`, on for no customer) | `api/src/services/clinical-tasks/taskTypes.ts` (`autoTrackDefault: true` for referral, external visit, lab, imaging, follow-up); `api/src/services/clinical-tasks/planItemTrackingGate.ts`; `docs/features/plan-task-unification.md` decisions 2026-09-18 (materialize at sign), 2026-09-19/20/22 (defaults); `src/pages/referral-tracking/index.astro` |
| Plan-derived task assigned to the clinician who signed | early access (`plan_item_tracking`) | `docs/features/plan-task-unification.md` decision 2026-09-20 ("the signer is the default assignee"; type→person routing is a placeholder, not built, and not claimed) |
| Each task is flagged when it runs overdue; a referral is done when the consult note comes back, a lab when the result does | early access | `taskTypes.ts` (`overdueDays`; referral/lab `closedBy: ['document']`); `src/pages/referral-tracking/index.astro` step 3 and "Waiting on" table; `CHANGELOG.md` v2.16.0 (Linked Problem) |
| Removing a task moves it to Withdrawn, with who and when; closed tasks show why | early access (Tasks surface is behind `tasks_module`) | `CHANGELOG.md` v2.17.0 "Removing a task keeps it"; v2.16.0 "Closed tasks show why they were closed"; `docs/features/task-lifecycle-consistency.md` |
| Closing a task is one click, by a person | true today; automatic closure is not offered | `src/pages/referral-tracking/index.astro` limits; deck slide 6 |
| Automatic loop closure (returned report closes its task) | **not offered**; not on the page | `docs/features/document_loop_closure.md` Status (dark behind `document_loop_closure`, tenant_list, off); ai-scribe #1631 |
| No EHR integration or write-back | not offered | `src/config/faqs.ts` limits "Does Stream write notes back into my EHR automatically?" |
| Does not read your EHR | not offered | `src/pages/referral-tracking/index.astro` limits; deck slide 8 |
| Sends no orders or referrals | not offered | `src/pages/referral-tracking/index.astro` limits; deck slide 8 |
| No time-saved figure | n/a | `src/pages/referral-tracking/index.astro` limits; CLAUDE.md |
| Not for health systems; typically one to twenty clinicians | n/a | `src/config/faqs.ts` limits "Is Stream right for a large health system?"; deck slide 8 |
| Inlet: from $89/month for 500 pages, $299 setup | add-on | `src/config/pricing.ts` `inletPricing` |
| Connect: from $59/month for 500 pages, $0 setup; Spruce billed separately | add-on | `src/config/pricing.ts` `connectPricing` (`fromDisplay`, `setupFeeDisplay`, `spruceNote`) |
| Junk faxes never billed | add-on | `src/config/pricing.ts` `inletPricing.includes` / `connectPricing.includes` |
| Task rules (`task_rules`) | early access; **not on the page** | `api/src/services/clinical-tasks/taskRulesGate.ts` |
| Document signing (`document_signing`) | early access (dark on every tenant); **not on the page** | `docs/features/document-signing.md` Status |
| One "Done" for document review (`unified_document_done`) | not offered (brief is Draft); **not on the page** | `docs/features/document-review-done.md` Status |
