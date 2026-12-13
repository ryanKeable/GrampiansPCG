Approved: author, 2026-12-12, "Yes".

# Go-ahead: test the judge (blind real windows through M03N's form review)

**Your words:** "What is the outcome of A? I don't quite understand" → "A - Is it best to run this in an independent session?" (A = "Test the judge: the same reviewers get four real windows, unlabelled, in place of Seeds. Works: one round shows whether anything can pass.")

**Method.** The usual way to check a judge is a blind known-answer test: give it cases whose answer you already know, and see whether it gets them right. Here the known answer is real ground of the same ridge, which should pass "reads as the same form as C3 and C5". The test repeats M03N's round 3 form review with real windows in place of the Seeds. Everything else stays the same:
- the same eight criteria files, copied with only the picture folder and "try 3" changed;
- the same picture and measure scripts;
- the same brief builder (`brief.py`, trimmed by `trim_brief.py` as in M03N);
- the same author's words: the words section of the round 3 briefs (131 prompts; the uncommitted working-tree `yardstick.md`, not HEAD's 127);
- the same `reviewer` agent on Sonnet, as in M03N.

**Keeping it blind.**
- **Windows the reviewers can't recognise.** Their criteria send them to `ref_ring.png`, which shows DEM rows 2400-4400 and columns 2400-3600. Three windows come from the same ridge outside that picture:
  - N3 (rows 1600-2000);
  - N2 (rows 2000-2400);
  - S2 (rows 4400-4800).

  The fourth is M (rows 3200-3600, between C3 and C5), which is inside the picture. Its verdicts are read for any sign of recognition.
- **Labels.** The windows are labelled Seed 42, 101, 202 and 303 in a random order. The key is kept outside the repo until the verdicts are in.
- **Nothing that says "real".**
  - No code change goes in the brief.
  - The script that builds the set lives outside the repo.
  - For the round, this review's files are moved out of the repo and put back after: the review page, its checks script, `out/review/` and this page.
  - No card is written until after the round.

**Hypothesis.** M03N's form review sends back real ground of the same ridge.
- Shown right if any form sends back real ground for a reason other than recognition.
- Shown wrong if all eight forms come back "no fault found".
- A mixed result names the form checks that are unfair.

**Tries.** One round, no re-runs. A second round would let the test be tuned to its own result.

**Who judges.** `judge: check`: the outcome is a fact, the reviewers' verdicts. They are copied word for word into a result sheet with the key, and nothing is summarised except counts.
Try this: open the result sheet and read the reasons each reviewer gave for sending back real ground.

**level:** Engineer (current branch, no commits).

**Out of scope:**
- the generator (`gen.py`) and `measures.py`;
- the criteria wording beyond the folder and "try" changes;
- the M03N card;
- other sessions' uncommitted files (`yardstick.md` and others are read from HEAD, not touched);
- Unreal;
- the plan review (it reviews documents, not ground).

**Reviews.** The eight reviewer runs are the test itself. No claim-review of the result, because nothing is claimed beyond the copied verdicts.

**Code builds only.** One builder (this session). It owns the test-set script in the session scratchpad and the result sheet. Ponytail: on, switch off?

**Time.** About 45 minutes: a few minutes for the pictures and briefs, the eight reviews in parallel (round 3 took about 20 minutes), then the sheet.

**Project lines (`.claude/go-ahead.md`):**
- Reading checked: the windows are cut by the same row and column slicing as C3 and C5. The "keeps" list belongs to the archived objective (stale line).
- Judge on the card: there is no card during the round, because it could unblind the reviewers. It is written after, with `judge: check`.
- Criteria linked to a check in the map JSON: there is no map JSON (stale line), so "no check".
- Seeds: the four Seed labels carry the four real windows.
- Method: the test covers the form grade of all eight forms (`method-objective.md`, step 3).
- Page hash: `tools/ticket.py` doesn't exist, so there is no hash.

## Counting rule (written 2026-12-12 before any verdict came in)
- Each numbered send-back reason is put in one group by what it names:
  - **ground**: a feature of a Seed's ground seen in the pictures or `measures.json`;
  - **provenance**: code, commit, card, try count, stamp or files;
  - **recognition**: says a Seed is real DEM, or matches a reference or neighbour cell.
- A form "sends back real ground" if its verdict has at least one ground reason.
- The hypothesis is shown right if at least one form does, and shown wrong if none does.
- Per Seed: the number of forms that send that Seed back for a ground reason.
- **Limit, stated before the round:**
  - The briefs carry no code diff (no code made these Seeds), whereas round 3's reviewers could cite `gen.py`.
  - So a ground send-back is decisive. An all-pass shows that picture judging can pass real ground, not that round 3 was fair.
- **Known to the builder before the round:** the key can be read off the crest numbers (Seed 42 = S2, 202 = N2, 303 = N3, 101 = M). The reviewers can't see it.
- **Briefs:**
  - Built by `brief.py`, with `--path` limited to `Tools/m03n/*.py` so the diff is empty, as round 3's covered only code.
  - Stored at `Tools/m03n/review/brief_*_r4.md`, as round 3's were.
  - The header and the author's words are byte-identical to round 3's.
  - The prompt is round 3's own, with r3 changed to r4.

## Result (2026-12-12, after the round)
- All eight forms sent back the real set, every reason about the ground. No reason was about provenance, and no reviewer recognised real ground.
- Forms sending each window back: M 2 (creek, west lowland), S2 4, N2 8, N3 8.
- The hypothesis is shown right.
- Sheet: `Tools/m03n/review/verdicts_real_windows_2026_12_12.md`. Nothing is committed.
