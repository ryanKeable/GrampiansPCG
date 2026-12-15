# Crest line: run record (2026-12-11)

Card `Resources/Docs/Kanban/backlog-crest-line-layer-2026-12-11.md`; go-ahead `.claude/go-ahead/2026-12-11-crest-line.md`. Builder: this session (opus), no subagent builders. Python with numpy, Pillow, matplotlib already installed; nothing downloaded, so no new licences.

## How to rerun

```
cd .scratch/crest-line/scripts
python measure.py      # the real strip: spacings, drops, cross-sections -> out/measure.json
python crest.py        # Seeds 42 101 202 303 -> out/seed<N>.npz, .json
python sheet.py try3   # pictures -> out/try3_*.png, out/try3_numbers.json
```

## Spreads taken from real ground (`out/measure.json`)
- Peak spacings on the 16 km strip outside the ridge gap: 20 values, 120-1340 m. The generator draws from the 16 that are 200 m or more (the minimum gap), times 0.8-1.2.
- Peak-to-saddle drops: 24 values, 8-204 m. The generator draws from the 21 that are 20 m or more (04's detector floor).
- C3: bearing +5°, bends 68 m std (190 m max), crest 462-913 m, summit at y 3450. C5: bearing −13°, bends 105 m std, crest 765-989 m, summit at y 1330.
- Cross-sections about the crest (C3, C5; thirds): both sides fall about 30-45 m in the first 100 m. C3's west side is concave (an exponential fits within about 0.03 of the normalised drop); C5's is nearly a plane.

Fitted to C3 (to note on the card): start x 900-1500 m; the cliff's share of the relief falls from all of it at a 550 m crest to half at 900 m; cliff width 450-600 m south, 300-400 m north. From the objective: bearing 0-15°, summit in y 2600-3700, apron 5-9° south and 11-15° north, base level 372 → 318 m.

## Tries
| Try | Change | What the picture showed (builder's read) |
|---|---|---|
| 1 | Peaks and saddles as a crest-height curve; the bump fades down the dip slope with a fixed width (`out/crest_try1.py.txt`) | The crest breaks into knobs, but every peak and saddle smears into a straight E-W bar on the dip slope (failure 16's fault). A straight line across the east valley at Seed 101's summit row. |
| 2 | Each peak a single soft shape on the line, sized by its drop and its gaps; saddles are the ground between (`out/crest_try2.py.txt`) | Most bars gone. Bars remain where two peaks sit close (the shape was as wide across as the longer gap). The east line remains. |
| 3 | Shape no wider across than along, and the long side at most twice the short; the apron and east ground follow the crest height smoothed over 1.5 km (`scripts/crest.py`) | No E-W bars. The east line is a soft tone change. Try budget used up: 3 of 3. |
| 4 (author: "Fix it at the source", seams only; builder subagent, opus) | The trend shapes only the crest and about 400 m around it; the far dip slope, apron and east ground follow the relief smoothed along y (sigma 500 m). The apron curve starts at exactly the apron height: before, it added a fixed 10 m, which made a 10 m step at the crest wherever the apron was 0 (the south). Each cause was shown on one Seed first (`out/check_seam*.png`) | The summit-row E-W edges and the thin N-S line along the south crest are gone; peak layouts, summits and detector counts are the same as try 3. Short dark/bright pairs across the crest remain where peaks sit close (42 y 1290, 202 y 460, 303 y 1000), the same as in try 3 |

## Unverified or weak
- The backing search could only use C3's stretch and C5's: the strip is 16 km, and with the gap excluded, all 4 km windows lie at 0-1 km or 6.8-12 km south of the strip's north edge. All four Seeds matched C3's stretch best, mostly on its big northern summit bump; r = 0.44 (Seed 202) to 0.78.
- The layer has no texture, by design, so every Seed is a smooth sweep beside real ground.
- Seed 42 shows a thin lit seam on the east face south of y 1100, where peak shapes sit on the cliff.
- The detector is 04's step 4c (`crest_extremes`), with a 2 km running mean; on a 4 km Seed panel the mean is edge-padded.
