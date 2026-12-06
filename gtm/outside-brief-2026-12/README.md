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
| `05-clinician-test-proposal.md` | Proposed test of 02 and 03 with five clinicians before the 15 Dec emails (not run) |

## Waiting on the owner

**Answered 5 Dec 2026 (decisions 83–86), now applied:**
- **83, excerpt filing:** on for all clients. Drafts now call it included in Pro.
- **84, task suggestions:** on for all clients. Same.
- **85, "standalone documentation layer" FAQ line:** cut.
- **86, homepage:** "works alongside your EHR" stays; "Set up in under three minutes" comes off.

83 and 84 are the owner's statements, not checked against production. Excerpts are
model-written summaries: never "verbatim", "exact quotes" or "word for word".

**Still open:**

1. **Per-excerpt Accept.** Until you decide whether to remove it, the demo and copy describe
   today's behaviour: each excerpt waits for Accept. No "verified" wording. (03, 04)
2. **Record-first onboarding** (draft brief) would change our answer to "when does it
   become useful?" (02, 04)
3. **Positioning calls in the homepage outline** are marked *owner's call*. Everything else
   there is copy. (02)
4. **Trust page.** PR 151 (privacy rewrite) is yours to approve. The one-page proposal
   builds on it. (01)

**For Vera / engineering:** main deletes Lite visit rows at 48–72 hours via a nightly sweep
(#1705), not yet confirmed in production. Uploaded documents, AI-provider copies and backups
are not covered. PR 151's "not enforced" was true before the sweep. Neither supports the
site's literal `RETENTION_CONFIRMED` claim. (01)

**For Lane:** the claims list in 01, point 5, needs regulatory review (not legal advice).
