# Test 16 decode result, claim-review 1 (reviewer on sonnet; builder on opus), 2026-12-11

Brief: `brief.py review` without `--taste` (taste-file wildcard fault, card `backlog-taste-file-wildcard-2026-12-11`). The earlier review of the licence stop is `review-1-licence-stop.md`.

Verdict: **send-back**, one reason. The author's ruling is recorded, but nothing in git kept StyleDEM output from shipping in a public repo: `out/*.npy` (decodes and latents), `out/try*.png` and `result.png` (tracked) were not ignored. Picture against claim: no fault (try 1 a smear with no crags, try 2 a smooth wall with the bench gone, try 3 close to C3; each try differs).

Fix (once): those paths are added to `.gitignore`, `result.png` is untracked, and `LICENCES.md` names them.

Not checked by the reviewer: pinned versions (the launching session checked: the installed dist-info folders match the manifest), hashes and licence texts, the `.npy` contents.

What the author might rule the other way:
- A private case study with no push planned may not need an ignore rule for `out\` and `result.png`.
- The prose line "nothing may ship" may count as recorded.
- Try 3 being a near copy is already stated in the note.
