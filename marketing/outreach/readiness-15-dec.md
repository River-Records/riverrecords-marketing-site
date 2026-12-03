# Outbound readiness for 15 December

**Mara, Thu 3 Dec 2026.** Checked against the outbound brief (PR 133), the prospecting plan
(PR 135), the kits (PR 138), the prospects privacy paragraph (PR 136), the sending domains' public
DNS, and ai-scribe's code (main, 3 Dec). Nothing here sends, contacts anyone or adds a list. No
names.

## Bottom line

**15 December can't be a real start. It can be a small test,** at most 5 primary care emails,
and only if the six "blocks a test" items below are done by Fri 12 Dec. Otherwise the first
send is **Mon 5 Jan**, which the brief already recommends.

Two reasons beyond the to-do list:

- **Warm-up.** The brief's own ramp is three weeks of warm-up only. If warm-up started on 1 Dec,
  15 Dec is the first day of week three, a week before the ramp allows first emails. Smartlead
  and Instantly advise about four weeks for new domains. A test of 5 is fine. Ten a day is not.
- **Documents.** Two trials ended recently; the owner is asking whether document uploads were
  why. Today every practice has the old limits. An upload over 15 MB is refused. A PDF over 25
  pages is still read and summarized, but it is held for review: nothing in it is filed under
  problems, or matched to open tasks, until a clinician releases it (ai-scribe
  `multiDocDetector.ts`, `PAGE_CAP = 25`). Large uploads (#1614) merged on 3 Dec and are on for
  no practice. Some outbound copy leads with outside records (below). **Recommended: the first
  batches use the primary care clinician kit only**, until the owner hears back from the trials.

## Status

Legend: **Done**, **Owner** (only the owner can do or confirm it), **Build** (team or
engineering), **Unknown** (not visible from here).

### Blocks a test on 15 Dec

| # | Item | Status | Note |
|---|---|---|---|
| 1 | Smartlead account, four mailboxes connected, warm-up running since about 1 Dec | **Unknown, owner** | Not visible from here. No `go.` tracking record exists on either domain yet, so the custom tracking domain isn't set. Without warm-up running, the earliest send is 5 Jan. |
| 2 | Google DKIM signing on both domains, and a test send reading SPF, DKIM and DMARC PASS from each | **Half done, owner** | DNS re-checked today: both domains have Google MX, SPF, DMARC `p=quarantine` and a DKIM key. The owner reported PASS on one domain on 1 Dec (owner to confirm which). The second is unconfirmed. |
| 3 | `do_not_contact` checkbox in HubSpot, and opt-outs suppressed the same day in HubSpot and Smartlead | **Owner** | The emails promise "reply unsubscribe and you won't hear from us again". That promise needs somewhere to be recorded before the first email. |
| 4 | The prospects paragraph in the privacy policy, live | **Build, then owner** | PR 136. See "Privacy paragraph" below. |
| 5 | Owen's standing approval and the sequence as an approved template | **Owner** | `approved-lists.md` holds only a one-off from 19 Nov. Owen can't prepare a batch without a named list (brief D8) and the template `outbound-v1-sequence.md` (brief section 8). For a test, a one-off approval of "5 primary care practices from the 28 Nov re-run (as re-scored on 29 Nov)" would do. |
| 6 | Email verifier bought, and each address marked valid | **Owner** | Brief step 10. Keep bounces under 2%. |

### Needed before 5 Jan, not for a test of 5

| # | Item | Status | Note |
|---|---|---|---|
| 7 | Five HubSpot card properties, including `clinician_type`, and HubSpot reconnected with lists and notes | **Owner** | Brief D11. For 5 test emails the card can live in the daily Gmail batch. |
| 8 | The 12-month deletion job | **Build** | PR 136 promises it. The first deletion falls due in late 2027, so it doesn't block a test, but it should exist before steady sending. |
| 9 | Primary care video recorded and `/watch/primary-care/` built | **Owner, then build** | No `/watch/` page exists. Until it does, the video sentence comes out of email 1. A test without video is the "no video" arm the brief wants anyway. |
| 10 | Three calls on the kits (PR 138) | **Owner** | The solo clinicians' button, the HubSpot `clinician_type` dropdown, which video first. Plus a yes to the "more" link going to `/longitudinal-patient-tracking/`, now that PR 137 has merged. |
| 11 | Test arms traceable to bookings | **Build** | Before the first send the brief asks for one of two things: `/book-demo/` passes the stored `utm_content`, or bookings are matched to test arms through `rr_vid`, which it already sends to Calendly. Neither is set up. For a test of 5, matching by `rr_vid` by hand is enough. |
| 12 | Time lines on `/for/primary-care/` | **Owner** | Decided 29 Nov (D12): badges stay, time lines softened, done in PR 139 (merged). Still open: `/for/primary-care/` keeps "2+ hours per day…" and "Pre-charting takes seconds, not minutes", which D12 missed. Primary care emails link to `/book-demo/` and `/longitudinal-patient-tracking/` only, so a test avoids it. |
| 13 | Google Postmaster Tools, one property per domain | **Owner** | Brief step 11. |
| 14 | `www.` on both sending domains | **Owner** | Still doesn't resolve (re-checked today). Minor. |

### Not blocking

- The app stores `rr_vid` at signup as of v2.18.0 (ai-scribe `onboard.ts`). This repo's
  `docs/APP-RR-VID-TICKET.md` is out of date. A signup from these emails can be joined to its
  site visits by `rr_vid`. The join is a query, not built yet.
- Counsel's read of the footer's ad line and the privacy paragraph (PR 135, section 4). Wanted
  before steady sending.

## Privacy paragraph (PR 136)

- **Updated today and Vera PASS on wording** (third read). It now says plainly that a commercial
  business-contact provider supplies practices, names, job titles and work emails.
- **It sits on top of PR 134**, the signup-lookup line, which waits on engineering. As built, the
  prospects paragraph can't go live until the signup line does. **Recommended:** split it onto
  its own branch from `main`, so it can merge on its own.
- **Not true until built:** the retention job, the do-not-contact list, and a way to notice that a prospect has signed up (the paragraph deletes notes within 30 days of signup). Same-day suppression is the emails' promise (brief D4), not the paragraph's.
- **For the owner and counsel:** do Apollo's terms let us keep exported contacts; was any Gmail
  or CRM sync to Apollo turned on; are there data-processing terms behind "use it only on our
  behalf" for each listed provider.

## Copy that leads with documents

Hold these out of the first batches. Don't rewrite them until the owner hears from the trials.
That answer decides what the copy should say.

1. **Post-acute script d** (`video-scripts.md`) **and the post-acute kit built from it**
   (`kits.md`): "a forty-page discharge summary" uploaded and summarized. With today's limits, a
   40-page PDF under 15 MB is summarized but held for review, so its contents aren't filed under
   problems until a clinician releases it. The script stays true. Hold it only because it leads
   with the step the trials may have stumbled on.
2. **Integrative kit** (`kits.md`): leads with the intake, "years of outside records". That page
   is built that way on purpose (`/for/complex-chronic/`), and it stays right for the page.
3. **Manager variant** (`kits.md`): leads with getting each outside fax to the right patient, for
   every clinician type.

The primary care and DPC clinician kits don't depend on uploads. The manager variant does, for
every type.
