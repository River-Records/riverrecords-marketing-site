# Outbound kits: primary care, DPC, pediatrics, post-acute, integrative

**Vera, 28 Nov 2026: PASS on the second read** (round 1 failed on the `/watch/` build note, the "more" link, two DPC lines, the post-acute handoff line and "90 seconds"; all fixed in her wording).

**Draft, 28 Nov 2026. Penn (copy), for Vera (claims) and the owner.** Internal working doc. Nothing
in here sends, posts or builds anything.

**Use:** the owner and Owen prepare emails and build the `/watch/` pages from this file. The copy
inside it is read by sceptical clinicians who clicked a link in Jake's personal email.

**One idea, in every kit:** your EHR keeps the record; Stream keeps the project. The project is the
problem-by-problem picture good clinicians keep by hand. It works, but it doesn't scale, it doesn't
transfer, and it takes upkeep. Each kit opens on its type's version of that problem.

**What a kit is** (ai-scribe #1616, section (c), marketing's half): the short video, the `/watch/`
page, and the email angle. The onboarding half is Stream's and isn't built (see the end).

**Where the rest lives.** Email 1 is `outbound-engine-v1.md` section 4a (the corrected body, not the
older "outstanding … the chart" line in `clinician-intro.md`, D5). Email 3 is section 4a and is
unchanged for every kit, so it isn't repeated here. Footer as in section 4a.

## Shared rules (every kit, every line a person reads)

- **One ask:** book 20 minutes. No trial, price or discount on the page or in the video.
- **No time saved:** no hours or minutes, "faster", "in minutes", "get home on time", "before you
  leave the room".
- **No compliance words:** no HIPAA, SOC 2, "secure", "compliant".
- **No write-back:** never "integrates with", "syncs to", "writes back to". The line is "works
  alongside any EHR", and the note pastes in.
- **Nothing against the EHR:** never "your EHR can't…". The comparison is to the system you keep
  by hand.
- Never the word "narrative". Never "thinks like a clinician"; if needed, "organized like
  clinicians think".
- **No customer or prospect names**, practices or quotes. Patients in any line are composites.
- **Plan item tracking is early access and stays out.** No "closing the loop", no tracking each
  plan item to completion, no "outstanding" that implies it.
- **The recording:** never say it "always" stays with its visit, and never say every last word is
  kept. Say nothing about what happens to the recording.
- **Outside-record filing is on practice by practice.** Summarizing an upload is fine to state.
  Filing its contents under problems is stated only as "something we're turning on practice by
  practice".
- **The type slug is for HubSpot only.** `primary_care`, `dpc`, `pediatrics`, `post_acute`, `integrative` never
  appear in email text, page text, a title or a label.

## Building a `/watch/` page (same for all four)

Build once the Loom link exists, about an hour each (`outbound-engine-v1.md` section 5):

- Add the video to `src/config/videos.ts` under the kit's key; render it with `LoomEmbed`
  (click-to-play, so `video_play` fires and nothing loads from Loom until play).
- Give each `videos.ts` entry a person-facing title (the page title), never the Loom key, because
  `LoomEmbed` renders it.
- Say 90 seconds only once that video's duration in `videos.ts` is 1:30 or under. Until then, the
  page and email say "a short video".
- `Base` layout with `noindex`, as `/product-overview/` does, not `Page`. `Page` always renders the
  offer banner (trial and price) and the nav's 'Start free trial', which would put a second ask on a
  one-ask page. Put `data-rr-read="product"` on `<main>` by hand, as `/comparison/freedai/` does.
- Add `/watch/` to the sitemap filter in `astro.config`, which today excludes only
  `/product-overview/`.
- Two sentences under the video, one button, one quiet "more" link. Nothing else.
- Before the first send: make `/book-demo/` pass the stored `utm_content`, so a booking carries
  its test arm (section 5's recommendation). Check with `?rr_debug=1`.
- **The "more" link and D12.** Each kit gives the matching `/for/*` page and the
  `/longitudinal-patient-tracking/` alternative. That page is the safer click, but it isn't clean
  yet: it states outside-record filing as done and gives Huddle's removed ten-month floor. Those
  are fixed in a separate draft PR (`claude/marketing-lpt-filing`). Link all four kits to it once
  that merges. Email 2 in every kit already links there, so no email 2 goes out before that merge.
  One snag: its title says "for Primary Care", which
  reads oddly to a post-acute or pediatric reader. It's still the safer click.

---

## Kit: primary care, covering for a partner

**For Owen:** HubSpot `clinician_type` = `primary_care` · Loom key `primary-care` · page
`/watch/primary-care/`

### Who, and how they're sorted

Spec #1616 (b), row 5: family medicine, general internal medicine, general practice, family or
adult or primary-care NPs, and PAs in primary care, in insurance-based practice. Rows 1–4 win
first: a family physician in a DPC is the DPC kit, and one who mainly rounds in a SNF is the
post-acute kit.

### Lead problem

Covering for a partner: finding their plan for a patient.

### Video

Script (a), "The plan was in your partner's head", `video-scripts.md`. **Status: not recorded.**
Record first (D9). Loom key to add to `src/config/videos.ts`: `primary-care`.

### `/watch/primary-care/` page copy

- **`<title>`:** The plan was in your partner's head | Stream
- **Meta description:** A short video from Jake Kantrowitz, MD, on covering for a partner: every
  Assessment and Plan filed under its problem, in order, with who wrote each one. Works alongside
  any EHR.
- **H1:** The plan was in your partner's head.
- **Under the video:** Stream files each visit's Assessment and Plan under its problem, so when you
  cover, you read every plan for it in order, with who wrote each one. Your EHR keeps the record;
  Stream keeps the project.
- **Button:** Book 20 minutes → `/book-demo/`
- **More link:** "More on Stream for primary care" → `/for/primary-care/`. **Not recommended
  as it stands, and D12 misses it.** That page has "2+ hours per day on documentation… unless the
  notes write themselves", "Pre-charting takes seconds, not minutes", "Faster notes" in its meta,
  a "HIPAA Compliant" proof strip, and an "Automatic Task Tracking" cell. Vera also found "leave
  the office on time", "remembers… everything", "start in minutes", "updates your chart
  automatically", outside-record filing stated as done, and a HIPAA item in the hero.
  **Recommended:** "How the problem view works" → `/longitudinal-patient-tracking/`, once
  `claude/marketing-lpt-filing` merges.

### Email lines

- **`{practice_type_line}`** (unchanged, `clinician-intro.md`): On a full panel, that's the
  difference between the patients you remember and the rest.
- **`{clinician_type_plural}`:** primary care doctors. *New, for Vera:* use "primary care
  clinicians" when the card's credential is NP or PA, since this type includes them.
- **Video sentence (email 1, video arm):** I recorded a short video on what that looks like for
  primary care doctors:
  https://www.riverrecords.ai/watch/primary-care/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e1
  Or just reply.
- **Email 2:** the CKD version in section 4a, unchanged. Its link carries
  `utm_content=<arm>-e2` (section 4a shows `e2` with no arm; section 5's pattern adds it).

### HubSpot list and the ask

`Outbound v1 – PC/IM 3-10`. Ask: a 20-minute demo. The list filters to 3–10 clinicians, so solo
clinicians aren't on it. See the owner question at the end for solos who reach a `/watch/` page
from another list.

### Don't say (this kit)

The shared rules, plus, from script (a): that Stream "updates the chart automatically" or
"remembers everything" (older primary care copy); any time figure for pre-charting; the follow-up
task list, which pulls toward plan tracking.

**Source for each claim:** A&P filed under its problem, every plan in order with who wrote each
one, same view for the covering clinician: script (a) and `/longitudinal-patient-tracking/`.
Record/project and "doesn't transfer": the same two. Works alongside any EHR: `faqs.ts` limits
group. 20 minutes: `/book-demo/`.

---

## Kit: membership and DPC practices, the relationship you carry

**For Owen:** HubSpot `clinician_type` = `dpc` · Loom key `dpc` · page `/watch/dpc/`

### Who, and how they're sorted

Spec #1616 (b), row 2: direct primary care, membership and concierge practices, by practice model
on the website. Only row 1 (SNF / LTC as the main work) beats it. A pediatric DPC gets this kit:
it hears about the relationship, not the well visits.

### Lead problem

A long relationship carried in your head, which doesn't transfer.

### Video

Script (b), "Six years with one patient", `video-scripts.md`. **Status: not recorded.** Loom key:
`dpc`.

### `/watch/dpc/` page copy

- **`<title>`:** Six years with one patient | Stream
- **Meta description:** A short video from Jake Kantrowitz, MD, for membership practices: every
  plan you've written for a problem, in order, with a Recap alongside. Works alongside any EHR, or
  on its own.
- **H1:** Six years with one patient.
- **Under the video:** Stream files each visit's Assessment and Plan under its problem, so you walk
  into the long visits already knowing where you left off, including with the patient you last saw
  eight months ago. Your EHR keeps the record; Stream keeps the project.
- **Button:** Book 20 minutes → `/book-demo/`
- **More link:** "More on Stream for membership practices" → `/for/dpc/`. D12: its proof strip
  says "HIPAA Compliant", its FAQ says "fully HIPAA compliant", and it has an "Automatic Task
  Tracking" cell ("nothing falls through between visits"). Vera also found outside-record filing
  stated as done, and a HIPAA item in the hero.
  **Recommended:** "How the problem view works" → `/longitudinal-patient-tracking/`, once
  `claude/marketing-lpt-filing` merges.

### Email lines

- **`{practice_type_line}`**, *new, for Vera* (today DPC shares the primary care line): In a
  membership practice, that's the relationship you built the practice around, and most of it lives
  in your head.
- **`{clinician_type_plural}`:** membership practices.
- **Video sentence:** I recorded a short video on what that looks like for membership practices:
  https://www.riverrecords.ai/watch/dpc/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e1
  Or just reply.
- **Email 2**, *new, for Vera.* Two versions; Owen picks from the card. Many DPC practices are one
  clinician, and a new-partner question to a solo practice is a question about a partner they
  don't have.

  **(i) Practice with more than one clinician, or hiring one:**

  > Hi {first_name},
  >
  > One question I should have led with: when a new partner joins and picks up a patient you've carried for six years, how do they find your plan for her diabetes? Usually it means reading years of notes.
  >
  > In Stream, each visit's Assessment & Plan is filed under its problem, from the first visit you document in it. A new partner opens the same problem view you do, with who wrote each entry. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/longitudinal-patient-tracking/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e2
  >
  > If this isn't useful, tell me and I won't write again.
  >
  > Jake

  **(ii) Solo practice:**

  > Hi {first_name},
  >
  > One question I should have led with: for the patient you haven't seen in eight months, where do you find your last plan for her diabetes? Usually it's the summary at the top of an old note, and it's gone stale.
  >
  > In Stream, each visit's Assessment & Plan is filed under its problem. Open the problem and every plan you've written for it in Stream is there, in order. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/longitudinal-patient-tracking/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e2
  >
  > If this isn't useful, tell me and I won't write again.
  >
  > Jake

  Neither is about covering a partner's clinic, and neither offers a shorter visit.

### HubSpot list and the ask

`Outbound v1 – DPC`. Ask: a 20-minute demo. This list has no size filter, so it will hold solo
clinicians; see the owner question at the end.

### Don't say (this kit)

The shared rules, plus, from script (b): time saved, more patients or a bigger panel (an offer to
shorten visits reads as undoing the practice); coding or HCC capture (on `/for/dpc/`, but a
different pitch). Don't present Recap as a button you press; it appears when you open the problem.

**Source for each claim:** A&P filed under its problem, every plan in order, Recap alongside, works
alongside any EHR "or on its own", the new partner, the eight-month patient: script (b). Living
problem list: `/for/dpc/` and script (b). Same problem view with who wrote each entry: script (a)
and `/longitudinal-patient-tracking/`. Record/project: `/longitudinal-patient-tracking/`.

---

## Kit: pediatrics, the history a family assumes you remember

**For Owen:** HubSpot `clinician_type` = `pediatrics` · Loom key `pediatrics` · page
`/watch/pediatrics/`

### Who, and how they're sorted

Spec #1616 (b), row 4: pediatricians (NPI taxonomy `2080…`) and pediatric NPs and PAs, in
insurance-based practice. Rows 1–3 win first: a pediatric DPC gets the DPC kit, and an
integrative pediatrician gets the integrative kit.

### Lead problem

The history a family assumes you'll remember from one well visit to the next.

### Video

Script (c), "So, the speech thing we talked about", `video-scripts.md`. **Status: not recorded.**
Loom key: `pediatrics`.

### `/watch/pediatrics/` page copy

- **`<title>`:** "So, the speech thing we talked about" | Stream
- **Meta description:** A short video from Jake Kantrowitz, MD, for pediatricians: each visit
  filed under the problems it touches, so a feeding concern or a milestone question shows its
  trajectory. Works alongside any EHR.
- **H1:** "So, the speech thing we talked about."
- **Under the video:** Stream files each visit under the problems it touches, so a feeding concern,
  a milestone question or asthma gets its own block that updates at every visit where it comes up.
  Your EHR keeps the record; Stream keeps the project.
- **Button:** Book 20 minutes → `/book-demo/`
- **More link:** "More on Stream for pediatrics" → `/for/pediatrics/`. D12: "HIPAA Compliant"
  proof strip and FAQ. Two more for Vera: the page leads with well-visit tracking, which the
  script cut because it ships switched off on 1 Dec (the page phrases it as turned on per account,
  so this may be fine, but the video and the page would disagree on what leads); and its "Outside
  records, filed" cell states filing as done, where the script says practice by practice. Vera
  also found "Automatic task tracking" and "audit any row in about four seconds".
  **Recommended:** "How the problem view works" → `/longitudinal-patient-tracking/`, once
  `claude/marketing-lpt-filing` merges.

### Email lines

- **`{practice_type_line}`** (unchanged, `clinician-intro.md`): In pediatrics it's the history a
  family assumes you'll remember from one well visit to the next.
- **`{clinician_type_plural}`:** pediatricians. *New, for Vera:* "pediatric clinicians" when the
  card's credential is NP or PA.
- **Video sentence:** I recorded a short video on what that looks like for pediatricians:
  https://www.riverrecords.ai/watch/pediatrics/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e1
  Or just reply.
- **Email 2:** section 4a's version with "a child's asthma" in place of "a patient's CKD" (Vera
  approved). Nothing else changes. Link carries `utm_content=<arm>-e2`.

### HubSpot list and the ask

`Outbound v1 – Peds`. Ask: a 20-minute demo. No size filter; see the owner question on solos.

### Don't say (this kit)

The shared rules, plus, from script (c): "in my practice" (Jake is an internist); "up to date"
about a child; any well-visit tracking line until it's on for practices and Vera re-checks it; a
filed excerpt from a report (say it's summarized; filing is practice by practice). Never a real
child's name or date of birth, on screen or in a line.

**Source for each claim:** each problem gets its own block that updates at every visit where it
comes up: script (c) and `/for/pediatrics/` ("Tracks development over time"). Report summarized,
filing practice by practice: script (c). Works alongside any EHR: script (c), `faqs.ts`.
Record/project: `/longitudinal-patient-tracking/`.

---

## Kit: post-acute, the admission that started somewhere else

**For Owen:** HubSpot `clinician_type` = `post_acute` · Loom key `post-acute` · page
`/watch/post-acute/`

### Who, and how they're sorted

Spec #1616 (b), row 1, which beats every other row: attendings and medical directors whose main
work is seeing residents in SNF, LTC or on nursing-home rounds. Email the clinician, not the
facility (`outbound-engine-v1.md` section 3).

### Lead problem

Residents seen by several clinicians across shifts; what gets lost at handoff.

### Video

Script (d), "Every admission started somewhere else", `video-scripts.md`. **Status: not
recorded.** Loom key: `post-acute`.

### `/watch/post-acute/` page copy

- **`<title>`:** Every admission started somewhere else | Stream
- **Meta description:** A short video from Jake Kantrowitz, MD, for clinicians in post-acute
  care: outside records summarized on upload, and each rounding visit's plan filed under its
  problem, with who wrote each one.
- **H1:** Every admission started somewhere else.
- **Under the video:** Stream summarizes the discharge summary and outside records you upload, and
  files each rounding visit's Assessment and Plan under its problem, so whoever in your group rounds next reads
  every plan for it, in order, with who wrote each one. Your EHR keeps the record; Stream keeps the
  project.
- **Button:** Book 20 minutes → `/book-demo/`
- **More link:** "More on Stream for post-acute care" → `/for/snf/`. D12, and the worst of the
  four: "in minutes" in the hero, "Not hours. Not days. Minutes.", "Notes are done before you leave
  the room", "takes hours", "HIPAA Compliant" proof strip. It also states problem extraction from a
  discharge summary as done, where the script says practice by practice. Vera also found
  "Automatic Task Tracking", "Within a couple of minutes" and "Every open loop is captured".
  **Recommended:** "How the problem view works" → `/longitudinal-patient-tracking/`, once
  `claude/marketing-lpt-filing` merges.

### Email lines

- **`{practice_type_line}`** (unchanged, `clinician-intro.md`): With residents seen by several
  clinicians across shifts, it's the part that gets lost at handoff.
- **`{clinician_type_plural}`:** clinicians in post-acute care.
- **Video sentence:** I recorded a short video on what that looks like for clinicians in post-acute
  care:
  https://www.riverrecords.ai/watch/post-acute/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e1
  Or just reply.
- **Email 2:** section 4a's structure with the round-on-a-colleague line. The first sentence is
  from 4a; Vera checked it 28 Nov. The second-paragraph swap is in her wording:

  > Hi {first_name},
  >
  > One question I should have led with: when you round on a colleague's residents, how do you find their plan for a resident's heart failure? Usually it means decoding their notes.
  >
  > In Stream, each visit's Assessment & Plan is filed under its problem. Whoever in your group rounds next opens the same problem view, with who wrote each entry. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/longitudinal-patient-tracking/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e2
  >
  > If this isn't useful, tell me and I won't write again.
  >
  > Jake

### HubSpot list and the ask

`Outbound v1 – Post-acute`. Ask: a 20-minute demo, which is also the SNF page's ask. Don't add the
trial.

### Don't say (this kit)

The shared rules, plus, from script (d): "in minutes", "before you leave the room", "reads it so
you don't have to" (all on `/for/snf/`, all time claims); the chart "gets smarter"; referral or
inter-facility tracking (coming soon on the page); extracted problems, unless Jake has confirmed
outside-record filing is on for the practice being shown. Nothing that implies how long
processing takes.

**Source for each claim:** upload and summary, filing practice by practice, A&P filed under its
problem, whoever rounds next reads every plan with who wrote each one, works alongside any EHR:
script (d). Record/project: `/longitudinal-patient-tracking/`. Round-on-a-colleague line:
`outbound-engine-v1.md` section 4a.

---

## Kit: integrative and complex chronic, the chart that arrives before the patient

**Draft, 29 Nov 2026. Penn, for Vera and the owner.** Email lines only: no video, so no `/watch/`
page and no video arm.

**For Owen:** HubSpot `clinician_type` = `integrative` · no Loom key · no `/watch/` page

### Who, and how they're sorted

Spec #1616 (b), row 3: an integrative focus, in adults or children. On the practice site that
usually reads as integrative board certification or fellowship, or a stated focus on complex,
multi-system chronic illness (mast cell disease, dysautonomia, long COVID, PANS/PANDAS). Rows 1–2
win first: one whose main work is SNF or LTC rounds gets the post-acute kit, and one on a
membership or concierge model gets the DPC kit. An integrative pediatrician gets this kit, not the
pediatrics kit (row 3 beats row 4). *For the owner:* many integrative practices are cash-pay or
membership, so some of the Dallas integrative practices in the 29 Nov test (`prospecting-pipeline.md` section 1c) may sort to DPC under row 2. That's the spec's rule;
Owen applies it as written. The signals listed above are Penn's reading of `/for/complex-chronic/`,
not the spec's wording.

### Lead problem

The intake: years of outside records from many subspecialists, each of whom saw one system, or a
decade of evaluations, school reports and therapy notes for a child (`outbound-engine-v1.md`
section 3, `/for/complex-chronic/` hero and step 01). It leads email 1 through the problem line.
The product half stays as narrow as the shared rules: Stream summarizes what you upload, and filing
it under problems is something we're turning on practice by practice.

### Email lines

- **`{practice_type_line}`** (unchanged, `clinician-intro.md`): With patients who come to you after
  a dozen specialists, that picture is most of the work.
- **`{clinician_type_plural}`:** not used. With no video, there's no video sentence.
- **Email 1:** section 4a's body as it stands, with the line above. Subject *The list you keep by
  hand*. Both test arms get the same email, because there's no video arm. The one link is
  section 4a's `/book-demo/` link, tagged
  `https://www.riverrecords.ai/book-demo/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e1`.
  *For the owner:* section 3 says the integrative email links to /for/complex-chronic/. Email 1
  links to /book-demo/ instead until that page stops stating filing as done; email 2 carries the
  page link (held). Recommendation: keep it this way.

  > Hi {first_name},
  >
  > {history_line} {personal_line}
  >
  > Most good clinicians I know keep each patient's problems, plans and loose ends by hand, in their notes. It works. It doesn't scale past the patients you remember, and it doesn't transfer: a partner covering for you starts from scratch. With patients who come to you after a dozen specialists, that picture is most of the work.
  >
  > Your EHR keeps the record. Stream keeps the project. It's an AI scribe that files each visit under the problems it touches, so every plan for a problem is there, in order, when you open it in Stream. It works alongside any EHR.
  >
  > If that sounds familiar, I'd value 20 minutes: https://www.riverrecords.ai/book-demo/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e1 Or just reply.
  >
  > If this isn't useful, tell me and I won't write again.
  >
  > Jake

  *For the owner (T1):* an integrative prospect assigned to arm B still gets this no-video email,
  so these sends can't count toward T1. Count them separately in the test log, as the variants
  are. With most of the 26 qualified practices in the 29 Nov test from the Dallas integrative search (17 of 26, `prospecting-pipeline.md` section 1c), T1 would otherwise be mostly arm A in
  disguise. *Recommendation:* keep the arm on the card and in `utm_content` for T2 and T3, and
  leave integrative out of the T1 counts.

- **Email 2, day 4, same thread.** **Held** (see "Hold: integrative email 2" in the variants
  section): it links to `/for/complex-chronic/`, which states filing as done. Two versions; Owen
  picks from the card, as in the DPC kit. The second paragraph is the integrative paragraph Vera
  passed in the variants section, with this kit's tag. The pass-along variant embeds whichever
  version is used here.

  **(i) Practice with more than one clinician, or hiring one:**

  > Hi {first_name},
  >
  > One question I should have led with: when a new partner picks up a patient you've carried for a decade, how do they find your plan for their workup? Usually it means reading years of notes.
  >
  > In Stream, each visit's Assessment & Plan is filed under its problem, so you can open a problem and read every plan you've written for it in Stream, in order, whether the patient is an adult or a child. Stream also summarizes the outside records you upload; filing their contents under problems is something we're turning on practice by practice. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/for/complex-chronic/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e2
  >
  > If this isn't useful, tell me and I won't write again.
  >
  > Jake

  **(ii) Solo practice:**

  > Hi {first_name},
  >
  > One question I should have led with: for the patient you see a few times a year, where do you find your last plan for their workup? Usually it's the summary at the top of an old note, and it's gone stale.
  >
  > {the same second paragraph as (i), with the same link}
  >
  > If this isn't useful, tell me and I won't write again.
  >
  > Jake

  **Fallback link (Vera's suggestion):** if the owner wants email 2 out before
  `/for/complex-chronic/` is fixed, swap the link for
  `https://www.riverrecords.ai/longitudinal-patient-tracking/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-e2`
  and change nothing else. That page is under the D12 hold too (it states filing as done until
  `claude/marketing-lpt-filing` merges), so the fallback only helps once that merges. Its title
  says "for Primary Care", the snag noted under D12. It doesn't say "adult or child" or lead with
  outside records, so it's the weaker page for this reader, but it's a clean one.

### HubSpot list and the ask

`Outbound v1 – Integrative`. Ask: a 20-minute demo, in both emails. Don't use the
`/for/complex-chronic/` trial button as the ask: the email asks for 20 minutes, and the page's
"Talk to a clinician first" button goes to `/book-demo/`. Section 3 doesn't give this list a size
filter, so solo clinicians will be on it; the owner question on solos applies.

### Don't say (this kit)

The shared rules, plus, from `/for/complex-chronic/` and the site's rules for it:

- **Any time saved, and anything that shortens a visit.** Not "in seconds" (step 02), not "two
  lines instead of twenty pages" (step 01). The argument, if one is needed, is that Stream protects
  the time spent thinking: re-reading, re-deriving, hunting for a decision already made.
- **Outside-record filing as done:** no "files the relevant pieces under the right problem", no
  "turns the box of records into a problem list", no "becomes a problem list you can read before
  the first visit". Summarizing an upload is fine; filing is "something we're turning on practice
  by practice".
- **Plans beyond what Stream holds:** always "in Stream" or "from the first visit documented in
  Stream", never the patient's whole history or the outside clinicians' plans.
- **Step 03, "Nothing falls through a long interval":** it implies each pending lab, requested
  record and follow-up is tracked to completion, which is plan item tracking, early access, and the
  shared rules keep it out.
- **Interpreting results or knowing the field's frameworks:** no mediator panels, consensus
  criteria or scoring. The page's limits section says Stream does none of it; don't contradict it
  by implication.
- **Their EHR by name** (MDHQ, Cerbo, Charm, Elation). The card keeps the EHR for context only.
- **Coding or ICD/CPT suggestions:** a different pitch, and these practices may not bill insurance.
- **Adult-only nouns.** "Patient" covers both; never "your adult patients" or a line about a
  subspecialist panel that leaves out the therapy notes and school reports of a child's chart.
- **The referral story or the testimonial.** No customer names, practices or quotes, and the
  network the first client came through stays out.
- **A diagnosis list in Jake's voice** (MCAS, POTS, hEDS). Use a condition only when the card shows
  the practice names it, and then only in `{personal_line}`.

**Source for each claim:**
- Email 1, record/project, doesn't scale or transfer, files each visit under the problems it
  touches, every plan in order when you open it in Stream, works alongside any EHR: section 4a
  (Vera-checked 24 Nov), `index.astro`, `/longitudinal-patient-tracking/`, `faqs.ts` limits group.
- "After a dozen specialists": `clinician-intro.md`; `/for/complex-chronic/` step 01 ("the stack
  from a dozen prior clinicians").
- Every A&P for a problem, in order, in Stream: `/for/complex-chronic/` step 02 ("view every
  Assessment & Plan you have written for it, in order").
- Adult or child: `/for/complex-chronic/` hero ("Adults and children reach you") and the third FAQ.
- New partner inheriting a patient carried for a decade: `/for/complex-chronic/` step 02 aside
  ("how a new partner inherits a patient you have carried for a decade").
- Outside records summarized on upload: `/for/complex-chronic/` step 01 ("Stream summarizes what
  arrived"). Filing practice by practice: the shared rules (`document_excerpts` dark in ai-scribe),
  not the page, which states it as done.
- "What Stream doesn't do": `/for/complex-chronic/` limits section ("What Stream does not do").
- 20 minutes: `/book-demo/`.

---

## Variants: when the address isn't the clinician's

**Draft, 29 Nov 2026. Penn, for Vera and the owner.** At about 10 of 25 qualified practices the only
address is a role inbox (info@, hello@, office@, frontdesk@), a named practice manager or operations
lead, or a contact form. These are two variants of email 1, and of email 2 where it changes. The
shared rules above bind every line. Footer as section 4a.

**Solo practice, role inbox only:** the clinician probably reads it, so send the clinician's email 1
with their name, not the pass-along.

**Post-acute:** use a variant only for the clinician's own medical group. Never a facility's front
desk or administrator (section 3: email the clinician, not the facility).

**Contact form:** use the pass-along. Owen drafts the text; the owner pastes it in. If the form caps
length, drop `{personal_line}` first.

**Fields both variants add:**

| Field | Filled from | If nothing true is on the record |
|---|---|---|
| `{clinician_name}` | The practice's own team page only, as it writes the name ("Dr. Reyes") | No variant: don't email |
| `{first_name}` (manager only) | The manager's name on the practice's site | "Hi," with no name |

**Links and the test.** One link per email, as in the kits. Tag them `utm_content=<arm>-pa-e1` and
`<arm>-mg-e1` (and `-e2`), so these replies stay out of the T1 counts: the reader isn't the
clinician the arm was assigned to. *For the owner:* count them separately in the test log.

**Email 3 isn't sent in either variant.** It's written to someone who keeps the list by hand. Two
emails to an inbox that isn't the clinician's is enough. *Recommendation, for the owner.*

### Variant 1: pass-along (role inbox or front desk)

The person who opens it doesn't have to read, judge or answer it. The note below the line is the
clinician's email 1, short enough to forward as is.

**Subject:** A note for {clinician_name}
**Preview:** Short, from one physician to another. Fine to forward as is.

> Hi,
>
> I'm Jake Kantrowitz, an internist and co-founder of River Records. Could you pass the note below to {clinician_name}? It's short and fine to forward as is. If that's not how your office handles mail like this, just delete it.
>
> Thank you,
> Jake
>
> ---
>
> Hi {clinician_name},
>
> {personal_line} Most good clinicians I know keep each patient's problems, plans and loose ends by hand, in their notes. It works. It doesn't scale past the patients you remember, and it doesn't transfer: a partner covering for you starts from scratch. {practice_type_line}
>
> Your EHR keeps the record. Stream keeps the project. It's an AI scribe that files each visit under the problems it touches, so every plan for a problem is there, in order, when you open it in Stream. It works alongside any EHR.
>
> If that sounds familiar, I'd value 20 minutes: {link} Or just reply.
>
> If this isn't useful, tell me and I won't write again.
>
> Jake Kantrowitz, MD, PhD

`{link}` is the kit's email 1 link for the arm (the `/watch/` page sentence, or `/book-demo/`), with
`utm_content=<arm>-pa-e1`. `{personal_line}` is about the clinician, from the practice's site.

**Email 2, day 4, same thread:**

> Hi,
>
> One short follow-up for {clinician_name}, in case the first note didn't reach them. Again, fine to forward as is or to delete.
>
> Jake
>
> ---
>
> Hi {clinician_name},
>
> {the kit's email 2, from "One question I should have led with" through "I won't write again."}
>
> Jake

The kit's email 2 link carries `utm_content=<arm>-pa-e2`. Same D12 hold as the kits: no email 2
before `claude/marketing-lpt-filing` merges.

**Per-kit lines (pass-along).** The note is the clinician's, so each kit's own lines carry over.

| Kit | `{practice_type_line}` | Email 2 |
|---|---|---|
| Primary care | The kit's line, unchanged | Section 4a, CKD |
| DPC | The DPC kit's new line | DPC kit (i) or (ii), by practice size |
| Pediatrics | The kit's line, unchanged | Section 4a, "a child's asthma" |
| Post-acute | The kit's line, unchanged | Post-acute kit, round-on-a-colleague |
| Integrative | `clinician-intro.md`: With patients who come to you after a dozen specialists, that picture is most of the work. | See below |

**Integrative email 2 (both variants link here).** *New, for Vera.* The note's second paragraph:

> In Stream, each visit's Assessment & Plan is filed under its problem, so you can open a problem and read every plan you've written for it in Stream, in order, whether the patient is an adult or a child. Stream also summarizes the outside records you upload; filing their contents under problems is something we're turning on practice by practice. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/for/complex-chronic/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-pa-e2

Its question line: "when a new partner picks up a patient you've carried for a decade, how do they
find your plan for their workup? Usually it means reading years of notes." For a solo practice, use
the DPC (ii) shape: "for the patient you see a few times a year, where do you find your last plan for
their workup?"

**Claims (pass-along)**, each already made elsewhere: record/project, doesn't scale or transfer,
files each visit under its problems, every plan in order, works alongside any EHR: section 4a and
`/longitudinal-patient-tracking/`, `faqs.ts`. Integrative: every A&P for a problem in order, adults
and children, a new partner inheriting a patient carried for a decade: `/for/complex-chronic/`
(steps 01–02, hero). Outside records summarized, filing practice by practice: shared rules and
`/for/complex-chronic/` step 01 (which states filing as done; the email says practice by practice).

### Variant 2: manager (practice manager, administrator, operations lead)

Often the buyer in a small practice. It leads with two jobs a manager owns: getting outside records
to the right patient and clinician, and making sure a covering or new clinician can pick up a
patient. No video arm: the scripts are written to clinicians, so the link is always `/book-demo/`.

**Subject:** Outside records, and picking up a colleague's patients
**Preview:** Your EHR keeps the record. Who keeps the rest?

> Hi {first_name},
>
> We haven't met. I'm an internist and I co-founded River Records. {personal_line}
>
> Two jobs usually land on whoever runs the practice: getting each outside fax to the right patient and the right clinician, and making sure a clinician who is covering, or new, can pick up a patient's plan. {practice_type_line}
>
> Stream is an AI scribe that files each visit under the problems it touches, so a covering or new clinician opens the same problem view as the patient's usual clinician, with who wrote each entry, from the first visit documented in Stream. It works alongside any EHR, with no integration project: the note pastes in. Stream Inlet, our add-on for faxes and outside records, summarizes each one, matches it to a patient for your front desk to confirm, and assigns a clinician to review it.
>
> If either is on your list, I'd value 20 minutes: https://www.riverrecords.ai/book-demo/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-mg-e1 If it's {clinician_name}'s call, forward this to them, or just reply.
>
> If this isn't useful, tell me and I won't write again.
>
> Jake

`{personal_line}` is about the practice or the person's role there, never the person otherwise.
About 130 words with every field filled; if it runs over, drop `{practice_type_line}` first.
Solo practice with a manager: drop `{practice_type_line}`; the fax half still stands.

**Email 2, day 4, same thread:**

> Hi {first_name},
>
> One question I should have led with: when a clinician is out and a colleague sees their patient, how does the colleague find the plan for {condition}? Usually it means reading back through notes.
>
> In Stream, each visit's Assessment & Plan is filed under its problem. The covering clinician opens the same problem view, with who wrote each entry. This page lays it out, including what Stream doesn't do: https://www.riverrecords.ai/longitudinal-patient-tracking/?utm_source=outreach&utm_medium=email&utm_campaign=outbound-v1&utm_content=<arm>-mg-e2
>
> If this isn't useful, tell me and I won't write again.
>
> Jake

Same D12 hold: not before `claude/marketing-lpt-filing` merges.

**Per-kit lines (manager).** *All new, for Vera.*

| Kit | `{practice_type_line}` | `{condition}` in email 2 |
|---|---|---|
| Primary care | In a group, that's every covering shift and every new hire who inherits a panel. | a patient's CKD |
| DPC | In a membership practice, members expect whoever they see to know their history, including a clinician who just joined. | a member's diabetes |
| Pediatrics | In pediatrics, a family expects whoever sees their child to know the history, whichever clinician is in that day. | a child's asthma |
| Post-acute | With residents seen by several clinicians across shifts, every admission arrives with outside records and the handoff is where things get lost. | a resident's heart failure ("when a colleague rounds on another's residents") |
| Integrative | With patients, adults and children, who arrive after years of subspecialists, the records come before the patient does, and a new partner inherits patients carried for a decade. | Email 2 links to `/for/complex-chronic/` instead: "how does a new partner find the plan for a patient's long workup?", then the integrative second paragraph above, with `<arm>-mg-e2` |

**Claims (manager)**, each already made on a product page:
- Each visit filed under its problems; a covering or new clinician opens the same problem view with
  who wrote each entry: `/longitudinal-patient-tracking/` ("The handoff is where it shows"), section 4a.
- Faxes and uploads summarized, matched to a patient for the front desk to confirm, assigned to a
  clinician to review: `/intake/` (steps 03 and 05: "Front-desk staff see each document beside
  Stream's proposed match, confirm it or create the patient, and assign the reviewing clinician").
- Inlet named as an add-on (price kept out by the shared rules): /pricing/ ("Stream Inlet, the fax and records intake add-on"; metered on top of Stream Pro).
- Works alongside any EHR, no integration project, the note pastes in:
  `/longitudinal-patient-tracking/` ("What Stream is not"), `faqs.ts`.
- Post-acute "every admission arrives with outside records": post-acute kit, script (d).
- Integrative line: `/for/complex-chronic/` (hero "chart arrives before they do", step 02 new partner).
- DPC and pediatrics lines: no product claim; DPC kit email 2 (i) and `/for/pediatrics/` for the framing.

**Kept out of the manager variant on purpose:** the practice task list on
`/features/task-management/` (it pulls toward plan item tracking, early access, and the primary care
kit already rules out the follow-up task list); Huddle's HCC flags (a coding pitch); Inlet's price;
outside-record filing under problems as done.

**Vera, 29 Nov 2026: FAIL on round 1 of this section; her fixes applied (Inlet named as an
add-on, "no integration project" moved to the scribe sentence, "in Stream" and "from the first
visit documented in Stream" added). Vera, 29 Nov 2026: PASS on the second read**, with
integrative email 2 still held (see Hold below).

**Hold: integrative email 2, the kit's and both variants'.** It says outside-record filing is turned on practice
by practice, but `/for/complex-chronic/` says filing is done (hero, step 01, feature cell, FAQ),
while `document_excerpts` is dark in ai-scribe. Don't send it until that page says practice by
practice, and add `/for/complex-chronic/` to D12 (its HIPAA trust items and trial-first button).
Owner question. The kit's email 2 gives a `/longitudinal-patient-tracking/` fallback link; that
one waits on D12 (`claude/marketing-lpt-filing`) instead. **Also before the manager variant goes out:** the owner confirms the Inlet fax
catalog is synced to Stripe in prod (ai-scribe fax-billing-inlet-connect brief).

## Owner question: solo clinicians and a page with one button

The spec (#1616 (b)) and section 3 say a solo clinician's ask is the trial, not a demo. Every
`/watch/` page has one button, Book 20 minutes, and every script ends on it. The PC list filters
solos out; the DPC and Peds lists don't, and DPC especially will be full of them.

Options: (1) a trial button on the page for solos, which breaks one page, one ask; (2) route solos
to the no-video arm with the trial as email 1's link, which breaks the T1 split, because arms are
assigned before research and size is only known after it; (3) keep Book 20 minutes for everyone in
v1.

**Recommendation: (3).** A solo clinician who books 20 minutes can start the trial on the call, and
a solo who replies gets the trial link in Jake's answer. It keeps the test clean and the scripts
true. Revisit after the first month if solo replies show the call is the obstacle.

## Not in these kits

- **A video and `/watch/` page for integrative / complex chronic** (`integrative`). Its kit above
  is email lines only: email 1 is section 4a with the `clinician-intro.md` line, and email 2
  links to `/for/complex-chronic/` (held). There's no script in `video-scripts.md` for it, so it
  has no video arm. If one is ever recorded: never time saved, adult and paediatric, outside
  records first.
- **`other`:** no kit and no outbound list.
- **Stream's onboarding half** (spec #1616 (c), engineering's): kit visit types and the
  first-login proposals. Not built, and nothing here depends on it.
