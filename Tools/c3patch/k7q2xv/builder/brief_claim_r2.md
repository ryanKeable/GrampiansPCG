# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Try 2 of .claude/go-ahead/2026-12-12-c3-valley.md passes the reviewer lineup: in round 2 no Seed (42, 101, 202, 303) was picked by any of its 8 reviewers in any of the 5 kinds (0/8 each). Answers: Tools/c3patch/out/r2/answers; key: C:/Users/minion/AppData/Local/Temp/claude/s/797464909850/k7q2xv/keys_r2.json; tally: Tools/c3patch/out/r2/tally.txt

## Criteria (as agreed at the go-ahead, verbatim)
# Go-ahead: a generator for valley Patches like C3

**Your words:** "I really would like a valley patch similar to C3 - we can open that real patch in unreal now and run the generator based on it?" This page covers "run the generator based on it". C3 into Unreal is `2026-12-12-c3-into-unreal.md`.

## Method
- **Usual way:** example-based (patch) synthesis. Pieces of real DEM are copied into a new layout, and their joins are matched and blended (Efros and Freeman 2001; Zhou et al. 2007 steers the layout with ridge and valley lines).
- **Route chosen:** that, from the ground around C3: the 12x12 km square of DEM rows 3200-4400 and columns 2400-3600. Each Seed draws a new layout (where the crest runs and bends, how wide the floor is), and real pieces fill it.
- **Why this route:**
  - M03N's drawn forms read as drawn. In 3 of its 4 Seeds, the slopes measure as flat faces meeting in sharp lines, unlike any real window (curvature kurtosis 12.9-16.2, against 1.8-5.8). That lead rests on 4 Seeds and is not validated. The review supports no more tries of those shapes (review, section 7).
  - Bending C3 itself for each Seed is a smaller build, but it gives copies of C3. The product rule says: "Each Seed gives a new Patch, not a copy of C3."
- **Weak points:** joins and repeated gullies may show. Route C's quilt is the same family: its re-picks moved the crest within 0.75-1.5 km, and one roughness level looked mottled or airbrushed (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`).

## Flag: your yes sets two of your rules aside, for this work only
- `method-objective.md`, which wins over any plan until you change it: "Use the references visual and DEM data as a guide and a loose benchmark". Its steps ask for one known method per form, and it names "Methods made the whole Patch in one go" as what went wrong before. This route copies real ground and makes every form at once.
- `Scope.md`: "Generation rules draw on free or open-source data; sources are a guide, and a dial may be fitted to the reference."
- Licence: the Vicmap DEM is CC BY 4.0 (Plan.md), and its attribution ships in the app.

## Hypothesis
Seeds made this way can't be picked out among real windows of C3's kind, and you say they read like C3. Shown wrong if any kind fails the reviewer count, or if you say a Seed doesn't read like C3.

## The judge
- **Lineup:** four shuffled tiles: three real windows of C3's kind and one under test. The reviewer picks the one that looks made.
- **Real tiles:** windows with one north-south ridge and a valley, taken from anywhere in the DEM outside the copy square, such as S2 and C5. The builder shows them in one picture before round 1; you can strike any.
- **Kinds:** each Seed is tested as the whole tile and as 4 crops: crest, cliffs and scarp; dip slope, its valleys and the west edge; valley floor and creek; eastern hills.
- **Count:** 8 fresh reviewers per Seed, each seeing only that Seed's 5 lineups, so that no real tile becomes familiar. A Seed fails a kind if 6 or more of the 8 pick it. A real tile picked at chance fails that way 0.4% of the time, or about 8% across a round's 20 tests.
- **Calibration, before any Seed:** a held-out real window must pass all 5 kinds, and an M03N try-3 Seed must be caught on the whole tile. If either goes wrong, the judge is fixed first.
- **Weak point:** a Seed picked by 5 of the 8 still passes. The screen stops only clear fakes; your lineup is the real test.
- **Cost:** 48 short reviewer runs in round 1 (16 of them for calibration), and 32 in round 2.

## Tries
Two, each judged by a fresh lineup (new reviewers and new real crops), the second with a change taken from the first's send-backs. Two tries with nothing new: stop.

## Who judges
- You (`judge: author`): "similar to C3" and the whole.
  Try this: open `Tools/c3patch/out/lineup_author_<Seed>.png` for each Seed. It shows four tiles: the Seed, C3 and two other real tiles. Say which looks made, and whether the Seed reads as C3's kind of valley. You see every Seed, including the ones the reviewers failed; their counts come after your picks.
- The counts (`judge: check`): "looks made".
- A claim-review runs before you see a pass.

**level:** Engineer: works on this branch, no commits unless asked.

## Out of scope
- M03N's generator, criteria and folder (`Tools/m03n/` stays unchanged);
- bending C3 itself;
- the Unreal import (the other page);
- baking and Shipping (M04);
- PCG scatter;
- other sessions' files;
- the archive.

## Reviews
- **Calibration:** M03N's judge failed real ground, so this one must pass real ground and catch a made Seed first.
- **A reviewer lineup per try:** fresh eyes screen the Seeds.
- **A claim-review before you see a pass:** the project rule.

## Code builds only
- One builder. It owns `Tools/c3patch/` (new).
- Ponytail: on, switch off?

## Project lines (`.claude/go-ahead.md`)
- **Reading checked:** the copy square and the real tiles are cut from the DEM by row and column, as M03N's `window(z, "C3")` is. By those numbers the square holds M, C3 and S, and C5 and S2 lie outside. The builder checked this on a picture of the whole DEM, which also shows other north-south ridges outside the square. No fresh reviewer has checked it. The "keeps" list is a stale line.
- **Judge on the card:** `judge: author`, on a new card written when the page is approved.
- **Criteria linked to the map JSON:** there is no map JSON, so "no check".
- **Seeds:** results are shown for 42, 101, 202 and 303.
- **Method:** the work covers every form of C3 at once (see the flag). Forms are graded by crop lineups, and the whole by tile lineups, against real ground of C3's kind.
- **Page hash:** `tools/ticket.py` doesn't exist, so there is no hash.

## Changed from the page you were sent
- The route is chosen here, not asked: questions 1 and 2 are gone.
- The flag adds `method-objective.md`.
- The judge now has a made Seed it must catch, real tiles from the whole DEM, and one Seed per reviewer.

**Answer:** yes, no or change.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window start to now; 5 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

## q-a1067e | 2026-12-12T05:07:08Z | session d8290c34 | typed
Read D:\Unreal\Projects\PGenAusLandscape\Resources\Docs\Handoff\c3-valley-session-prompt-2026-12-12.md and follow it as your starting brief

## q-3aced9 | 2026-12-12T07:46:35Z | session d8290c34 | typed
Ok I'm away so I can't open unreal. Can we run the other half of the generation ?

## q-041be3 | 2026-12-12T11:08:42Z | session d8290c34 | typed
This was a plan passed to you, why am I choosing a direction?

## q-6c28ae | 2026-12-12T11:18:04Z | session d8290c34 | typed
Yes

## q-21f3f3 | 2026-12-12T20:40:33Z | session d8290c34 | typed
What is the current status?

## Change since HEAD (HEAD d5192ef)
```
(no tracked changes)
```
New untracked files:
c3patch.py
judge.py
out/calib/answers/jhsg-1.txt
out/calib/answers/jhsg-2.txt
out/calib/answers/jhsg-3.txt
out/calib/answers/jhsg-4.txt
out/calib/answers/jhsg-5.txt
out/calib/answers/jhsg-6.txt
out/calib/answers/jhsg-7.txt
out/calib/answers/jhsg-8.txt
out/calib/answers/xqrx-1.txt
out/calib/answers/xqrx-2.txt
out/calib/answers/xqrx-3.txt
out/calib/answers/xqrx-4.txt
out/calib/answers/xqrx-5.txt
out/calib/answers/xqrx-6.txt
out/calib/answers/xqrx-7.txt
out/calib/answers/xqrx-8.txt
out/calib/jhsg/1.png
out/calib/jhsg/2.png
out/calib/jhsg/3.png
out/calib/jhsg/4.png
out/calib/jhsg/5.png
out/calib/xqrx/1.png
out/calib/xqrx/2.png
out/calib/xqrx/3.png
out/calib/xqrx/4.png
out/calib/xqrx/5.png
out/pool.png
out/r1/answers/bczx-1.txt
out/r1/answers/bczx-2.txt
out/r1/answers/bczx-3.txt
out/r1/answers/bczx-4.txt
out/r1/answers/bczx-5.txt
out/r1/answers/bczx-6.txt
out/r1/answers/bczx-7.txt
out/r1/answers/bczx-8.txt
out/r1/answers/ddvn-1.txt
out/r1/answers/ddvn-2.txt
out/r1/answers/ddvn-3.txt
out/r1/answers/ddvn-4.txt
out/r1/answers/ddvn-5.txt
out/r1/answers/ddvn-6.txt
out/r1/answers/ddvn-7.txt
out/r1/answers/ddvn-8.txt
out/r1/answers/pvnz-1.txt
out/r1/answers/pvnz-2.txt
out/r1/answers/pvnz-3.txt
out/r1/answers/pvnz-4.txt
out/r1/answers/pvnz-5.txt
out/r1/answers/pvnz-6.txt
out/r1/answers/pvnz-7.txt
out/r1/answers/pvnz-8.txt
out/r1/answers/wkdn-1.txt
out/r1/answers/wkdn-2.txt
out/r1/answers/wkdn-3.txt
out/r1/answers/wkdn-4.txt
out/r1/answers/wkdn-5.txt
out/r1/answers/wkdn-6.txt
out/r1/answers/wkdn-7.txt
out/r1/answers/wkdn-8.txt
out/r1/bczx/1.png
out/r1/bczx/2.png
out/r1/bczx/3.png
out/r1/bczx/4.png
out/r1/bczx/5.png
out/r1/ddvn/1.png
out/r1/ddvn/2.png
out/r1/ddvn/3.png
out/r1/ddvn/4.png
out/r1/ddvn/5.png
out/r1/lineup_author_all.png
out/r1/pvnz/1.png
out/r1/pvnz/2.png
out/r1/pvnz/3.png
out/r1/pvnz/4.png
out/r1/pvnz/5.png
out/r1/seed_101.npy
out/r1/seed_202.npy
out/r1/seed_303.npy
out/r1/seed_42.npy
out/r1/wkdn/1.png
out/r1/wkdn/2.png
out/r1/wkdn/3.png
out/r1/wkdn/4.png
out/r1/wkdn/5.png
out/r2/answers/htkz-1.txt
out/r2/answers/htkz-2.txt
out/r2/answers/htkz-3.txt
out/r2/answers/htkz-4.txt
out/r2/answers/htkz-5.txt
out/r2/answers/htkz-6.txt
out/r2/answers/htkz-7.txt
out/r2/answers/htkz-8.txt
out/r2/answers/sxpg-1.txt
out/r2/answers/sxpg-2.txt
out/r2/answers/sxpg-3.txt
out/r2/answers/sxpg-4.txt
out/r2/answers/sxpg-5.txt
out/r2/answers/sxpg-6.txt
out/r2/answers/sxpg-7.txt
out/r2/answers/sxpg-8.txt
out/r2/answers/whnv-1.txt
out/r2/answers/whnv-2.txt
out/r2/answers/whnv-3.txt
out/r2/answers/whnv-4.txt
out/r2/answers/whnv-5.txt
out/r2/answers/whnv-6.txt
out/r2/answers/whnv-7.txt
out/r2/answers/whnv-8.txt
out/r2/answers/xwvw-1.txt
out/r2/answers/xwvw-2.txt
out/r2/answers/xwvw-3.txt
out/r2/answers/xwvw-4.txt
out/r2/answers/xwvw-5.txt
out/r2/answers/xwvw-6.txt
out/r2/answers/xwvw-7.txt
out/r2/answers/xwvw-8.txt
out/r2/htkz/1.png
out/r2/htkz/2.png
out/r2/htkz/3.png
out/r2/htkz/4.png
out/r2/htkz/5.png
out/r2/lineup_author_all.png
out/r2/seed_101.npy
out/r2/seed_202.npy
out/r2/seed_303.npy
out/r2/seed_42.npy
out/r2/sxpg/1.png
out/r2/sxpg/2.png
out/r2/sxpg/3.png
out/r2/sxpg/4.png
out/r2/sxpg/5.png
out/r2/tally.txt
out/r2/whnv/1.png
out/r2/whnv/2.png
out/r2/whnv/3.png
out/r2/whnv/4.png
out/r2/whnv/5.png
out/r2/xwvw/1.png
out/r2/xwvw/2.png
out/r2/xwvw/3.png
out/r2/xwvw/4.png
out/r2/xwvw/5.png

```diff

```

## Pictures (open each with Read)
- D:\Unreal\Projects\PGenAusLandscape\Tools\c3patch\out\r2\htkz\1.png (497374 bytes, sha256 b6f801b9e2438d08)
- D:\Unreal\Projects\PGenAusLandscape\Tools\c3patch\out\r2\sxpg\1.png (495014 bytes, sha256 dbad49cef3f94cdc)
- D:\Unreal\Projects\PGenAusLandscape\Tools\c3patch\out\r2\whnv\1.png (498098 bytes, sha256 60cd5b61b7215407)
- D:\Unreal\Projects\PGenAusLandscape\Tools\c3patch\out\r2\xwvw\1.png (499694 bytes, sha256 84d6703d1d4fa313)
