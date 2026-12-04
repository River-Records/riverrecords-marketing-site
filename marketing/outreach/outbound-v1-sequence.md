# Outbound v1 sequence: primary care, no-video arm

**Status: approved by the owner, Fri 4 Dec 2026. Penn (copy); Vera PASS on round 2.** It goes in
`approved-lists.md` together with the owner's separate yes for Owen to prepare the 5 practices,
given 4 Dec ("But yeah start Owen", decision 59) and recorded there as a one-off.

**Decision (2026-12-04, owner, relayed by Morgan):** "55 yes", approving this template for the
15 Dec test. He was shown email 1 in full, both `{history_line}` variants, the personal-line rule,
and one-line summaries of emails 2 and 3. Nothing is sent on this yes alone. Each email still
needs his own yes, and the do-not-contact gate below still applies.

**What it is.** The three-email sequence from `outbound-engine-v1.md` section 4a, set up for the
primary care kit (`kits.md`, "Kit: primary care") with the video sentence taken out. It's the
"no video" arm of test T1. There's no `/watch/` page and no recording, so this is the only arm
that can run. It's for the Mon 15 Dec test of 5 emails, then up to 5 a day to Fri 18 Dec, then
10 a day from Mon 5 Jan.

**Nothing sends without the owner's yes, one email at a time.** Owen prepares research cards and
fills the fields. He puts the day's batch in one Gmail draft addressed to the owner only. The
owner approves, edits or skips each email by name, then uploads the approved rows to Smartlead.
Owen never drafts a cold email in a riverrecords.ai mailbox, and he never has access to Smartlead.

**Who it's for.** Primary care clinicians: family medicine, general internal medicine, general
practice, and primary-care NPs and PAs. They're in insurance-based practices of 3 to 10
clinicians, in the US only. HubSpot `clinician_type` = `primary_care`. That slug never appears in
an email.

**One idea:** your EHR keeps the record; Stream keeps the project. The project is the
problem-by-problem picture good clinicians keep by hand, which doesn't scale and doesn't
transfer. The lead problem is covering for a partner.

---

## Fields

| Field | Filled from | Rule |
|---|---|---|
| `{first_name}` | Research card: name, from the NPI registry or the practice website | Required. A row with no first name isn't sent. Don't rely on a merge fallback. |
| `{history_line}` | Research card plus the HubSpot record | **Cold** (the default): `We haven't met. I'm an internist and primary care physician, and I co-founded River Records.` **Looked at Stream before** (only if the record shows a signup, a booked demo or an earlier email): `You looked at Stream a while back, so this may not be news. I'm writing myself because the pitch was probably about features, and the reason we built it isn't.` |
| `{personal_line}` | Research card, the "Personal line" field | One true sentence from professional, public facts, with its source link and the date read on the card. **No true line, no email:** drop the prospect and pick the next one. Never family, home, personal social media, patient reviews or anything about a patient. Don't flatter. |
| `{practice_type_line}` | Fixed for this kit | `On a full panel, that's the difference between the patients you remember and the rest.` It's the same for every row, so it can be typed into the template rather than merged. |

**Smartlead.** Smartlead writes merge fields with double braces: `{{first_name}}`. In the upload
CSV, name each column after its field (`first_name`, `history_line`, `personal_line`) and use
`{{first_name}}`, `{{history_line}}` and `{{personal_line}}` in the sequence. Type
`{practice_type_line}` into the template as plain text.
[UNVERIFIED: that Smartlead turns a custom CSV column into `{{column_name}}` exactly as named. Check
the upload preview on one row before the first send.]

`{clinician_type_plural}` and `{video_page_url}` belong to the video arm and aren't used here.

---

## Email 1, day 0

**Subject:** The list you keep by hand

**Preview:** none set. A plain-text email has no hidden preheader, so the inbox shows the opening
line.

```
Hi {first_name},

{history_line} {personal_line}

Most good clinicians I know keep each patient's problems and plans by hand, in their notes. It works. It doesn't scale past the patients you remember, and it doesn't transfer: a partner covering for you starts from scratch. On a full panel, that's the difference between the patients you remember and the rest.

Your EHR keeps the record. Stream keeps the project. It's an AI scribe that files each visit under the problems it touches, so every plan for a problem is there, in order, when you open it in Stream. It works alongside any EHR.

If that sounds familiar, I'd value 20 minutes: https://www.riverrecords.ai/book-demo/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=nv-e1 Or just reply.

If this isn't useful, tell me and I won't write again.

Jake

Jake Kantrowitz, MD, PhD
Co-Founder & CEO, River Records
River Records Inc., 16192 Coastal Highway, Lewes, Delaware 19958, United States
Don't want these? Reply 'unsubscribe' and you won't hear from us again.
This is a sales email from River Records.
```

This is the corrected body from section 4a. The older line in `clinician-intro.md` ("so the plan
and what's still outstanding are there when you open the chart") isn't used here (D5). The only
other changes from 4a are the link's `utm_content`, which is `nv-e1` instead of `e1`, and the change note below.

## Email 2, day 4, same thread

**Not loaded for the test.** Load it only once the owner has read the first replies.

```
Hi {first_name},

One question I should have led with: when you cover for a partner, how do you find their plan for a patient's CKD? Usually it means decoding their notes.

In Stream, each visit's Assessment & Plan is filed under its problem. The covering clinician opens the same problem view, with who wrote each entry. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/longitudinal-patient-tracking/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=nv-e2

If this isn't useful, tell me and I won't write again.

Jake

Jake Kantrowitz, MD, PhD
Co-Founder & CEO, River Records
River Records Inc., 16192 Coastal Highway, Lewes, Delaware 19958, United States
Don't want these? Reply 'unsubscribe' and you won't hear from us again.
This is a sales email from River Records.
```

This is the CKD version from section 4a, unchanged except for `utm_content=nv-e2`. The kits held
email 2 until `/longitudinal-patient-tracking/` stopped stating outside-record filing as done.
That fix merged in PR 137 (and the tracking-page line in PR 142), so the link is clear.

## Email 3, day 9–10, same thread, no link

**Not loaded for the test.** Same rule as email 2.

```
Hi {first_name},

Last note from me. If you keep each patient's problems and plans by hand and it's holding up, that's a good system and I'll leave it there. If it's started to slip, reply "show me" and I'll find a time.

If this isn't useful, tell me and I won't write again.

Jake

Jake Kantrowitz, MD, PhD
Co-Founder & CEO, River Records
River Records Inc., 16192 Coastal Highway, Lewes, Delaware 19958, United States
Don't want these? Reply 'unsubscribe' and you won't hear from us again.
This is a sales email from River Records.
```

This is section 4a's email 3 except for the change note below.

**Change note (4 Dec, Vera's read):** emails 1 and 3 depart from section 4a's wording: "problems, plans and loose ends" / "problems and loose ends" became "problems and plans", because "loose ends" implies plan item tracking, which is early access and on for no customer.

**The footer** is the section 4a / PR 133 footer, word for word. In 4a its parts are separated by
middots; here each part is on its own line. Every email carries it, including one-offs and replies
that start a new thread (Lane's review, 4 Dec: CAN-SPAM §7704(a)(5) needs the postal address and
the ad line).

---

## Send rules

**Before the first send (these block it):**
- Both exist: the `do_not_contact` checkbox in HubSpot, and a way to suppress an address in
  Smartlead across every sending domain the same day. If either is missing, don't send: the
  footer's promise would be false.
- The address is a US practice's. No Canada, EU or UK.
- The address is valid according to the verifier. With no verifier, use only addresses the
  practice publishes on its own website, and never a catch-all.
- The mailbox's domain has passed a test send (SPF, DKIM and DMARC all PASS).
- The owner has said yes to this particular email.

**Every email:**
- Plain text only. No images, no tracking pixel, no HTML signature.
- At most one link. Email 1 links to `/book-demo/`, email 2 to `/longitudinal-patient-tracking/`,
  email 3 to nothing. Every link has a trailing slash and carries `utm_campaign=outbound-v1` with
  `utm_content=nv-e1` or `nv-e2`.
- Don't add prices, a trial link, discounts or time saved ("hours", "minutes", "faster").
- Don't add compliance words: no HIPAA, SOC 2, "secure" or "compliant".
- No write-back. Never "integrates with", "syncs to" or "writes back to". Use "works alongside
  any EHR".
- Nothing against the EHR. Never "your EHR can't…".
- Plan item tracking is early access and stays out. No "outstanding", no "closing the loop", no
  following each plan item to completion.
- Nothing about what happens to the recording.
- Nothing that leads with documents, outside records or faxes (readiness, 3 Dec). Hold that copy
  until the owner hears back from the trials.
- Never "narrative" or "thinks like a clinician". No customer, prospect or patient names.
- Owen may edit only the three merge fields. Any other change to the body goes back to Vera.

**The sequence:**
- For the 15 Dec test and until the owner has read the first replies, load **email 1 only**. Then
  emails 2 and 3 go only to people who haven't replied, in the same thread. The owner can stop any
  thread.
- Opt-outs: anyone who replies "unsubscribe", "no", "stop" or "tell me" (or anything like them)
  is marked `do_not_contact` in HubSpot **and** suppressed in Smartlead across every sending
  domain, the same day. Owen checks the flag before every batch. The footer promises "you won't
  hear from us again", so the promise has to be kept everywhere.
- The test log (`test-log.md`) gets counts only, under arm `nv`. Names, practices and reply
  quotes stay on the HubSpot card.

---

## Where each claim comes from (for Vera)

| # | Claim, as written | Email | Source |
|---|---|---|---|
| 1 | "I'm an internist and primary care physician, and I co-founded River Records" (cold `{history_line}`) | 1 | `src/pages/about/index.astro`, Jake's team card ("Internist and primary care physician", "Co-Founder & CEO"); `src/pages/team/jake-kantrowitz.astro` ("practicing internist", "co-founded River Records") |
| 2 | "You looked at Stream a while back" (other variant) | 1 | The prospect's HubSpot record only. Use it only when the record shows a signup, a demo or an earlier email. |
| 3 | Good clinicians keep problems and plans by hand in their notes; it works; it doesn't scale; it doesn't transfer, so a covering partner starts from scratch | 1 | `src/pages/index.astro` `#thesis` ("Good clinicians keep that project by hand, in their notes"; "It doesn't scale"; "It doesn't transfer… a partner or covering clinician starts from scratch"); `/longitudinal-patient-tracking/` ("It doesn't scale", "It doesn't transfer") |
| 4 | "On a full panel, that's the difference between the patients you remember and the rest" | 1 | `index.astro` `#thesis` ("It holds for the patients you remember, not a full panel"); `clinician-intro.md` primary care line |
| 5 | "Your EHR keeps the record. Stream keeps the project." | 1 | `index.astro` `#thesis` h2; `/longitudinal-patient-tracking/` h1 and CTA |
| 6 | Stream is "an AI scribe that files each visit under the problems it touches" | 1 | `index.astro` hero sub ("an AI scribe that files each visit under the problems it touches"); `/longitudinal-patient-tracking/` ("each one is filed under its problem") |
| 7 | "every plan for a problem is there, in order, when you open it in Stream" | 1 | `/longitudinal-patient-tracking/`, "Across visits" ("Open a problem and read every plan written for it, in order") |
| 8 | "It works alongside any EHR" | 1 | `src/config/faqs.ts` ("Stream works alongside any EHR rather than replacing it"; the limits group says there's no write-back) |
| 9 | A 20-minute demo at `/book-demo/` | 1 | `src/pages/book-demo/index.astro` ("A 20-minute walkthrough") |
| 10 | Covering for a partner usually means decoding their notes | 2 | `/longitudinal-patient-tracking/` workflow table ("You're covering for a partner… Decode your partner's notes") |
| 11 | "each visit's Assessment & Plan is filed under its problem" | 2 | `/longitudinal-patient-tracking/` ("Each visit's note carries an Assessment & Plan for every problem, and each one is filed under its problem") and its FAQ |
| 12 | "The covering clinician opens the same problem view, with who wrote each entry" | 2 | `/longitudinal-patient-tracking/` ("they open the same problem view you do… with who wrote each entry") and its FAQ ("each entry showing who wrote it"). Passed by Vera in 4a; not re-checked in ai-scribe code today. |
| 13 | The page says "what Stream doesn't do" | 2 | `/longitudinal-patient-tracking/`, the "What Stream is not" box (no EHR replacement, no integration, no write-back) |
| 14 | Postal address and "This is a sales email" | all | `outbound-engine-v1.md` D6 and D13 (owner, 26–27 Nov). Counsel still to confirm the ad-line wording. |
| 15 | "Reply 'unsubscribe' and you won't hear from us again" / "tell me and I won't write again" | all | A promise about how we handle opt-outs, not about the product. It's true only with the `do_not_contact` checkbox and same-day Smartlead suppression in place (Lane, 4 Dec; readiness item 3). |

Email 3 makes no product claim.

**Notes for Vera:**
- The landing page for email 2 (`/longitudinal-patient-tracking/`) ends with a trial CTA ("30-day
  free trial, no credit card"). The email itself has no trial and no price. The kits accepted
  this.
- The homepage hero (`index.astro`) still says "what's still outstanding are there when you open
  the chart", the line Vera rejected for email 1. No email here links to the homepage, so it
  doesn't affect this template. It's flagged for the site.
