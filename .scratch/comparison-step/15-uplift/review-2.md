# Test 15, claim-review 2 (reviewer on sonnet; builder on opus), 2026-12-11

Verdict: **send-back**. Under the go-ahead, a send-back from review 2 stops this part: no further fix.

1. The forward model fails its own check, and the fail is still credited to the method. Try 2 (start from C3) does not hold C3: the maximum falls 913 → 859 m at 200 kyr, 703 m at 300 kyr, about 491 m at the end; the maximum rate is 59 × U at 100 kyr and 0.45 × U at 1 Myr (`out/try2.log`). The one-step check still moves cells up to 0.27-0.35 m in a 1 m step, with 1,591-1,625 pit cells (`out/onestep_check.txt`). "Unstable balance point" is one reading; an implementation or discretisation fault (pit handling, filled vs raw inversion, one 1 kyr step) is equally open. So "route A's lesson stands" is not separated from "the solver is unsound at 10 m".
2. "Half of C3's relief" is wrong: try 1 spans 235-475 m (240 m) against C3's 304-913 m (609 m), about 39 %.
3. Presentation: `out/chi_step1.png`'s left title is cut off, and its headline calls the 1e5 row "mostly straight" though basin 2 bends and basin 10 splits.

Checked and fine: review 1's points 1-5 are fixed or stated; point 6 is listed as limits, not tested.

What the author might rule the other way:
- Try 2 and the one-step check show the code matches the inversion for one step, so point 1 is a caveat and "fail" stands.
- "Half" is loose speech for "well under C3's relief".
- The 1e5 m² cut-off is a standard channel threshold, and the outcome is a stop either way.
- Point 3 is cosmetic.

Its next prompt (not run; for the author): either (a) restate as "fail, forward solver unverified at 10 m: C3 does not hold under the builder's own model", or (b) rerun with a smaller step and a raw-DEM vs filled-DEM inversion so the C3 start holds within a stated tolerance before try 1 is trusted (tries stay at 3 or fewer).
