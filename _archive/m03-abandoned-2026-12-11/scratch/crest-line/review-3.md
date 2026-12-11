# Review 3 (try 4, second review): send-back, so try 4 stops (2026-12-11)

Fresh `reviewer` subagent, sonnet, taste screen on. Brief from `brief.py review --taste` (base 049079e).

**Claim reviewed:** "Crest line, try 4 (seams only): the thin bright N-S line along the south crest is gone on all four Seeds; the summit-row E-W edges are weaker, not gone (west scores down 34-59%, out/seams_try3_vs_try4.md); the pairs across the crest at 42 y 1290, 202 y 460, 303 y 1000 sit on placed peaks; layouts, counts and summits are unchanged."

## send-back (the reviewer's words, short)
1. The claim leaves out the east marks: 42 y 1710, 101 y 590, 202 y 1890 and 303 y 2090. They score the same in try 3 and try 4 (0.0010-0.0034), and three of them sit at or near the top of the author's circle. Seams are still marked on every Seed, and the claim does not say so.
2. "Sit on placed peaks" doesn't show the pairs aren't seams. In `try4_plain.png` they are thin, sharp E-W hairlines across the dark crest, and other placed peaks (Seed 42 y 1008) make none. No peak-off check was run.
3. Seed 101 south is not covered.
4. Taste screen: no look send-back.

Checked and held up: the 34-59% figures, and the identical summit y and z.

## What the author might rule the other way
- The east marks are faint and sit at crest bends; the author sees no seam on the plain picture.
- The author may accept the pairs as knobs, since try 3 already had them.
- Seed 101 south looks smooth in `try4_plain.png`.

## After the stop (diagnosis only; no fix)
- **Peak-off check** (`out/check_pairs_peaks_off.png`): the south 2.2 km of each Seed rendered with the peak shapes switched off (`crest.py` unchanged; the peaks' height was multiplied by 0 in memory). Every pair across the crest disappears, and the swept crest shows no seam in the south. So the pairs come from the peak shapes: close-spaced peaks get narrow shapes with steep north and south sides, which shade as a bright/dark hairline. That is a peak fault, out of try 4's scope (peaks were not to change).
- **Seed 101 south:** in the same picture, no hairline pair; its two knobs are broad.
- **East marks:** unchanged from try 3, at crest bends. Try 4 didn't touch them, and the reviewer saw no line there in review 2.
