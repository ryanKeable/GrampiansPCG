# Reviewer 1 result: fix4f_hill (vision review, by eye)

All 17 crops were seen: `00_whole_patch.jpg` and the 16 tiles. Ten tiles came from `Tools/data/vision_fix4f_r1/`. The six the size hook blocked came from the re-exports in `Tools/data/vision_fix4f_r1b/`: E2000_N3000, E0000_N2000, E1000_N2000, E0000_N1000, E1000_N1000 and E0000_N0000. I opened each image once.

## Step 1 answer (written before any tile was opened)
C3's range is a broad, lobed block. Its crest climbs from about 550 m in the south to about 900 m in the north. Its west side is cut into big spurs and re-entrants (the contours zig-zag), and its high ground spreads west to the NW corner. The output's range is a narrow, straight, nearly N-S ridge. The west side has straight, evenly spaced, parallel contours: a flat tilted plane with no spurs. The ridge keeps most of its height and its cliff all the way to the south edge, where C3 lowers and breaks up. On the east side the output has a broad, smooth, wide apron with parallel contours. C3's cliff is ragged and swings NE to about 1900 m E at the north edge.

## Ranked differences, worst first (all tiles seen)
| rank | where (m E, m N) | C3 | output | landform |
|---|---|---|---|---|
| 1 | 0-1500 E, 0-4000 N | broad massif; west side cut into spurs and re-entrants (e.g. a deep west-side re-entrant at (800-1000, 2300-2600) and gullies at (1100-1350, 2550-2700)); crest rises south to north | narrow straight ridge; west side a flat plane with straight parallel contours; no re-entrants reach the crest | dip slope / crest |
| 2 | 1300-2150 E, 3000-4000 N | ragged escarpment: deep bays and buttresses; the cliff top swings NE and the cliff still stands at (2000-2150, 3750-4000) | straight uniform N-S wall at ~1400-1600 E; no cliff east of ~1650 E; crest 400-600 m west of C3's cliff top at the N edge | cliff / bay / spur |
| 3 | 1150-1500 E, 1000-2100 N | narrow cliff (~150 m wide) below a summit of ~640 m, with small knobs on top | a huge dark rectangular wall ~300 m wide with ruler-straight sides, ~100 m too high (peak 735 vs 639); parallel bands across the face; a straight E-W step at N ~1300 | cliff (artefact: rectangular wall) |
| 4 | 3200-4000 E, 1400-2500 N | irregular hill, long N-S, with a SW tail spur and a valley; separate knolls at (3720, 2400) and (3950, 2800) | smooth perfect ellipse dome, tilted NE-SW, glossy even shading, no knolls | hill (artefact: unnaturally regular) |
| 5 | 3000-4000 E, 0-1000 N | dissected SE upland to ~590 m: branching N/NE ridges, a valley between them, a steep north-facing NW-SE scarp at (3400-4000, 700-900) | plain ramp rising east with straight N-S contours; only small rough bumps in the SE corner (~520 m) | upland / spur / scarp |
| 6 | 0-1000 E, 0-3000 N | smooth low plain at the west edge (305-326 m) rising into a clean dip slope with spurs and gullies | west edge 50-75 m higher (351-380 m); the whole slope is mottled with noise blotches, small closed contours and WSW-ENE creases | dip slope / floor (artefact: noise) |
| 7 | crest line 1130-1400 E, 1300-3000 N | wavy cliff top with buttresses, smooth summit knobs | knife-straight crest edge at ~1370-1400 E from N 2000 to 3000; a sawtooth/staircase edge at (1130-1200, 1300-2000); speckled knobs at (1250-1350, 2000-2200) | crest (artefact: straight edge, staircase) |
| 8 | 1150-2000 E, at N ~280, ~800 and ~1300 | nothing | three straight E-W steps/stripes across the face and apron; contours kink where they cross | apron (artefact: stripes) |
| 9 | 1000-1400 E, 0-1000 N | range lowers and breaks into separate knobs, e.g. at (1100, 850), (1050, 400), (1200, 150), with a hollow west of them at (800-900, 200-400) | one continuous straight ridge and cliff to the south edge, with streaky, noisy shading | crest / hill |
| 10 | 0-1000 E, 3000-4000 N | rises to ~800 m in the NW, with curving concave contours, a deep gully at (800, 3300) and gullies at (550, 3950), (720, 3950) | ~140 m lower (657 vs 798); straight N-S contours | dip slope / gully |
| 11 | 1500-2700 E, 1000-4000 N | apron with straight diagonal contours; the floor starts closer to the cliff | apron 40-60 m higher (lowest point 436 vs 393 in E1000_N2000) and wider; a convex fan bulge with chevron contours at (2100-2400, 3000-4000) | apron |
| 12 | (1650, 3150) to (1950, 3950), and 1600-2000 E at N ~3300 | bays and gullies | a thin straight diagonal bench line down the lower east face, plus an E-W shading streak | cliff foot (artefact: straight line / streak) |
| 13 | (2450, 2000) to (2850, 2950); (2850-2950, 3300-3800) | a clear low step (small scarp) where the apron meets the floor | a smooth fade with evenly spaced contours; no step | apron |
| 14 | 2600-2900 E, 0-400 N | a gentle NE swell to ~410 m that leads into the SE upland | flat, max ~358 m | floor |
| 15 | 2000-3000 E, 1000-2000 N | faint shallow drainage lines | similar, a little smoother | floor (minor) |
| 16 | 3000-4000 E, 3000-4000 N | flat floor, 360-405 m | flat floor, 362-397 m; matches | floor (no real difference) |

### What moved, and why
- **Mid-range wall 7 to 3:** tile E1000_N1000 shows it is the most artificial single feature: a ~300 m wide rectangular wall, ~100 m too high, with straight sides and banding.
- **Dip slope 8, split into 6 and 10:** tiles E0000_N0000/N1000/N2000 show the noise and the too-high west edge cover the whole west third, not just the NW. The NW being too low and lacking gullies stays as its own item (10).
- **New 7 (crest edge artefacts):** this is only visible in the core tiles E1000_N1000 and E1000_N2000.
- **Stripes 6 to 8:** a third stripe was found at N ~1300; the item moved down only because new, larger items went above it.
- **South-end knobs 5 to 9:** this is real, but less striking than the core artefacts.
- **Older items 9-14 moved to 12-16:** pushed down by the new items. Rank 11 gains the apron fan bulge (new) and rank 13 gains a second step location (new).
- **Rank 1 gains** two named west-side re-entrants (new), seen in E0000_N2000 and E1000_N2000.

## Hint marks
| # | mark | reason |
|---|---|---|
| 1 | real | in the north, C3's cliff top runs NE to ~1800-2150 E; the output's crest stays at ~1450 E |
| 2 | misnamed | the output face is not gentle. Its cliff is straight and sits further west (face ~1380-1500 E vs C3's 1400-1650 E in E1000_N2000), so this box falls largely on the output's apron. Really: cliff line out of place and lacking bays |
| 3 | real | C3's NW dip slope has big curving re-entrants and gullies; the output's is a plane with straight contours, and ~140 m lower |
| 4 | misnamed | C3's high ground in this row reaches east on a buttress between cliff bays (~1500-1600 E). The output has a straight crest at ~1400 E and no buttress. Really: missing buttress/spur |
| 5 | misnamed | this is apron, not face. C3 has a shallow bay in the apron at (1250-1350, 500-650); the output's apron is straight, with an E-W stripe artefact at N ~800 |
| 6 | real | C3's summit is a broad, high block (800-900 m) that stands well above its bays; the output's crest is a thin ridge |
| 7 | real | C3's south end breaks into separate ~200 m knobs; the output is a continuous strip with only fine, streaky noise |
| 8 | real (was can't judge) | C3's face here has bays and hollows (e.g. a re-entrant at (1400-1500, 2200-2400)); the output's face and apron are straight-sided |
| 9 | real (was can't judge) | the output's cliff top here has a sawtooth/staircase edge and speckled knobs; C3's is a smooth summit knob |
| 10 | real | E1000_N1000 shows the output's broad rectangular over-steep wall where C3 has a narrow cliff (rank 3) |
| 11 | real | C3 has a steep north-facing NW-SE scarp at (3400-4000, 700-900); the output has a plain ramp |
| 12 | real (was can't judge) | the output's wall starts further west (~1170 E) and is steeper and wider; C3 has summit knobs on top of a narrower cliff |
| 13 | misnamed | C3's cliff and gullies sit here because its escarpment swings east in the north. The output has its lower east face here, with a straight diagonal bench artefact. Really: cliff line further east in C3 |
| 14 | real (now full view) | C3 has a distinct knob at (1000-1200, 150-450) with a hollow to its west at (800-900, 200-400); the output is an even ramp ending in a cliff |
| 15 | misnamed (was can't judge) | the crest is about the same height (output 745 vs C3 755 in E1000_N2000). The crest stands less proud because the output's east apron is 40-60 m higher and the west-side gullies at (1100-1350, 2550-2700) are missing. Really: apron too high, west gullies missing |

## Could not judge
- Nothing left blocked. Heights are read from 20 m contours and peak/low labels, so they are approximate.
