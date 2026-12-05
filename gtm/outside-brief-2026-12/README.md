# Outside brief, December 2026: planning drafts

**What this is:** our response to an outside marketing expert's positioning brief. They
assessed the public site, not the product. These are planning drafts. Nothing here is site
copy yet and nothing in `src/` has changed.

**Their test for success:** after a short visit, a clinician can say what Stream does, how
it differs from a scribe, how it sits beside the EHR, what needs human review, what costs
extra, and how to get to the first useful result.

**Our read:** the position is right ("your EHR keeps the record; Stream keeps the
project"). What's missing is showing it honestly, in the order a clinician asks.

## Their six points, one line each

1. **Second chart.** Show the whole workflow, including the copy step, so Stream doesn't
   look like one more app to maintain.
2. **Return visit.** Show one synthetic patient: first visit, outside letter, follow-up.
3. **Homepage.** Problem, benefit, workflow, evidence, price and limits, CTA. Move the
   philosophy off.
4. **Packaging.** Say plainly what's included, what's a paid add-on, and what's early access.
5. **Claims.** Cut lines that promise accuracy, completeness, fewer denials, or what
   competitors "can't" do.
6. **Trust.** One page for security and data handling: what's built and what's planned.

## The files

| File | What it is |
|---|---|
| `01-six-changes-check.md` | Each point against the live site: does it hold, what to change |
| `02-homepage-outline.md` | Homepage in the brief's order, with draft headlines |
| `03-return-visit-storyboard.md` | One synthetic patient: 90-second short and 5-minute walkthrough |
| `04-product-questions.md` | The brief's product questions, answered from the code |

## Waiting on the owner

1. **"Alongside" vs the EHR roadmap.** The internal roadmap says Stream will replace the
   clinical EHR. Nothing toward that is built. Recommend the homepage keep "alongside",
   because that's what's true today. (04)
2. **Homepage FAQ "standalone documentation layer" line.** Recommend cutting it, or moving
   it to `/faq/` with the copy step stated. (01, 04)
3. **Per-excerpt Accept.** Until you decide whether to remove it, the demo and copy describe
   today's behaviour: each excerpt waits for Accept. No "verified" wording. (03, 04)
4. **Record-first onboarding** (draft brief) would change our answer to "when does it
   become useful?" (02, 04)
5. **Positioning calls in the homepage outline** are marked *owner's call*. Everything else
   there is copy. (02)
6. **Trust page.** PR 151 (privacy rewrite) is yours to approve. The one-page proposal
   builds on it. (01)

**For Vera / engineering:** the code deletes Stream Lite data at 48 hours, but PR 151 says
that isn't enforced. One of the two is wrong. (01)

**For Lane:** the claims list in 01, point 5, needs regulatory review (not legal advice).
