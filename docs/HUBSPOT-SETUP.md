# Switching on the HubSpot half

The calculator endpoint (`functions/api/calculator.js`) is live and inert. It writes to
the CRM the moment `HUBSPOT_FORM_GUID` exists, and does nothing before then.

**About 30 minutes.** No secrets involved — the Forms API endpoint this uses needs no
token, and a form GUID is not sensitive.

Order matters: properties, then form, then workflow, then the Cloudflare variable. The
form cannot reference properties that do not exist yet.

---

## Step 1 — Create three contact properties (~10 min)

HubSpot has `email` already. The other three must be created, and **their internal names
must match exactly** or the submission is rejected.

Go to **Settings (gear) → Data Management → Properties → Create property**, and make each
of these with *Object type: Contact*:

| Label | Internal name | Field type |
|---|---|---|
| Practice providers | `practice_providers` | Number |
| Annual visits per provider | `annual_visits_per_provider` | Number |
| Undercoding estimate | `undercoding_estimate` | Single-line text |

> **Check the internal name.** HubSpot generates it from the label, and it is shown in
> small grey text under the label field while you type. If it comes out as anything other
> than the value above — a trailing number, a different separator — click the edit icon
> next to it and correct it. This is the single most common reason a Forms API submission
> silently fails.

`undercoding_estimate` is deliberately text, not number: it stores `$94,223` as displayed,
so the follow-up email and the CRM record show the visitor exactly the figure they saw.

---

## Step 2 — Create the form (~5 min)

**Marketing → Lead Capture → Forms → Create form → Embedded form → Blank template.**

Add exactly four fields, all of which now exist:

- `email` (required)
- `practice_providers`
- `annual_visits_per_provider`
- `undercoding_estimate`

You will never display this form. It exists so the Forms API has somewhere to deliver, so
do not spend time styling it. The visible form stays the one on the site.

Name it something findable, e.g. **"Undercoding calculator (API)"**, then **Publish**.

### Getting the GUID
Open the form and look at the browser address bar:

```
https://app.hubspot.com/forms/46752060/<THIS-IS-THE-GUID>/edit/...
```

It looks like `3f2b9c14-7a8e-4d21-b0c9-5e6a1d8f4c73`. Copy it.

---

## Step 3 — Attach the follow-up email (~10 min)

Marketing Hub Starter includes **simple workflows attached to forms**: one per form, up to
ten actions. That is enough to send the follow-up, and it means you can edit the email
later without a deploy.

On the form, open the **Automation** tab (or *Follow-up* depending on your view) and
create a simple workflow with two actions:

**Action 1 — Send a marketing email.** Draft copy below, ready to paste.

**Action 1a — Before writing it**, confirm the sender. Send as **Jake, from a real
address**, not "River Records Marketing" from `noreply@`. The audience is physicians and
the whole argument rests on physician-to-physician credibility; a no-reply marketing
sender undercuts it before the first line is read. Set reply-to somewhere monitored,
because some people will reply, and that reply is a better lead than anything the form
captured.

#### Subject line
> Your undercoding estimate, and the guide

Plain and accurate. It names what they asked for. Avoid curiosity-gap subjects — this
audience reads them as marketing and the content is not marketing.

#### Body

```
Thanks for running the numbers.

Here's the guide: The Defensible Visit
https://www.riverrecords.ai/guides/the-defensible-visit/

It covers the 2-of-3 MDM rule, what actually counts as data (and the two counting
traps that catch people), why prescription drug management carries moderate risk on
most primary care visits, and five phrases that quietly cost a level. There's a
one-page checklist at the end.

What you entered
  Providers: {{ contact.practice_providers }}
  Visits per provider: {{ contact.annual_visits_per_provider }}
  Estimated annual figure: {{ contact.undercoding_estimate }}

Treat that as a floor rather than a forecast. It deliberately leaves out separately
billable problems addressed during preventive visits, commercial rates above
Medicare, and time-based codes. The rates behind it are the CY2026 Medicare
Physician Fee Schedule, national and non-facility, so your locality and payer mix
will move it.

One thing worth repeating from the tool: none of this is an argument for billing a
level you didn't earn. It's an argument for documentation that can defend the level
you already did. The gap worth closing is between the complexity of the care and the
complexity the record can demonstrate — nothing beyond that.

If it would help to talk it through, I see patients with Stream daily and I'm happy
to walk through where the gap usually hides:
https://www.riverrecords.ai/book-demo

No follow-up from us unless you ask.

— Jake Kantrowitz, MD
```

**Set a default value on every token.** In HubSpot's personalization dialog each token
takes a fallback. If a field arrives empty and there is no default, the email renders a
blank space where a number should be, which looks broken. Sensible fallbacks: `your
practice` for providers, `—` for the numbers.

**Keep the design plain.** Near-plain-text outperforms a heavy branded template for
clinicians, and it reads as a person writing rather than a campaign going out. It also
avoids the image-heavy layouts that trip spam filters.

**Check the footer.** HubSpot adds the unsubscribe link automatically, but the physical
mailing address comes from your account settings — confirm it is right, since it appears
on every marketing send.

**"No follow-up unless you ask" is a promise.** The calculator page says it too. If it
later becomes a nurture sequence, change the copy in both places first.

**Action 2 — Send an internal email notification** to yourself. This restores the
`hello@` notification that calculator submissions had before the endpoint change.

> **Marketing email requires the contact to be a marketing contact.** See Step 5.

---

## Step 4 — Set the variable in Cloudflare (~2 min)

**Cloudflare dashboard → Workers & Pages → riverrecords-marketing-site → Settings →
Environment variables.**

Add to **Production** (and to Preview if you want to test there first):

```
HUBSPOT_FORM_GUID = <the guid from step 2>
```

Then **redeploy** — environment variables are read at request time, but a deployment is
the reliable way to be sure the value is picked up. Deployments → the latest one →
*Retry deployment*.

---

## Step 5 — The marketing-contact guard *(do this before Bullpen imports anything)*

Starter includes **1,000 marketing contacts**. The CRM already holds around **3,440**
contacts. Only marketing contacts can receive marketing email, and the allowance is
billed once exceeded.

Go to **Settings → Data Management → Objects → Contacts → Marketing Contacts** and check
whether new contacts are automatically set as marketing contacts.

- A calculator submitter is worth the slot. They ran their own numbers and asked for a guide.
- A bought cold-outreach list generally is not, and cold outbound should not be going
  through marketing email in any case.

If auto-designation is on and a large import lands, the allowance can be consumed without
anyone deciding to.

---

## Verifying it worked

Submit the real form at
[/tools/undercoding-calculator/](https://www.riverrecords.ai/tools/undercoding-calculator/)
with your own address, then check three things.

**1. The endpoint reports success.** Every response carries a diagnostic header:

```bash
curl -s -o /dev/null -D - -X POST https://www.riverrecords.ai/api/calculator \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data "email=you@riverrecords.ai&providers=3&estimate_total=%2494%2C223" \
  | grep -i x-rr-fanout
```

| You see | Meaning |
|---|---|
| `hubspot:ok` | HubSpot **accepted the POST**. It does *not* mean the custom fields landed — see below |
| `hubspot:skipped` | the variable is not set, or the submitted email was malformed |
| `hubspot:failed` | the request never completed — network, or a wrong portal/GUID |

> ### The header cannot tell you the property names are right
>
> This endpoint **silently ignores field names it does not recognize** and still returns
> `200`. Verified directly: a submission naming `this_field_does_not_exist` was accepted
> exactly like a valid one.
>
> So a typo in a property name produces `hubspot:ok`, a contact created with only the
> email, and the three numbers quietly discarded — with no error anywhere in HubSpot, in
> Cloudflare, or in the response. Nothing looks wrong.
>
> **The only reliable check is step 2 below: open the contact and confirm the three
> properties actually hold values.** Do that once, on the first real submission. If they
> are empty, the names in Step 1 do not match the ones in `HUBSPOT_FIELD_MAP` in
> `functions/api/calculator.js`.
>
> (A related trap: the endpoint also accepts an invalid email address with `200` and then
> drops the record at processing time. So a `200` alone tells you very little.)

**2. The contact exists, with the three properties populated.** This is the check that
matters — it is the only thing that proves the property names are right, because the API
will not tell you. Open the contact and look for `practice_providers`,
`annual_visits_per_provider` and `undercoding_estimate`. Empty means a name mismatch.

**3. The timeline shows their history.** This is the part that matters. Because the
submission carries the `hubspotutk` cookie, HubSpot attaches everything that visitor
already browsed *before* they identified themselves. Open the contact and look at the
activity timeline — you should see the pages they read prior to submitting, including any
`/engagement/video/*` entries if they watched a walkthrough.

That retroactive stitching is the whole point of routing through the Forms API rather than
just emailing ourselves.

---

## What this does not change

- **Collected Forms keeps working regardless.** It captures these submissions by watching
  native form submissions in the browser, independently of anything above. That is why
  the form must keep posting natively — see `CLAUDE.md`.
- **`/contact` is untouched.** It still posts to formsubmit.co from the browser.
- **Mandrill stays optional.** With the workflow above, HubSpot sends the follow-up and
  Mandrill is not needed. It remains wired for sends that must be transactional, or to
  avoid spending the marketing-contact allowance.


---

## Form completion waitlist (`/api/forms-waitlist`)

Early-access capture at the foot of the two paperwork guides, and the main call to
action on `/form-filler/`. It exists to answer a
question search cannot: whether anyone wants form completion, and **which** forms. The
`forms_wanted` field matters more than the email — if most people tick prior
authorisation rather than school physicals, that changes what gets built first.

### Setup

1. In HubSpot, create a form with three fields:

   | field | internal name | type |
   |---|---|---|
   | Email | `email` | email (built-in) |
   | Forms wanted | `forms_wanted` | multi-line text or multi-checkbox |
   | Role | `practice_role` | single-line text (optional, not yet collected) |
   | Company name | `company` | built-in — sent from `/form-filler/` only |
   | Forms detail | `forms_detail` | multi-line text — **create this property**; the free-text "which forms do you fill most?" from `/form-filler/` |

   `forms_wanted` arrives `;`-joined when several boxes are ticked (`fmla;utility`). Until
   October 2026 only the first ticked box was sent; earlier contacts may be missing the rest.

   **Route `forms_detail` to sales**, not only to the list — a simple workflow on the form
   that notifies an owner when the property is known. The `/form-filler/` fine print says
   we may reply about the forms named, so someone has to.

2. Copy the form GUID into the Pages project as **`HUBSPOT_WAITLIST_FORM_GUID`**
   (Settings → Variables, Production and Preview).

3. Confirm:

   ```bash
   curl -i -X POST https://www.riverrecords.ai/api/forms-waitlist \
     -d 'email=test@example.com&forms_wanted=school&return_to=/guides/school-sports-physicals/'
   ```

   Read **`X-RR-Waitlist`**: `hubspot:ok`, `hubspot:unconfigured` (GUID not set),
   `hubspot:<status>`, or `parse:error`. The response is always a 303 back to the guide —
   someone who asked to be told when a feature ships gets their confirmation whatever
   HubSpot is doing.

**HubSpot returns 200 for unknown field names and silently drops them**, so `hubspot:ok`
does not prove the properties exist. Check the contact record after the first real
submission. This caught us once already on the calculator.

Degrades to nothing with the GUID unset: the redirect still works, and Collected Forms
still captures the submission because the form posts natively.


## Outbound suppression: `do_not_contact` *(draft, 29 Nov 2026; not created yet)*

D5 in `marketing/outreach/prospecting-pipeline.md`. Today nothing records a "please stop"
reply to a one-to-one or Smartlead email. HubSpot's own **Unsubscribed from all email**
(`hs_email_optout`) is set by HubSpot's subscription system, and almost nothing is sent through
HubSpot marketing email. A read of the portal's contact properties on 29 Nov found no
do-not-contact property. The ones that look close (`outbound_cohort`, `reply_classification`)
are not it.

You create these in **Settings → Properties**. The session's HubSpot tools are not used to
write them.

**Contact properties** (group: Contact information):

| Label | Internal name (exact) | Type | Values |
|---|---|---|---|
| Do not contact | `do_not_contact` | Single checkbox | true / false |
| Do not contact: date | `do_not_contact_date` | Date picker | the day it was set |
| Do not contact: reason | `do_not_contact_reason` | Dropdown | `replied_unsubscribe`, `replied_no`, `asked_another_way`, `bounced_hard`, `owner_decision` |

**Company property** (group: Company information), so one "stop" covers the whole practice:

| Label | Internal name (exact) | Type |
|---|---|---|
| Do not contact (practice) | `do_not_contact` | Single checkbox |

**The rules that make it work:**
1. **Set the same day.** Any reply of "unsubscribe", "no", "stop" or "tell me" (section 4a of
   `outbound-engine-v1.md`), on any sending domain, sets the contact's checkbox, the date and
   the reason. Add the address to Smartlead's block list on the same day.
2. **Practice-wide when asked.** If the reply speaks for the practice ("please don't email our
   office") or comes from a role inbox, also tick the company's checkbox.
3. **Every outbound list excludes both:** contact `do_not_contact` is true, OR the associated
   company's `do_not_contact` is true. Owen checks both before each list, and before any Gmail
   draft (`approved-lists.md`).
4. **It is never unticked** except on the person's own written request, with the date in a note.
5. **It never crosses into Stream** at signup as a reason to treat anyone differently. Only the
   flag's existence travels, per spec #1616's handoff.

**Verify:** create one test contact, tick the box, and confirm the `Outbound v1 – …` list
filter drops it. Then delete the test contact.
