# Outbound readiness for 15 December

**Mara, Thu 3 Dec 2026.** Checked against the outbound brief (PR 133), the prospecting plan
(PR 135), the kits (PR 138), the prospects privacy paragraph (PR 136), the sending domains' public
DNS, and ai-scribe's code. Nothing here sends, contacts anyone or adds a list. No names.

## Bottom line

**15 December can't be a real start. It can be a small test,** at most 5 primary care emails,
and only if the six "blocks a test" items below are done by Fri 12 Dec. Otherwise the first
send is **Mon 5 Jan**, which the brief already recommends.

Two reasons beyond the to-do list:

- **Warm-up.** The brief's own ramp is three weeks of warm-up only. If warm-up started on 1 Dec,
  15 Dec is the end of week two. Smartlead and Instantly advise about four weeks for new domains.
  A test of 5 is fine. Ten a day is not.
- **Documents.** Two trials were just lost after trying document uploads. Today every practice
  has the 15 MB / 25-page path: a PDF over 25 pages is held for review and not filed
  automatically (ai-scribe `multiDocDetector.ts`, `PAGE_CAP = 25`; large uploads #1614 is
  merged dark). Three pieces of outbound copy lead with outside records (below). **Recommended:
  the first batches are primary care only**, until the owner hears what the lost trials wanted.

## Status

Legend: **Done**, **Owner** (only the owner can do or confirm it), **Build** (team or
engineering), **Unknown** (not visible from here).

### Blocks a test on 15 Dec

| # | Item | Status | Note |
|---|---|---|---|
| 1 | Smartlead account, four mailboxes connected, warm-up running since about 1 Dec | **Unknown, owner** | Not visible from here. No `go.` tracking record exists on either domain yet, so the custom tracking domain isn't set. Without warm-up running, the earliest send is 5 Jan. |
| 2 | Google DKIM signing on both domains, and a test send reading SPF, DKIM and DMARC PASS from each | **Half done, owner** | DNS re-checked today: both domains have Google MX, SPF, DMARC `p=quarantine` and a DKIM key. The owner reported PASS on one domain on 1 Dec. The second is unconfirmed. |
| 3 | `do_not_contact` checkbox in HubSpot, and opt-outs suppressed the same day in HubSpot and Smartlead | **Owner** | The emails promise "reply unsubscribe and you won't hear from us again". That promise needs somewhere to be recorded before the first email. |
| 4 | The prospects paragraph in the privacy policy, live | **Build, then owner** | PR 136. See "Privacy paragraph" below. |
| 5 | Owen's standing approval and the sequence as an approved template | **Owner** | `approved-lists.md` holds only a one-off from 19 Nov. Owen can't prepare a batch without a named list (brief D8) and the template `outbound-v1-sequence.md` (brief section 8). For a test, a one-off approval of "5 primary care practices from the 29 Nov re-run" would do. |
| 6 | Email verifier bought, and each address marked valid | **Owner** | Brief step 10. Keep bounces under 2%. |

### Needed before 5 Jan, not for a test of 5

| # | Item | Status | Note |
|---|---|---|---|
| 7 | Five HubSpot card properties, including `clinician_type`, and HubSpot reconnected with lists and notes | **Owner** | Brief D11. For 5 test emails the card can live in the daily Gmail batch. |
| 8 | The 12-month deletion job | **Build** | PR 136 promises it. The first deletion falls due in December 2027, so it doesn't block a test, but it should exist before steady sending. |
| 9 | Primary care video recorded and `/watch/primary-care/` built | **Owner, then build** | No `/watch/` page exists. Until it does, the video sentence comes out of email 1. A test without video is the "no video" arm the brief wants anyway. |
| 10 | The four calls on the kits (PR 138) | **Owner** | Solo clinicians' button, the "More" link target, the HubSpot type dropdown, which video first. |
| 11 | `/book-demo/` keeps the test version in `utm_content` | **Build** | The brief says to fix it before the first send. Not changed on `main` since. It affects test reporting, not deliverability. |
| 12 | The "HIPAA Compliant" and time lines on `/for/snf/`, `/for/dpc/`, `/for/pediatrics/` | **Owner** | Brief D12. Primary care emails link elsewhere, so a primary-care-only test avoids them. |
| 13 | Google Postmaster Tools, one property per domain | **Owner** | Brief step 11. |
| 14 | `www.` on both sending domains | **Owner** | Still doesn't resolve (re-checked today). Minor. |

### Not blocking

- The app still drops `rr_vid` (`docs/APP-RR-VID-TICKET.md`). A signup from these emails links
  back only if the UTM survives the click. At 5 emails, matching by hand works.
- Counsel's read of the footer's ad line and the privacy paragraph (PR 135, section 4). Wanted
  before steady sending.

## Privacy paragraph (PR 136)

- **It sits on top of PR 134**, the signup-lookup line, which waits on engineering. As built, the
  prospects paragraph can't go live until the signup line does. **Recommended:** split it onto
  its own branch from `main`, so it can merge on its own.
- Vera's read today is in the PR's end-of-day comment.

## Copy that leads with documents

Hold these out of the first batches. Don't rewrite them until the owner hears from the lost
trials. That answer decides what the copy should say.

1. **Post-acute video script** (`video-scripts.md`, script d): "a forty-page discharge summary"
   uploaded and summarized. With today's limits, a 40-page PDF is held for review and not filed
   automatically. Don't record this one yet.
2. **Integrative kit** (`kits.md`): leads with the intake, "years of outside records". That page
   is built that way on purpose (`/for/complex-chronic/`), and it stays right for the page. For
   cold email it now carries the step the lost trials stumbled on.
3. **Manager variant** (`kits.md`): leads with getting each outside fax to the right patient.

Primary care and DPC copy doesn't depend on uploads.
