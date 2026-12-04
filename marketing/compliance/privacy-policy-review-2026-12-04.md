# Privacy policy review, 4 Dec 2026 (Lane, with Sam and Vera)

**This is regulatory analysis, not legal advice.** Nobody here is a lawyer. The three points
where a paid lawyer's hour would matter most are listed at the end.

## Bottom line

The live privacy policy describes a different product: a consumer app where patients record and
share their own visits. At least nine of its statements are false about Stream today. The worst is
that it says we keep the visit audio, and we don't. This PR rewrites the policy to say what Stream
actually does. It also fixes the two lines on `/security/` that the code contradicts, and it
carries PR 150's prospects paragraph.

The 15 Dec outbound test should not go out with the current policy. It can go out with this one,
if four things are done first:

1. **PR 144 merges with this one or before it.** Otherwise `/security/` still says recordings are
   stored, and the two pages disagree. This PR has PR 144's two line changes word for word, so
   whichever merges second merges cleanly.
2. **BAAs with the email and text-message providers are confirmed.** These are Mandrill and
   Twilio, which carry the visit summaries clinicians send to patients. The new policy says
   providers that handle patient information do so under HIPAA's protections. That is
   unverified for these two, and for Deepgram, Sinch, Spruce, Redox and Azure.
3. **There is somewhere to record opt-outs before the first email.** The planned HubSpot
   `do_not_contact` checkbox would do it. Someone also needs to own the 12-month prospect
   deletion, with a date.
4. **You decide what happens to test-case copies of visits** when a practice is deleted (see 6
   below). The draft promises we delete them too. Today nothing does.

Customers need notice. The current policy promises to notify users before material changes,
and this is one. *Recommendation:* merge Tue 8 Dec, email account holders that day, and show
"Effective 11 Dec 2026" on the page. The date line is left unchanged here so that no date is
invented.

## What must change

Each item lists the rule, the evidence in the code, and what the draft now says. Evidence is
ai-scribe `main` c05ac01 unless marked.

The rule behind most of these: **FTC Act §5 (15 U.S.C. §45).** A privacy policy that misstates
what a company collects or does is a deceptive practice, whether or not any privacy law requires
the policy.

1. **Audio.** The live policy says "we collect the audio" and that the summary "may include your
   recording". In fact Stream never saves audio. It lives only in the browser tab
   (`frontend/src/utils/encounterAudio.js:11,23`). The server keeps a label, a random id and a
   timestamp (`api/src/functions/db/encounters.ts:1284-1292`; `db/migrations/tenant/20240109173114_init.ts:27-33`).
   A re-transcription passes through server memory to Deepgram and is not written anywhere
   (`api/src/functions/speech/deepgram.ts:38-56`). It doesn't reach `event_logs`
   (`middlewares/auth.ts:93-103`) or App Insights (`api/host.json`). *Draft:* audio is held only
   in memory and not written to our databases or file storage. `/security/` takes PR 144's line.
2. **Features that don't exist.** Sharing a recording by phone number or contacts, text-message
   invitations, "star a moment", suggested tags and location sharing appear nowhere in
   `api/src` or `frontend/src` (Sam). *Draft:* removed.
3. **What does happen and wasn't disclosed.** Clinicians can send a patient the visit summary by
   text message (Twilio) or email (Mandrill) (`api/src/functions/db/sendAVS.ts:16,165,173-193`).
   *Draft:* disclosed. The rule here is §5, plus HIPAA's subcontractor rule: a business associate
   needs a BAA with any subcontractor that handles patient information (45 CFR
   164.502(e)(1)(ii), 164.308(b)). That is item 2 above.
4. **Deletion.** The live policy says you can delete your account "from the settings menu" and
   that it takes 24 hours. There is no such menu. Only a global admin can delete a practice
   (`api/src/functions/api.ts:1798-1802`, `functions/admin/tenant.ts:149-210`), and cancelling
   only marks the account inactive (`api/src/services/payment/stripe.ts:110`). *Draft:* email us,
   we delete and confirm, and cancelling deletes nothing by itself.
5. **Analytics "not used within the Stream application".** This is false. Once a user accepts
   cookies, the app loads a Google Ads tag (`AW-16689515634`) on every app page
   (`frontend/index.html:12-26`, `frontend/src/stores/globalStore.js:687`). *Draft:* disclosed.
   The disclosure does not cure the product problem; see engineering item A.
6. **Training and de-identified data.** The live policy says personal data is used to "refine our
   algorithms and machine learning applications". It also says de-identified data may be
   disclosed "publicly and to third parties". `/security/` says we never train on patient data.
   There is no training code and no de-identification pipeline
   (`visit-zero/orchestrator.ts:485` says "keyed pseudonym, not de-identification").
   One real use was missing: global admins can copy a real visit into a prompt test case in the
   shared master database (`functions/prompt-testing/testCases.ts:91-104`, `api.ts:3144-3148`).
   That copy survives practice deletion. Rules: §5, and a business associate may use patient
   information only as its BAA allows (45 CFR 164.502(a)(3), 164.504(e)). Our BAA (§2.2)
   allows de-identification, but we don't do it, so the policy shouldn't advertise it.
   *Draft:* never used to train AI models, and test-case copies are disclosed.
   **Your call:** delete the copies at practice deletion (the draft promises this; it's one SQL
   delete by `source_tenant_id`, but someone has to own it), or stop making them from real visits.
7. **Who "you" is.** The live policy talks to patients as if they were our users. Stream is the
   practice's business associate. Patients' rights run through the practice: HIPAA access
   (45 CFR 164.524), and our BAA §2.8, which says we owe the practice, not the patient. *Draft:* a
   paragraph near the top says the BAA governs patient information and patients should contact
   their practice.
8. **"This Privacy Policy complies with the CCPA."** The CCPA covers a business with more than
   $26.6M ($26,625,000) gross revenue, or one that buys, sells or shares data on 100,000+
   Californians (Cal. Civ. Code §1798.140(d); [CPPA thresholds](https://www.cppa.ca.gov/regulations/cpi_adjustment.html)).
   River Records very likely meets neither (unverified: revenue). Claiming compliance with a law
   that may not apply, while listing rights, is a promise the policy has to keep anyway.
   *Draft:* the rights to ask, correct, delete and stop email are offered to everyone, with
   California named "where it applies". I cut one sentence I had drafted, "we do not share for
   cross-context behavioural advertising". The Google Ads and HubSpot tags may count as
   "sharing" under the CCPA, so it may not be true.
9. **`/security/`.** "Access to patient data is logged" is not true. Only listed write
   endpoints are logged (`api/src/services/logging/logging.ts:21`), and reads leave no record.
   "Fully HIPAA compliant" is also unsupported: the PHI audit has open findings, such as
   plaintext columns (R1), and nobody certifies it. *Draft:* "key actions on patient records,
   such as creating, editing and deleting a visit, are logged", and "fully HIPAA compliant" is
   removed. The BAA sentence stays.

## The prospects paragraph (PR 150)

**Verdict: the wording is honest, and it discloses enough for a US-only test without naming the
vendor. It must not go live until the do-not-contact list exists.**

- **Not naming the vendor is fine.** No US federal rule requires naming where a business
  contact came from. Where the CCPA applies, it asks for *categories* of sources (Cal. Civ. Code
  §1798.110(c)(2)). "A commercial business-contact provider" is a category, and the paragraph
  also says the provider is a separate company that keeps its own copy. The exception is the EU
  and UK: GDPR Art. 14(2)(f) requires telling each person the source within a month. **Keep
  outbound to US practices.**
- **It must be true before it goes live:**
  - **Do-not-contact list.** This is needed before the first email. CAN-SPAM (15 U.S.C.
    §7704(a)(4)) requires honouring an opt-out within 10 business days, keeping the mechanism
    working for 30 days after sending, and never transferring an opted-out address. Nothing
    implements this today: it exists only as instructions to Owen (`.claude/agents/owen.md:45-46`),
    and ai-scribe's `outreach_suppression` covers app users only (Sam). The HubSpot checkbox,
    plus same-day suppression in Smartlead, does it.
  - **12-month deletion.** No job exists in either repo. The first deletion falls due about a
    year after the first prospect was added, so this doesn't block 15 Dec. It still needs an
    owner and a date now. A monthly HubSpot view of "last contacted more than 11 months ago"
    plus a manual delete counts as a mechanism.
  - **Notes deleted 30 days after a prospect signs up.** This could fall due within weeks.
    Signup detection is the daily signup sweep (ai-scribe `.claude/skills/signup-sweep/`). It
    needs one step, "does this signup have a prospect record?", or the promise should come out.
  - **The vendor's terms.** Do Apollo's terms let us keep exported contacts and use them for
    cold email, and is no Gmail or CRM sync switched on? Your "there's no link between them"
    reads as no sync. Please confirm. The terms themselves are unverified.
- **Every email needs the postal address and the ad line.** The template on `main`
  (`marketing/outreach/clinician-intro.md`) has neither. PR 133's footer has both (CAN-SPAM
  §7704(a)(5)). Use that footer on every send, including one-offs.
- *Changed in the draft:* the paragraph is now a list, and "work email address" stays only in
  the prospects part. Otherwise the text is PR 150's. If you approve this PR, close PR 150.

## What should change (done in the draft)

- **Website analytics.** List everything that runs: Google Analytics and GTM, Ads conversions,
  HubSpot, Ahrefs, and session-analytics tools. Per CLAUDE.md, GTM holds Hotjar and PostHog, but
  that is unverified in the console. Calendly on `/book-demo/` goes under the providers list.
- **`rr_vid`.** The policy should also say it is kept in local storage (`public/attribution.js:124-128`),
  and that the first-party collector records which pages it views.
- **Provider profile fields.** A clinician's profile holds phone, fax, NPI, licence number and
  signature (`services/db/schema_tenant.ts:60-77`). The draft now says so.
- **Legal process.** We notify the *practice* when legal process seeks its patients' records.
- **Children.** Accounts aren't for children, but practices do use Stream for child patients.
  The live text read as if no child's data were ever processed.
- **Sharing list.** The draft names every category of provider instead of "partners". It adds
  document text recognition (Azure Document Intelligence), email verification, demo scheduling,
  and the analytics services.

## What is fine

"We never sell personal information". The law-enforcement, protect-us and business-transfer
paragraphs (lightly edited). The under-13 language. The promise of notice before changes, which
we now have to keep (see above). PR 150's prospects text, apart from the list format.

## Product problems a policy can't fix (for engineering)

- **A. Google Ads tag on signed-in app pages.** App addresses carry record numbers
  (`frontend/src/router/index.js:56,62`, `/patient/:id`, `/encounter/:id`). Open finding B-ga-1
  (#1204) says a URL carrying a credential reaches the tag. Google signs no BAA for Ads.
  *Recommendation:* load the tag only on signup pages. Then the policy line can say so. Lawyer
  point 1.
- **B. Stream Lite's "nothing kept past 48 hours" (`/pricing/`) is not true as built.**
  Deletion runs only when the user next opens their quick-visit list
  (`functions/db/encounters.ts:1750-1765`), and no timer job exists (`functions/cron.ts`). The
  first save body, transcript and note, is also copied to `event_logs` with no expiry
  (`services/logging/logging.ts:21`). The policy draft avoids it ("unless your plan says
  otherwise"). The pricing line needs either a timed deletion job plus excluding Lite bodies from
  `event_logs`, or a corrected line. Separate PR.
- **C. Test-case copies of real visits survive practice deletion** (item 6).
- **D. The speech-provider opt-out** (`mip_opt_out`) is on `main`, not in production v2.17.2.
  The policy can say "we instruct our speech-recognition provider not to use visit audio to
  improve its models" once v2.18.0 ships. That line was cut from this draft for now. PR 143
  carries the same point for `/security/`.

## What could not be verified

- Signed BAAs with Deepgram, Twilio, Mandrill, Sinch, Spruce, Redox, Azure and Google.
- Deepgram's actual retention under the opt-out, and Azure OpenAI abuse-monitoring retention.
- What GTM actually loads (Hotjar, PostHog), because nobody owns the container.
- Backup retention in the live Azure setup ("backup copies are removed as our backups expire"
  assumes the defaults).
- That staff access to patient information is limited to need. This is stated on `/security/`
  and carried over, but it is practice, not code.
- Whether prompt test cases from real visits exist in production, and whether the visit-summary
  text message is used in production.
- River Records' revenue and Californian contact counts (CCPA applicability).
- Apollo's terms.

## Where a paid lawyer's hour would matter most

1. **The Google Ads tag inside the signed-in app (A).** Does sending app addresses, and possibly
   a credential, to Google count as a disclosure of patient information that needs a BAA or a
   breach assessment? The rule is HHS OCR's online-tracking guidance (Mar 2024). A federal court
   vacated its unauthenticated-page part (*AHA v. Becerra*, N.D. Tex., 20 June 2024); the
   signed-in-page part stands. Removing the tag first is free and makes the question smaller.
2. **Our BAA, §4.4.** It says returning or destroying patient data is "infeasible" and keeps it
   under "the terms of service and the privacy policy … between BA and its Consumer Users". That
   ties the BAA to this policy, contradicts the deletion we now promise, and is consumer-app
   wording in a contract with practices. It needs a lawyer's redraft, not ours.
3. **Past gaps.** These are: the email or text provider without a BAA if that's what item 2
   finds, Lite data kept past 48 hours, and the app tag. Does any of them need notice to
   practices, or a breach assessment under 45 CFR 164.402 and 164.410? This is the expensive
   question to get wrong. Answer item 2's BAA check first, because it decides whether this one
   arises.
