# Prospecting outside Stream: the plan, and what 50 real practices showed

**Draft, 27 Nov 2026. Mara, with Quinn (research) and Lane (rules).** Nothing in here sends,
posts or contacts anyone. It builds on the outbound brief (`outbound-engine-v1.md`, PR 133) and
the privacy line (PR 134). It doesn't repeat either one.

**Summary (for a phone).**

- **Update, 28 Nov: the re-run was done early (section 1c).** On 50 practices found through
  Apollo's company search, Apollo gave a verified work email for a named person at **24 of the
  44** still in the running (55%), for 27 credits. The phone match to the NPI registry ruled out
  6. The website check is still missing, so the qualified count isn't final.
- **Not reachable yet (27 Nov).** 10–20 emailable practices a day can't be had from the free public data
  as we tried it. In a test on 50 real practices, search alone found **no usable email for any
  of them**.
- **The NPI registry is the wrong starting list.** 22 of the 50 turned out to be owned by a
  health system or a corporate group, not primary care, or not operating.
- **The test is incomplete.** This session can't open ordinary websites, so the step most
  likely to find an email, reading the practice's own site, was never tried.
- **Next:** re-run the test on Monday with three changes: start from local search and match to
  the registry by phone (your idea, section 1b), make practice websites reachable, and run the
  free tiers of two email vendors on the same practices. Then decide public sources versus a
  vendor on real numbers.
- **What to build** is unchanged by the result: a finder script, an agent that researches each
  practice, your daily approve/edit/skip list, Smartlead to send, and HubSpot as the record and the
  suppression list. Only where the emails come from is still open.

**Owner's answer, 27 Nov: "Go with your recs."** So:
- **D1:** decided on Monday's numbers, by the rule in section 5.
- **D2, D8, D9 and D10:** as recommended. **D3, 27 Nov:** "Chattanooga is fine." The re-run uses Chattanooga, TN (primary care) and Dallas, TX (integrative). Where to start sending is decided on its numbers.
- **D4:** (a) is done; `data.cms.gov` and `download.cms.gov` are allowed and reachable as of 27 Nov. (b), the "Prospect research" environment, and the free Hunter and Apollo accounts are for you to create.
- **D5:** the `do_not_contact` checkbox is yours to add in HubSpot (Settings → Properties). The session's HubSpot access can't create properties (Owen).
- **D6:** drafted as a pull request on top of PR 134. 12 months is used unless you choose otherwise; the policy and the retention job (section 3) must match. It goes to counsel before 5 Jan.
- **D7:** the ad line is added to the footer in PR 133 (its D13).
- **D11, 27 Nov:** include Dallas integrative in the re-run, and lift the referral-only rule for sending ("Lift the rule"); PR 133 is updated.
- **New, 27 Nov: start from search, then match to the NPI registry** (your idea). Section 1b; it replaces the Medicare-list re-run.

---

## 1. The 50-practice yield test

### Method

- **Source.** The public NPI registry, organization records with a primary taxonomy of family
  medicine or internal medicine, in **New Jersey and Texas**. Active,
  non-subpart records only. Names matching a hospital, health system, urgent care, specialty or
  corporate-chain list were dropped.
- **Size.** Estimated by counting individual NPI records at the same street address. An
  established practice had to count 3–10. A record registered in the last 12 months could
  count 1–10. *That count was a test-only filter. Spec #1616 now forbids it as a card's size,
  and the finder uses the website count.*
- **Sample.** Seeded random draw, 25 per state: 17 established and 8 registered in the last
  12 months. The second group tests whether the registration date finds new practices.
- **Research.** Five agents, 10 practices each, one practice at a time, the way a person would
  do it:
  - find the practice's own website;
  - check that it is independent;
  - look for a published email, without guessing addresses;
  - look for three signals: newly opened, hiring a clinician or a referral/office manager, and
    taking new patients.
- **Timing.** Each practice was timed.
- **Where the details are.** Practice-level results are outside the repo and went to the owner
  by email. This file holds counts only.

**Two limits that change how to read the numbers:**

1. **No practice website could be opened.** This cloud session's network allows only listed
   hosts. Every practice's own site was refused, so everything came from search-result
   snippets, mostly directory listings (WebMD, Vitals, NPI aggregators). The contact page, team
   page and careers page were never read. That is where a role address or a job opening would
   be.
2. **The sample is skewed by name.** The registry's API returns organizations alphabetically
   and silently stops at 1,200 per query (Quinn tested it), so the pool stopped at names starting with P (New Jersey family medicine), I (New Jersey
   internal medicine), C (Texas family medicine) and D (Texas internal medicine). **Every Texas
   practice in the sample has a name starting with A, B or C.**

### Results (n = 50)

| | Count | Notes |
|---|---|---|
| Qualified: independent primary care, operating | **17** (34%) | Texas 11, New Jersey 6. Several are tentative because there's no website to confirm them. |
| Disqualified | **22** (44%) | Health-system or large-group owned (Optum, Penn Medicine, Atlantic Health, Jefferson, St. Luke's, Advocare and others), national telehealth or employer-clinic companies, not primary care (nephrology, men's health, behavioural health), billing entities, dormant records |
| Couldn't be determined | 11 | No practice website; at most NPI aggregator or directory listings |
| Own website found in search | **0 of the 17 qualified** | The 9 websites found all belonged to disqualified practices: systems, corporate or telehealth owners, and one men's-health clinic |
| **Usable email found** | **0 of 50** | 47 none found, 3 contact form only (Optum, Penn Medicine and an employer-clinic company) |
| At least one signal, among the 17 qualified | 11 | 10 "taking new patients", read from directory listings (weak evidence); 1 newly opened |
| Hiring a clinician | 3 | None useful: national telehealth roles, or a disqualified owner |
| Hiring a referral or office manager | 0 | Not findable without reading careers pages or job boards |
| **Registered in the last 12 months (16):** genuinely new practice | **3** (about 1 in 5): 1 confirmed, 2 likely but unconfirmed; one more likely-new record was not primary care | The rest were renames and reorganizations, new entities of large groups, personal billing companies, or unclear |
| Research time per practice | median 0.3 min | Search only, typically one or two searches each (from agents' notes, not counted). A lower bound, not an estimate; reading a site would take several minutes. |

### What it means

- **The registry's practice records are stale and noisy.** Six of New Jersey's 17 established
  records are now health-system locations (Optum, Penn Medicine, Atlantic Health, Jefferson, St.
  Luke's) under their old registry names, and a seventh is part of Advocare.
  New Jersey lost 9 of its 17 established practices to the exclusions; Texas lost 4. Counting
  NPIs at an address overstates size, because it counts everyone in the building. **The finder shouldn't start from the registry.** Section 1b starts from local search instead, with Medicare's files for group size. The Doctors and Clinicians file and
  the reassignment list group clinicians by practice, give a group size, and are refreshed
  monthly from Medicare enrolment (Quinn; read through search snippets, because the session
  couldn't reach data.cms.gov). The September target-list pipeline (branch
  `claude/primary-care-target-list-mhvvgu`, never merged) already reads the Doctors and Clinicians
  file; the reassignment list would be new. Medicare's
  files likely miss practices that don't bill Medicare, probably most pediatrics and much of DPC
  (not verified at source), so those types need the registry plus a website check.
- **The registration date alone isn't a new-practice signal.** It finds about 1 genuinely new practice in 5 at best (3 of 16, two of them unconfirmed). It is still worth keeping as a *candidate* flag, because the three were among
  the best leads in the test: what looks like a physician leaving a large group to open their own
  practice (unconfirmed), a concierge clinic whose build-out shows in a state accessibility
  filing, and an apparent single-physician start-up. **None of the three had a website or an email**, which is normal
  for a practice a few months old. Their channels are phone, postal mail or a referral. Fax is
  not allowed (section 4).
- **Emails: unmeasured where it matters.** Zero from search is a real finding: snippets and
  directories don't carry practice emails. But it says nothing about what the practice's own
  site carries. Small practices often publish only a contact form or an office address. That is
  the open question, and it decides whether a vendor is needed.
- **The honest arithmetic, until Monday's re-run.** With 1 in 3 registry rows qualifying, ten
  emailable practices a day needs about 30 qualified practices (about 90 registry rows
  researched) if a third yield an email. If one in ten does, it needs about 100 qualified (about
  300 rows). Whether an agent can research that many a day with site reading is Monday's
  question. The cost is agent time, not your time, because you only see the rows that made it. **The
  number that decides it is the email yield on practice websites, which nobody has measured.**

### 1b. Search first, then the NPI registry (owner's idea, 27 Nov)

Start from what a local search finds ("family medicine in Chattanooga, TN"), then match each
result to the NPI registry. Search finds practices that are operating and have a web presence,
which are the ones likely to publish an email. The registry then supplies what search can't:
authorized official, specialty, registration date, and whether another organization shares the number.

**A probe on 27 Nov** (two searches, four registry lookups; counts only):
- **Plain web search returns mostly directories and health-system pages.** A primary care
  search in Chattanooga returned Vitals, WebMD and Zocdoc pages, two health systems' pages and
  one independent-looking practice. An integrative medicine search in Dallas returned
  directories, one health system and several small practices. **Local business listings (maps)
  should be the better source**, because each normally carries the practice's own website and
  phone. Not yet tested.
- **The registry match is what catches ownership.** The one independent-looking practice
  matched its registry record by name, with the same phone. The same name lookup also returned a
  second organization with that phone: a group registered in 2024, signed by a
  provider-enrolment coordinator. That looks like an acquisition. Search alone wouldn't have
  shown it, and a phone match on the monthly file would catch it even without a shared name.
- **Matching by name is unreliable.** One of three Dallas practices matched by name, probably because trade names differ from legal names (or the practice bills under individual NPIs). The registry's API can't search by phone, so the finder
  loads the registry's monthly file (`download.cms.gov`, reachable since 27 Nov) and looks
  phones up locally.

**Which listings service (Quinn, 27 Nov; `prospecting-data-sources.md`, update of that date).**
- **Google Places can't fill HubSpot.** Its terms, read in full, bar storing business names,
  addresses or anything else except Google's `place_id`. Use without a Google map is allowed;
  storing the results is not. A Text Search returning website and phone is about $35 per 1,000
  requests, with 1,000 free a month (price from snippets).
- **Foursquare's open places dataset can be stored.** It is free under Apache 2.0, has phone,
  website and email columns, and downloading it means giving Foursquare contact details. Its
  coverage of US medical offices is unmeasured.
- **OpenStreetMap can be stored for internal use** (ODbL); coverage of small practices is
  probably thin, not measured.
- **Yelp and Azure Maps:** not worth using (Yelp stores only an ID; Azure terms unread).

So search first stays, with **Foursquare's open data as the "maps"**: filter it by city and
medical category, then match each listing to the registry by phone. OpenStreetMap is the
supplement. Google is used only for a one-off lookup, keeping nothing but the `place_id`, and
Lane or counsel should confirm even that grey area first. From this session, OpenStreetMap's
Overpass and Nominatim services and Foursquare's API are not reachable; the dataset is hosted on
huggingface.co, also not reachable yet (D4c).

### The re-run (Monday, one session)

1. **List, search first.** 25 primary care practices in Chattanooga, from Foursquare's open places data (OpenStreetMap as a supplement), matched to the registry by phone. Plus 25 integrative practices in Dallas (D11). Nobody is emailed in a re-run; the qualified Dallas rows can later go on the `Outbound v1 – Integrative` list.
2. **Website access.** The "Prospect research" environment (D4b), so the practices' own sites
   can be read. Access to the open places data (D4c).
3. **The same research, plus the free tiers of Hunter and Apollo** on the same qualified
   practices, so public-source and vendor yield are compared on one list. This costs nothing:
   both have free tiers, and you create the accounts. Use the domain search. Lane's reading, not in the
   research file: avoid name-guessing "email finder" features, which come close to what CAN-SPAM
   calls a dictionary attack.
4. **Report** per practice: own-site email yield (named, role or form), vendor yield, verifier
   result, how many matched the registry by phone, how many the match disqualified, and minutes
   with site reading. Then D1 is decided on those numbers.

### 1c. What the re-run found (28 Nov, run early; counts only)

Practice-level results stay outside the repo. Every figure below was measured in the session
unless it says "from the docs".

**A first check: Apollo on Friday's list.** Apollo was tried on the first 10 practices of
Friday's test (all New Jersey registry records, 6 already ruled out). It found the right person
at 5 and a usable email at **none**, for 8 credits. The two addresses it called verified were at
a system-owned group and for the wrong person. Those records were bad leads to begin with, so
the re-run below is the real test.

**What changed from the plan in section 1:**
- **List source: Apollo's company search,** not Foursquare. Foursquare's data on Hugging Face
  now needs an account that has accepted Foursquare's terms, and anonymous access is
  rate-limited. `data.cms.gov` refuses this session at CMS's own edge, for both the query API
  and the file download, so Medicare's files weren't used either. Apollo's company search
  returns each practice's website, phone and any parent company, for 1 credit per page of up to
  100 companies (from the docs; matched what was charged).
- **Website reading: 2 of 44 sites at first; the other 42 later on 28 Nov,**
  from the "Prospect research" environment (D4b). Results are in "The website pass" below.
- **Hunter: not compared.** There is no account or key for it.

**The list:** 3 searches, 3 credits. In Chattanooga, 76 physician offices came back, but most were
specialists, so a second search used primary care keywords across the suburbs. The 25 kept are
family medicine, internal medicine, DPC and paediatrics. Six others were dropped on sight: a
community health centre, two system urgent cares, a university clinic, a free clinic and a
franchise. In Dallas, 115 came back for integrative and functional medicine keywords. Many were
nutritionists, chiropractors, pharmacies or studios, so 25 that look clinician-led were kept.

| | Chattanooga | Dallas | Total |
|---|---|---|---|
| Practices tested | 25 | 25 | 50 |
| Phone matched an NPI registry record | 15 | 9 | 24 |
| Ruled out | 5 | 1 | 6 |
| Apollo people search listed people at the domain | 24 | 21 | 45 |
| **Verified work email for a named person (Apollo)** | **9 of 20** | **15 of 24** | **24 of 44 (55%)** |
| Credits | | | 27 (3 searches + 24 email lookups) |

- **Ruled out:** 5 by the phone match: a children's hospital entity registered in Sept 2026 sharing a
  paediatric practice's number (it looks like an acquisition), a community health centre, an
  employer-clinic company and two chiropractors. A sixth was ruled out from Apollo's staff
  titles: it's a software company. Search alone wouldn't have caught any of them.
- **Who the 24 emails reach:** 12 owners or physicians, 10 practice managers or operations
  leads, 2 nurse practitioners.
- **Cost:** about 1.1 credits per email, and nothing for people search (from the docs, and
  checked against the balance). 10 emails a day is roughly 300 credits a month, more than the
  current allowance, so it means a paid Apollo plan. The price hasn't been checked.
- **Why the email count isn't final:**
  - 5 of the 24 addresses are on a different domain from the practice's website, so some are
    probably stale.
  - "Verified" is Apollo's own label; no independent verifier has been run.
  - Some Dallas rows may be wellness businesses rather than clinician practices.
- **The website sample (2 sites) showed why that step stays in the pipeline.** One practice
  turned out to run several clinics outside the target city, plus an employer health plan,
  probably above the size range. It also publishes a staff address on its own site. The other
  practice's domain has lapsed and now serves spam, but Apollo still lists it.
- **Gaps:**
  - The registry API stops at 1,200 records per query, and the big Dallas-area cities hit it,
    so Dallas phone matching is incomplete.
  - Email published on the practices' own sites: now measured on all 44 (below).
  - Time per practice: now timed (below).

**What it meant for D1 before the website pass** (superseded below): by the rule in section 5,
Apollo cleared the bar, and the recommendation was Apollo for both the list and the emails.

### The website pass (28 Nov, all 44; counts only)

Each practice's own site was read: home, about/team, contact and careers. Facts came from the
site only, with no search on anyone's name. Qualified means all four: operating at that
domain, independent (no health system, hospital, PE or franchise owner), clinician-led, and
3–10 clinicians on the team page. Practice-level results went to the owner in chat, not here.

| Of the 44 | Chattanooga | Dallas | Total |
|---|---|---|---|
| **Qualified** | **5 of 20** | **2 of 24** | **7 (16%)** |
| One fact missing from the site (size not shown, or clinician-led not shown) | 3 | 1 | 4 |
| Below range (1–2 clinicians) | 3 | 14 | 17 |
| Above range or multi-site | 3 | 1 | 4 |
| Not independent (part of a national medical group) | 1 | 0 | 1 |
| Wrong segment (multispecialty with surgery; wound care; a suite landlord) | 1 | 2 | 3 |
| Not operating: parked, expired, for sale, lapsed or not served | 2 | 4 | 6 |
| No website known | 2 | 0 | 2 |

The site check removed 37 of 44. Most were too small: 14 of Dallas's 24
are solo or two-person practices. Six domains Apollo listed no longer host a practice.

**Email among the 7 qualified:**

| Source | Named | Role (info@, office@) | Form only | None | Any usable address |
|---|---|---|---|---|---|
| Practice's own site | 0 | 5 | 1 | 1 | **5 of 7 (71%)** |
| Apollo (verified, named person) | 4 | — | — | 3 none | **4 of 7 (57%)** |
| Either | | | | | 6 of 7 |

- **Apollo's domains check out.** All 4 Apollo addresses at qualified practices are on the
  site's domain, or on a domain the site itself shows. Across all 24 Apollo addresses, 6 were on a
  domain other than the website's. On reading, 4 of those 6 are domains the practice's own site
  publishes, and only 2 are elsewhere (one is a tenant's business at a suite landlord).
- **No site said it doesn't give out addresses.** None was skipped for that.
- **Signals, at the 7 qualified:** 3 taking new patients, 0 newly opened, 0 hiring a clinician,
  0 hiring a referral or office manager. Across all 42 read: 8 taking new patients, 1 newly
  opened location, 4 standing careers pages with no specific clinician or manager posting.
- **Time: median 2 minutes per practice** (range 1–4, 40 sites, about 70 minutes in all). That's
  with a script rendering each page and pulling out names, credentials and addresses, so it's
  quicker than a person would be. Same median at the 7 qualified.

**What it means for D1 (section 5's rule: own-site email at about a third or more of qualified
practices means stay public-only).** On these numbers, the practices' own sites clear the bar:
5 of 7 (71%). Every one of those is a role address, though, and Apollo reaches a named owner or
manager at 4 of 7. The sample is only 7, so it's a direction, not a measurement. The
recommendation changes to:
- **The list:** Apollo's company search (3 credits for 50 practices), then the website check,
  which does most of the qualifying.
- **Emails:** the practice's own site, public-only, per D1. Don't buy an Apollo plan for
  emails yet.
- **Revisit in January.** If role addresses get no replies, buy Apollo enrichment for the named
  person, at qualified practices only. That's about 1 credit each, not 1 per practice found.
- ~~**The real limit is the list, not the email.**~~ Superseded by the size decision below.

### Re-scored with no lower size limit (29 Nov; same 44, nothing re-read)

**Decision (2026-11-29, owner):** any size of independent clinical practice qualifies, from
solo up to about 30 clinicians. The 3–10 range existed because cold calls and booked meetings
cost about $500 per meeting; at the cost of an email, a small practice isn't a loss. Still
required: operating, independent and clinician-led.

| Of the 44 | Chattanooga | Dallas | Total |
|---|---|---|---|
| **Qualified, size counted on the team page** | **9 of 20** | **17 of 24** | **26 (59%)** |
| Qualified as *likely* (size or clinic count not shown) | 4 | 0 | 4 |
| Can't tell (owner, team or clinician-led not shown) | 2 | 1 | 3 |
| Not independent | 1 | 0 | 1 |
| Not a target practice (wound care; a suite landlord) | 0 | 2 | 2 |
| Not operating, or no website | 4 | 4 | 8 |

Two of the 26 are one physician with two websites. Treat them as one practice when sending.

**Email among the 26:**

| Source | Named | Role | Form only | None | Any usable address |
|---|---|---|---|---|---|
| Practice's own site | 2 | 14 | 9 | 1 | **16 of 26 (62%)** |
| Apollo (verified, named person) | 17 | — | — | 9 none | **17 of 26 (65%)** |
| Either | | | | | **22 of 26 (85%)** |

- **All 17 Apollo addresses** are on the site's domain, or on a domain the site itself shows.
- **Signals at the 26:** 7 taking new patients, 1 newly opened location, 0 hiring a clinician
  or manager (2 general careers pages).
- **Time:** median 2 minutes per practice, unchanged.

**D1 on these numbers:** own sites give a usable address at 62%, well over section 5's third,
so emails stay public-only. Apollo adds a named person, and reaches 6 of the 10 where the site
has only a form or nothing. Enrich only those, at about 1 credit each (6 credits here). The
yield is now set by how many practices Apollo's search finds, so read more of them rather than
filtering harder. The domain check still comes first: it would have dropped 6 of 44 in seconds.

---

## 2. The pipeline

**Buy:** the record (HubSpot, already paid for) and the sending (Smartlead, recommended in PR 133, D2).
**Build:** the finder and the agent routines. **No custom CRM, sender or database.** The practice
profile, the clinician types and the kits come from the shared spec, ai-scribe #1616
(`docs/features/practice-profile-and-kits.md`, approved by the owner on 27 Nov). This plan uses
that spec; it doesn't define a second one.

**The spec's rules this plan follows:**
- **Six clinician types, by these exact slugs:** `post_acute`, `dpc`, `integrative`,
  `pediatrics`, `primary_care`, `other`. The first that fits wins, in that order. They are stored
  in a HubSpot `clinician_type` dropdown. Size is a list filter, not a type: the spec says
  3–10, and the owner widened it to about 1–30 on 29 Nov (section 1c); the spec still reads 3–10.
- **Office address, phone, fax and practice size go on the card from the practice's own website
  only, never from the NPI registry.** An NPI phone may be used to *match* a listing to a
  registry record. It is never stored: not on the card, in a report, in HubSpot or in an agent's
  transcript. Medicare's group size may narrow the list, but the card's size is the count on
  the website's team page, written "about N".
- **No open web search on a person's name.** Searches are by city and type ("family medicine in
  Chattanooga"), or by practice name, and the facts come from the practice's own site. The NPI
  registry is matched on name and state, and only one record counts as a match.
- **US only.** Every fact carries its source URL and the date it was read. Each card is labelled
  *matched*, *likely* or *not found*.
- **Handoff at signup:** only the website, NPI, type and any do-not-contact flag cross into
  Stream. Two dates come back: activated, and first note.

| Step | What | Bought or built | Where it runs |
|---|---|---|---|
| **Find** | Foursquare's open places data (OpenStreetMap as a supplement) by city and clinician type (section 1b), matched by phone to the NPI registry's monthly file for authorized official, specialty, registration date and shared numbers. Medicare's Doctors and Clinicians file gives group size, and new registrations are a second, smaller feed. Reuses the September pipeline's Medicare reader. | Built (a script) | **A private repo** (ai-scribe or a new one), never this public repo. Writes new practices to HubSpot as companies. |
| **Qualify** | Rules in the script (health-system names, subparts, parent organizations, clinicians who also bill under a large group), then the agent's website check. Drop customers, open deals and do-not-contact. | Built | Script, then agent |
| **Enrich** | The practice's website, the email on it (or a vendor's, per D1), and the office phone and fax from that website (never from NPI). Verify the email (Reoon or MillionVerifier, a few dollars per thousand). | Agent, plus a verifier (bought) | Research session that can open websites |
| **Research** | The research card from PR 133 (section 2), following spec #1616 (the type slug, website-only address/phone/fax/size, no search on a person's name), plus the signals: newly opened, hiring a clinician, hiring a referral or office manager, taking new patients. Each with a source link. One personal line. | Agent | Same session; card stored on the HubSpot record |
| **Approve** | One list a day on your phone, approve, edit or skip per row (D2) | — | Gmail draft to you only (PR 133's design) |
| **Send** | Three-email sequence for the clinician type, from stream- or chart-riverrecords.com | Smartlead (bought) | You upload the approved rows (D9 says when that could be automatic) |
| **Reply** | Replies land in your inbox. Opt-outs are suppressed the same day in HubSpot and Smartlead's block list. | Bought, plus Owen's sweep | — |
| **Learn** | `test-log.md`, weekly, counts only | — | This repo |
| **Hand off** | When a prospect signs up, the HubSpot card goes one way into Stream's setup, per the shared spec | Spec in ai-scribe | — |

**Signals, ranked by what the test showed:**

1. **Newly opened.** Strongest and rarest. Find candidates with a new NPI registration and
   confirm them with Medicare's reassignment data (clinicians moving from another group). Most
   have no website yet.
2. **Hiring a clinician or a referral manager.** Not findable from search snippets. Needs the
   practice's careers page (website access) or a job-search API. SerpApi's Google Jobs and
   JSearch both have free tiers of about 200–250 searches a month (Quinn; prices from
   snippets). Never Indeed or LinkedIn directly: both terms bar automated access. Add it in
   week 3, after the basics work.
3. **Taking new patients.** Common and cheap, but weak: directories state it by default. Use it
   only to break ties.

---

## 3. Build order

1. **Before any email goes out (by 5 Jan):**
   - The HubSpot `do_not_contact` property (D5) and the four card properties from PR 133.
   - The privacy paragraph for prospects (D6).
   - The ad-identification line in the sequence (D7).
2. **Mon 30 Nov: the re-run** (section 1). It decides D1.
3. **Finder v1** in the private repo: search first (section 1b), primary care, monthly, writing to HubSpot. Smaller than
   it sounds, because it reuses the September pipeline; not estimated. Needs D4 and D8.
4. **Research routine:** a skill that takes N practices from HubSpot, researches each one, and
   writes the card. Built on the signup researcher (`signup-researcher` in ai-scribe), so the
   cards are one kind of card.
5. **Daily list:** Owen's morning batch to you, as designed in PR 133.
6. **Send:** Smartlead, manual upload. Warm-up starts 1 Dec (PR 133), so the first send is 5 Jan.
7. **Replies and suppression:** Owen's sweep reads replies; opt-outs are set the same day.
   **Retention:** a monthly job that deletes prospect records in HubSpot and Smartlead (and the daily Gmail batches) 12 months after the last message
   (or after creation if never emailed), keeping only `do_not_contact` emails. **For a prospect
   who signs up** (spec #1616, D6): the card's prospect-only fields (signals, notes) are deleted
   within 30 days of signup; the contact and the two dates are kept for the account's life plus
   12 months; do-not-contact is kept indefinitely. It must exist before 5 Jan, because the
   privacy paragraph promises it.
8. **Weekly test log.**
9. **Job signals** (SerpApi free tier), week 3.
10. **Automatic loading of approved rows** (D9), not before February.

The four clinician-type kits move to Monday. Pediatrics and DPC need the
registry-plus-website path, because Medicare's files likely miss most of them.

---

## 4. The rules (Lane; not legal advice)

The full table with sources is in ai-scribe, `docs/research/prospecting-data-sources.md`.

- **Cold email is allowed** under CAN-SPAM with accurate headers, an honest subject, a postal
  address, a working opt-out honoured within 10 business days, and **a clear identification
  that the email is an advertisement**. The PR 133 sequence has the address and the opt-out.
  **It doesn't have the identification** (D7). $53,088 per email.
- **"Reply unsubscribe" is a valid opt-out.** The law names a return email address as a
  mechanism.
- **No fax outreach, ever.** An unsolicited fax advertisement is banned without an existing
  business relationship. A listing in NPPES isn't one. $500–1,500 per fax, and recipients
  can sue (private right of action). Since a 2025 Supreme Court decision, assume online fax counts
  too.
- **Phone:** not researched; Lane to check before anyone calls.
- **Email collection:**
  - No automated harvesting from websites. A person, or an agent working one practice at a
    time, reads the page.
  - Skip any site with a "we don't give out addresses" notice.
  - No tools that guess name@domain combinations.
  - Harvesting alone isn't a violation. It turns any other slip into treble damages.
- **NPPES data** is public, with no marketing restriction that Quinn could find. Medicare's
  files are public-domain government data, but data.cms.gov says some datasets may carry
  license agreements, but data.cms.gov says some datasets may carry license agreements. Its terms page is reachable since 27 Nov but renders only in a browser, so it is still unread. Read it before the finder ships.
- **State privacy laws:** California is the only one that covers people at work. Its law
  applies only above thresholds River Records appears not to meet; counsel to confirm (ad pixels
  count as "sharing"). Data-broker laws need a sale, except Texas, whose revenue tests we don't meet.
  Counsel to confirm Texas.
- **Privacy policy.** The "Professional Information from Public Sources" paragraph in PR 134 (not yet
  merged) says we keep no email address found in public sources. That stays true for account
  holders, but prospecting does keep them. It needs a separate paragraph for prospects (D6).
  Lane's draft:

  > **Prospective customers.** If you are a clinician or practice we think Stream could help, we
  > may contact you about it. To do that we keep a short business profile: your name,
  > credential, specialty and NPI; your practice's name, address, phone, fax and website; a work
  > email address your practice publishes, or that we get from a commercial business-contact
  > provider; and public signals such as job postings or whether you are taking new patients.
  > Our sources are the NPPES NPI Registry, Medicare's public provider data, your practice's
  > website and, possibly, a commercial data provider. We use this only to contact you about
  > Stream, and we do not sell or share it. If we hear nothing back, we delete it within 12
  > months of our last message, keeping only your email on a do-not-contact list if you opt
  > out. To opt out or ask for deletion, reply "unsubscribe" or email hello@riverrecords.ai.

  The version in the pull request on top of PR 134 corrects this draft: it names the services
  that hold the data for us instead of "we do not sell or share it", lists the research notes and
  email outcomes it keeps, and starts the 12 months at creation for anyone never emailed. That
  version governs.

  The PR 134 paragraph already opens with "When a Stream account is created for you", so each
  paragraph covers one group.

---

## 5. Owner decisions

| # | Decision | Recommendation |
|---|---|---|
| D1 | **Emails: public sources only, or a vendor** | **Decide after Monday's re-run.** If the practices' own sites give a usable email for at least about a third of qualified practices, stay public-only. If not, buy **Hunter Starter** ($49/month, monthly, 2,000 credits; price from snippets, check before paying), with Apollo's free tier as the comparison. Not Definitive Healthcare (quote-only, estimated $25k–60k a year) or IQVIA OneKey (quote-only, built for pharma). Not bought lists (not researched; registry records already go stale, as the test showed). Doximity doesn't sell its data. |
| D2 | **The approval model** | **One list a day, approve, edit or skip per row**, as PR 133 designed: a Gmail draft to you only, with each card above its email. Up to 10 rows a day in the first month. New here: approving a row also sets a HubSpot property, which becomes the only thing that lets a row be sent. Approval by rule ("send every row that meets X") only after two months, and only if you rarely skip. |
| D3 | **Where to start** | **Independent primary care, any size up to about 30 clinicians, Texas.** **Decision (2026-11-29):** the owner removed the lower size limit and set the ceiling at about 30 (section 1c). In the test, Texas kept 11 of 25 practices through the exclusions and New Jersey kept 6, because so much of New Jersey primary care is now system-owned. The Texas sample covers names A–C only, so Monday's re-run is the first check; revisit, and add a second state, after the first month. |
| D4 | **Network access for research** | **Yes, two changes.** **(a) Done 27 Nov.** Allow `data.cms.gov` and `download.cms.gov` in this environment, so the finder can read Medicare's files and the registry's monthly file. (b) A separate personal environment, "Prospect research", whose network can open any website. Only the research routine uses it, because practice websites can't be listed in advance. You create (b) in Settings; the session tools can only add named hosts. **(c)** Allow `huggingface.co` and `overpass-api.de`, for Foursquare's open places data and OpenStreetMap (section 1b). |
| D5 | **A do-not-contact property in HubSpot** | **Yes.** Owen found none. Today only 8 contacts carry HubSpot's own unsubscribe flag (Owen), probably because almost nothing is sent through HubSpot marketing email. A "please stop" reply to a one-to-one email would otherwise never be recorded. One checkbox, `do_not_contact`, set the same day, and checked before every batch. |
| D6 | **The privacy paragraph for prospects** | **Yes, before 5 Jan**, with Lane's draft in section 4. **Choose the retention period**; 12 months is in the draft, and the policy and the practice must match. Have counsel read it with the items in section 4. |
| D7 | **An ad-identification line in the three emails** | **Yes.** CAN-SPAM requires one and the sequence has none. Suggested footer line, for counsel: "This is a sales email from River Records." It goes in the footer, so the body still reads as one person writing to another. |
| D8 | **Where the finder runs** | **ai-scribe** (private), as `tools/prospecting/`, or a new private repo. Never this public repo: its Actions logs are public, and a prospect list must not end up in one. Move the September pipeline there; it holds code, no data. |
| D9 | **When approved rows load into Smartlead automatically** | **Not before February.** It would take three things: a Smartlead API key saved as a network secret; a loader that adds only rows carrying your approval property; and a change to the team's rule from "never sends" to "loads only rows you approved by name". That is sensible after four weeks of manual sending with bounces under 2%, no spam complaints, and every opt-out suppressed the same day. Until then you upload the CSV yourself, once a day. |
| D10 | **Postal letters to new practices** | **Optional, try 5 in January.** The three likely-new practices in the test (one confirmed) had no email, and fax is out. CAN-SPAM and the fax rules don't apply to a letter. A short signed letter to a physician who just opened their own practice is the channel that fits. Not costed. |
| D11 | **Integrative practices in the Dallas re-run** | **Answered 27 Nov: include them, and lift the referral-only rule** ("Lift the rule"). PR 133 now lets integrative and complex chronic be emailed cold from their own list, `Outbound v1 – Integrative`. The email links to `/for/complex-chronic/`, never pitches time saved, and is written for adult and paediatric practices. Its kit is part of Monday's kits. |

---

## 6. What was checked, and how well

- **The registry's API caps and fields** were tested live (Quinn); the absence of email and
  website fields is from CMS's data-element list.
- **Medicare's file contents, the vendor prices and the job-API prices** come from search
  snippets, because those hosts were refused. They are graded down in the research file. Check
  prices before paying.
- **Lane's statute citations** come from excerpts and reference knowledge (ftc.gov and the
  regulation sites were refused), with counsel items listed.
- **The 50-practice counts** are as measured, with the two limits in section 1.
