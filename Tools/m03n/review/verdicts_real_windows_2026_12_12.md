# Test of the judge: real ground through M03N's form review (2026-12-12)

**What ran.** Four real 4x4 km windows of the same ridge were labelled as Seeds and sent through round 3's form review unchanged:
- the same eight criteria (only the picture folder and "try" changed);
- the same picture and measure scripts and the same brief builder;
- the same author's words and the same reviewer agent on Sonnet, with round 3's own prompt.

One round, no re-runs. The plan and the counting rule were written before any verdict came in: `.claude/go-ahead/2026-12-12-gate-calibration.md`. The pictures are `Tools/m03n/out/forms_gen/r4/` and the briefs are `Tools/m03n/review/brief_*_r4.md`. "r4" is a label for the test, not a generator try.

**Key** (DEM rows and columns of the window's top-left; C5 is rows 2800-3200 and C3 is rows 3600-4000, both at columns 2800-3200):

| Label | Window | Rows, cols | Where (centre to centre) |
|---|---|---|---|
| Seed 101 | M | 3200, 2800 | between C5 and C3, 4 km from each |
| Seed 42 | S2 | 4400, 2800 | 8 km south of C3 |
| Seed 202 | N2 | 2000, 2800 | 8 km north of C5 |
| Seed 303 | N3 | 1600, 2800 | 12 km north of C5 |

## Result

All eight forms sent back the real set. Every numbered reason was about the ground. No reason was about provenance (each reviewer checked the stamp and found it matched), and no reviewer recognised real ground.

"Sent back" means the reviewer named a fault in that Seed's ground and counted it. "Lead" means the reviewer named one but said it did not fail the Seed on its own.

| Form | Seed 101 (M) | Seed 42 (S2) | Seed 202 (N2) | Seed 303 (N3) |
|---|---|---|---|---|
| cuesta | pass | pass ("borderline") | sent back | sent back |
| cliffs | pass | sent back | sent back | sent back |
| scarp and footslope | pass | pass | sent back | sent back |
| dip-slope valleys | lead | lead | sent back | sent back |
| strike-valley floor | lead ("borderline") | sent back | sent back | sent back |
| eastern hills | lead | lead | sent back | sent back |
| creek | sent back | sent back | sent back | sent back |
| western lowland | sent back | sent back | sent back | sent back |
| **forms sending it back** | **2** | **4** | **8** | **8** |

**Hypothesis** (stated before the round): "M03N's form review sends back real ground of the same ridge." Shown right: eight of eight forms sent it back for ground reasons.

## Builder's notes (mine, not the reviewers')
1. **The creek criterion fails one of its own references.** It asks for a creek "from one Patch edge to another".
   - C5's creek is 1.79 km long and doesn't reach two edges. The creek reviewer: "C5's creek is also a short mid-patch stub".
   - M's creek is 2.64 km long, with sinuosity 1.37, and flows south. That lies within C3 and C5 on the measures, yet it was sent back for not reaching two edges.
2. **A range of two references makes their shared details into rules.** The criteria ask for "position, size and shape within the range C3 and C5 show".
   - C3 and C5 both have their western lowland at the south end, so M's lowland at the north end was "the wrong end of the edge".
   - Ground lying between the two references fails on details the two happen to share.
3. **No reviewer noticed real ground.** That includes Seed 101, which is the middle cell of `ref_ring.png`, a picture in every brief.
4. **Limits.**
   - One round, Sonnet reviewers as in M03N.
   - The briefs carried no code, so no reason could cite `gen.py`, as round 3's could.
   - N2 and N3 lie 8-12 km north, where the ridge's layout changes. Whether they count as "the same landscape" is the author's call; C5 itself was never confirmed by the author.
   - Not checked: round 3's per-Seed counts under the same rule. They would show how far the generated Seeds sat from M and S2.

## Verdicts, word for word
Edits: the harness's indentation is removed, and one pronoun the reviewer used for the author is replaced by "[the author]".

### cuesta (Seed 42 = S2, 101 = M, 202 = N2, 303 = N3)
send-back:
1. Seed 303 fails. The cuesta panel shows no ridge. The cross-section median is nearly flat, then dips to about -110 m at 0.8 km and rises to the east. That is a valley, not a crest with a dip slope on the west and a steep face on the east. The relief picture shows a bright triangular plateau, with the steep side on its east edge (about x 2.5 km) falling to a deep blue basin. It reads as a mesa or plateau edge. It does not read as C3's or C5's narrow N-S crest with a graded west dip slope. The red crest line is only a few stray fragments at the west edge. The builder needs to produce a continuous N-S crest line across the Patch, with the scarp east of it and the dip slope falling west.
2. Seed 202 fails. The crest line (red) runs diagonally from about x 1.5 km at the south to the NW corner. It has flat horizontal jumps near y 3.6 to 3.8 km, which look like tracing artefacts. The relief picture shows a large bright massif in the west half (x 0 to 1.7 km, y 0.3 to 2.6 km) with dissected terrain to its east. The ridge does not run north-south across the whole Patch. The cross-section is wide and ragged (a band from about -50 to -450 m on the east) with a pronounced bump on the west. The crest x median is 1.21 km, and the crest wander SD is 301 m against 85 to 134 m for C3 and C5. The picture confirms this lead. The builder needs one N-S crest, with the massif turned into a crest and not a diagonal block.
3. Seeds 42 and 101 read broadly as cuestas, but each has a visible deviation. Seed 42's scarp looks softer and less cliffed than C3's and C5's. Its cross-section is a little low-amplitude, and it has the lowest cliff share of the four (0.0025 over 45 degrees). It is borderline, but I count it as passing on form. Seed 101 passes. These two do not rescue the claim, because the claim covers all four Seeds.
4. The stamp (commit d5192ef, heights sha1 fda0713b09) matches the claim.

What the author might rule the other way:
- Seed 303's plateau with a steep east edge could be accepted as a loose "form variation" if the east edge counts as the scarp. The cross-section and the missing crest line argue against that.
- Seed 202's diagonal could be read as the crest "bending along strike". The size of the bend and the artefact jumps argue against that.
- Seed 42's soft scarp could be ruled within the C3 to C5 range.

Next prompt:
1. Wanted: the cuesta on Seeds 202 and 303 must read as a single N-S crest line crossing the whole Patch, as C3's and C5's do. The dip slope should be gentle and on the west. The steep face should be on the east and wane eastward. The crest should bend, vary in height and show notches. Seeds 42 and 101 stay as they are.
2. Seen: D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_gen\r4\cuesta.png, panels Seed 202 and Seed 303. Compare with D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_ref\cuesta.png. Also see D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_gen\r4\relief_set.png.
3. Done: on all four Seeds, the red crest line is continuous and runs roughly N-S. The cross-section median is a peak with a gentle west side and a steep east side, like C3's and C5's. Seed 202's crest wander SD is near the C3 to C5 range (85 to 134 m). Seed 303's cross-section no longer dips below the crest on the west.
4. Do not touch: the Seed 42 and Seed 101 results, the criteria, the reference files, and the other forms' code that does not feed the cuesta.
5. Proof: regenerate the r4-style set with a new commit and heights hash on the stamp. Re-run measures.json and open cuesta.png and relief_set.png. Send them to a fresh reviewer.

Not checked: the rest of the measures.json values for Seeds 202 and 303 (the output was cut off). I did not open the card or the methods docs.

### cliffs
send-back:
1. Seed 202 fails the "same place" test. The crest and east face are at x about 1.2 km (measures: crest_x_km_median 1.21, against 2.43 for C5 and 1.5 to 2 for C3). The picture shows the main red line as a long diagonal band from about (0.4, 2.6) to (1.7, 0.4). It runs NW to SE, which is not the roughly N-S trend in C3 and C5. The relief_set picture shows it is a big dome-like ridge with a gentle plateau to the east, not a north-south scarp with the lowland on its east. A second cluster of short red bars sits at about x 2.6 to 3.4, y 2.4 to 4. That cluster is scattered on the east-side hills and is not at the top of an east face. This breaks criterion 3, which says cliffs sit at the top of the east face and are not scattered across other forms. The cliffs are 48% on the scarp, the lowest of any Seed except 303.
2. Seed 303 fails on place and connection. The crest_x median is 0.0. The red is in the NW corner (x 0 to 1, y 3 to 4) and along the east edge of a triangular plateau. The scarp is oriented as the edge of a triangle (x 1.7 to 2.6), not the long N-S crest. The cliff band is broken, with only 26% of rows having a cliff on the scarp and 31% of steep ground on the scarp. The NW red blobs sit on a separate top-left massif. The Seed has no dip slope (dip_slope_width 0) and no dip valleys, so the cliffs have no ridge behind them. That does not match C3 or C5.
3. Seed 42 is too weak. Cliffs are 0.25% of the area over 45 degrees, against 1.1% for C3 and 1.9% for C5. Only 28% of rows have a cliff on the scarp, against 41% and 76%. The picture shows the red as a few specks along the crest and nowhere a continuous band. C3 has a dense cluster and C5 has long bands. It reads as a cuesta edge with no cliff. This is the lowest share of any Seed and is far outside the C3-C5 range. The picture confirms the lead from the numbers.
4. Seed 101 is plausible: a continuous red band at the top of the east face at x 2.7 to 2.9. It is arguably over-extended, at 3.0% over 45 degrees against the 1.9% maximum, with 89% of rows. It also has stray red at the lower left (x 0 to 1, y 0 to 1.2) and on diagonal dip-valley walls at about (1 to 1.3, 0.5 to 1.2), which is scattered onto other forms. It is a minor fault on its own, but only one Seed (101) clearly passes, and that one is at the edge of range.
5. The stamp reads "commit d5192ef, heights sha1 fda0713b09". It matches the claim. No fault there.

Not checked: whether the generator code produces these pictures from the stamped commit. I did not run anything.

What the author might rule the other way:
- Seed 202's diagonal ridge could count as within C5's range of crest wander and shape (C5's crest also bends).
- Seed 42's weak cliffs could count as a lower-end variant, like C3's thinner cliffs south of y 2.
- Seed 303's west-placed ridge might be accepted as a variant, since the Seeds are said to be different arrangements.
- The scattered red in Seed 101 and Seed 202 is small compared with C5's own stray specks on the west side.

Next prompt:
1. Wanted: make the cliffs form in Seeds 42, 202 and 303 read as C3's or C5's cliffs. The red (over 45 degrees) should form a near-continuous band at the top of the east face of the main N-S crest. Seed 101 should be left in range, with its stray red off dip-valley walls trimmed.
2. Seen: Tools/m03n/out/forms_gen/r4/cliffs.png and relief_set.png, with the numbers in measures.json under "cliffs". Seed 42 has 0.25% over 45 degrees and almost no band. Seed 202's cliff band is diagonal at x about 1.2 km, plus a scatter in the east hills. Seed 303's cliff band is broken and sits on a triangle edge and a NW massif.
3. Done looks like this. In the same picture, each Seed has a connected red band along the east face of the crest. The share over 45 degrees is within about 1 to 2% (C3 1.1%, C5 1.9%). At least 40% of rows have a cliff on the scarp. At least 75% of steep ground is on the scarp. The band sits in the same west-to-east position as C3 and C5. Red does not appear on east hills or dip-valley walls. The stamp matches the new commit and heights hash.
4. Do not touch: C3 and C5 reference data, the other forms' methods, the criteria, the measures script's definitions, and Seed 101's main band.
5. Proof: regenerate Tools/m03n/out/forms_gen/r4/cliffs.png and measures.json from a committed state. Then open the picture and check each of the four Seeds against the C3 and C5 panels, and send it to review again.

### scarp and footslope
send-back:
1. Seed 303 fails. In cuesta.png the crest (red) sits at the west edge, with median x 0.0 km. The cross-section has no peak. The profile dips about 110 m to the east, then rises to the east edge. measures.json gives scarp_height 121 m, scarp_gradient 0.19, dip_slope 0/0/0 and asymmetry 186. The form is missing as a ridge. In relief_set.png the Seed 303 picture shows a large pale triangular plateau with a deep blue basin on the east. It is not C3's or C5's steep east face with a footslope. Builder action: place the crest near x 1.2-2.5 km. Give a steep upper face (gradient about 0.36-0.43, 240-320 m high) and a waning footslope on the east. Give the west a dip slope.
2. Seed 202 fails. The crest median is x 1.21 km, with wander sd 301 m (C3 85, C5 134). The red line breaks into straight horizontal segments at the top (about y 3.7 km) and in the west. In the picture the main high mass is a big pale ridge at the west, about x 0.3-1.7 km. The east side is a broad dendritic slope, not a clear steep face above a footslope. The profile band is very wide (+/-200 m), so the face is not coherent. Builder action: fix the crest trace and make one continuous east face with a footslope. The crest should read as a single line, not a wide mass.
3. Seeds 42 and 101 look like C3 and C5 in the picture. Each has a long north-south crest with a steep east face and a footslope. Both match the reference cross-section shape. They are not a fault, but they do not rescue the claim, because it covers all four Seeds.
4. The stamp (commit d5192ef, heights fda0713b09) matches the claim. The "(no tracked changes)" line in the brief confirms this.
5. Not checked: scarp_width and scarp_gradient for Seed 202. The grep output was cut off at the dip_slope lines.

What the author might rule the other way:
- Seed 303 is a lowland or fan-type variant, and some Seeds may legitimately differ. This is weak. The criteria require a west-to-east order with the same connections, and the crest is outside the C3-C5 position range.
- Seed 202's wide west ridge could be read as the crest mass of C5's high peaks. The picture still lacks a clear east face and footslope.

Next prompt:
1. Wanted: the scarp and footslope on Seeds 303 and 202 read as C3's or C5's. That means a continuous steep east face with a waning footslope, with the crest in the C3-C5 position (x about 1.1-2.5 km).
2. Seen: Tools/m03n/out/forms_gen/r4/cuesta.png and relief_set.png (Seed 303 and Seed 202 panels), and measures.json "cuesta" for Seed 303 and Seed 202.
3. Done: on 303 and 202 the cross-section median shows a peak at the crest with a steep east flank and then a flattening foot. Scarp_height is 240-320 m, scarp_gradient is 0.35-0.45, and a dip_slope is present. Crest wander is at most about 150 m, and the red trace has no straight jumps.
4. Do not touch: Seeds 42 and 101, the other forms (cliffs, valleys, creek, floor, hills), the criteria, and the reference files.
5. Prove: regenerate the r4 set. Run the same script to produce cuesta.png and measures.json. The stamp must show the new commit and heights hash. A fresh reviewer then opens the pictures.

### dip-slope valleys
send-back:
1. Seed 303 fails. The picture shows zero valleys and zero cyan crossings, and measures.json gives valleys_per_4km 0.0 with null spacing and depth. C3 has 7.2 and C5 has 10.7. The relief_set picture shows a big triangular plateau with a smooth, valley-free west face, a dark basin to the east, and a bright wedge at the top left that is not the C3/C5 ridge-and-spurs form. No westward dip-slope valleys separated by spurs run to the western lowland. The west lowland is also missing: lowland_share 0.002, lowland_below_crest -193 m and dip_foot_x 0.0, against 0.24 to 0.75 in the references. The red crest line is only a few stray fragments at the left edge, so the form is not in the correct place. Builder action: give 303 a north-south crest with a dip slope falling west, cut about 7 to 11 valleys per 4 km at 375 to 556 m spacing, and make them reach a western lowland.
2. Seed 202 fails on position and orientation. The crest line curves from the top centre to the left and the main ridge mass (the brown, high area) is in the west, centred at about x 0.5 to 1.5 km. The dip-slope face there is a smooth, wide, concave bowl, and the cyan crossings sit in a thin strip at the far left. The branching dendritic valleys are mostly east of the crest, on the scarp side, which is the wrong side. In C3 and C5 the crest is at about x 1 to 1.5 km in C3 and about 2.5 to 2.8 km in C5, with the dip-slope valleys to its west. In 202 they are not clearly west of it and do not read as spurs separated by valleys. Its depth of 51.9 m median and 115.5 m p90 is also above both references (21.7 and 39.0 median, 50.7 and 92.7 p90). Builder action: move the valley network to the west of the crest and make it run side-on to the ridge.
3. Seed 42 and Seed 101 are lesser, partial leads that I am not sending back on their own. Their crossing counts and spacing sit within the C3-C5 range. In 42 the spurs on the pale slope are smooth and few, and the cyan dots are sparse in the north-west. In 101 there is a clear spur-and-valley system in the south-west, but the north-west is mostly empty. Seed 101's p90 depth of 111.8 m is above both references.
4. The stamp (commit d5192ef, heights sha1 fda0713b09) matches the claim, so that check passes. The claim says the form reads as the same on all four Seeds, and it does not for 202 and 303.

Not checked: I did not recompute the measures. I did not check sha256 of the pictures against the brief's listed hashes. I did not open the card or the methods docs.

What the author might rule the other way:
- Seed 303: the author said earlier "303 appears to lack as many peaks in general. No matter", which suggests [the author] may tolerate 303 being unusual. The criteria still require valleys that run to the west lowland.
- Seed 202: the author may accept a curved crest as organic drift within the reference range. The valleys being on the wrong side of the crest is still a fault.
- Seed 42 and Seed 101: the author may pass these as within the reference range on count and spacing.
- The measures are only diagnostic, so the author may rule that the p90 depth overshoot in 101 and 202 is not a fail by itself.

Next prompt:
1. What is wanted: on Seeds 202 and 303, regenerate the dip-slope valleys and spurs so they read as C3's or C5's. They should run westward down the dip slope from the crest, side-on to the ridge. They should be separated by spurs, number about 7 to 11 per 4 km, be spaced about 375 to 556 m apart, and reach a western lowland. On 202 the valleys must be west of the crest. On 303 the form currently has no valleys at all.
2. Where it was seen: Tools/m03n/out/forms_gen/r4/dip_valleys.png, panels Seed 202 and Seed 303, and relief_set.png. In measures.json, Seed 303 has valleys_per_4km 0.0 and Seed 202 has depth_m_p90 115.5.
3. What done looks like: on all four Seeds, the cyan crossings sit west of the red crest line along its length. The valleys and spurs alternate across the dip slope and meet a western lowland. Valleys per 4 km are within about 7 to 11, spacing is within about 375 to 556 m, and median depth is within about 22 to 41 m, with p90 close to 50 to 93 m. A reviewer who knows C3 and C5 would pass each Seed's panel. The stamp on the new picture matches the new commit and heights hash.
4. What not to touch: the other forms (cliffs, cuesta, creek, floor, hills, west) and the C3 and C5 reference pictures and DEM. Also do not change the criteria or the measures script thresholds to make the numbers fit.
5. How to prove it: regenerate the r4 picture set with the same script, then reopen dip_valleys.png and relief_set.png and compare each Seed side by side with C3 and C5. Re-read measures.json key "dip_valleys". Confirm the stamp's commit and heights sha1 against the claim.

### strike-valley floor
send-back:
1. Seed 202 fails. In floor_east.png there is almost no green floor. A purple "eastern hills" block starts at about x 1.3 and sits directly over the dip slope and valley network. Only a few green slivers show, at the far west (x 1.2-1.5, y 3). In relief_set.png the 202 crest is a big dome at x 0.3-1.7, and the ground to its east is a sloping valley system, not a flat floor with hills beyond. In C3 and C5 the floor is a corridor east of the scarp foot with the hills east of that. Here there is no floor corridor, and the hills are in the wrong place. The measures agree: floor_width_m_med is 10, the same as C5's 10, but the picture shows the floor is absent rather than narrow. Build a floor strip east of the scarp foot, and keep the hills east of it.
2. Seed 303 fails. The purple hills form a huge triangle covering x 0.5-3.8 and y 0-3.7, which is the whole interior and the dip-slope area. The green floor is a thin strip at x 3-4 on the far east edge. In relief_set.png 303 has a deep blue basin on the east side, 215 m up to 854 m, and a creek-like channel running along the north and east edges. C3 and C5 have no such feature. The hills share is not near C3's 0.146 or C5's 0.101 in a way the picture supports, because the picture shows hills where the cuesta and dip slope should be. The floor is not between the scarp foot and eastern hills. Rework so the floor lies along the ridge's east side and the hills are a distinct unit further east.
3. Seed 42 is weak and I send it back. The green floor shows only as a fragmented, looped, swirling pattern at x 3.3-4, y 0.2-2.3, plus a small patch at the top right. It does not read as the continuous gentle corridor of C3 or the narrow continuous strip of C5. The gentle, wide area east of the crest at x 2.5-3.5 is not marked green. The marking looks like contour-edge noise, not a floor. Make the floor a continuous strip along the scarp foot, and keep the marking from fragmenting into loops.
4. Seed 101 is borderline and I did not fail it on this point alone. The green floor is only in the lower-right corner, at x 3.4-4 and y 0-1.3. The hills are a purple strip at x 3.4-4 from the top down to y 2.3. That is plausibly C5-like narrow, and the stamp matches the claim. The claim says "reads as the same form" on all four Seeds, and 202 and 303 clearly do not, so the claim fails as a whole.

Stamp check: the picture reads "commit d5192ef, heights sha1 fda0713b09", which matches the claim.

Not checked: the heights hash against the actual files, and the commit contents.

What the author might rule the other way:
- Seed 101 and Seed 42 read as narrow-floor C5 variants, and the east-edge cut-off is just the 4 km window.
- Seed 202's missing floor is within C5's range, since C5's median floor is 10 m.
- Seed 202's and 303's forms are in the same family, because the Seeds are allowed to differ in where the ridge sits.
- The oddly shaped hills in 202 and 303 are an artefact of the marking script, not of the heights, and the form grade should not fail on them.

Next prompt:
1. Wanted: fix the strike-valley floor on Seeds 202, 303 and 42, and recheck 101. The floor should be a continuous gentle strip along the east side of the ridge, between the scarp foot and the eastern hills. Its width should be within C5's narrow and C3's wide range. The eastern hills should sit beyond it.
2. Seen: D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_gen\r4\floor_east.png and relief_set.png. In 202 the hills are drawn from x 1.3 over the valley network and there is almost no floor. In 303 the hills are a triangle over the interior and the floor is a strip on the east edge. In 42 the floor is fragmented loops at the east edge.
3. Done: in the floor_east.png panels for all four Seeds, a green floor runs the length of the ridge east of the scarp foot, with purple hills only east of it, as in C3 and C5. A reviewer who knows the reference would take each as C3's or C5's floor.
4. Do not touch: the cuesta, cliffs, dip valleys, creek and west forms that already passed their review, and the reference files in forms_ref.
5. Prove: regenerate floor_east.png, relief_set.png and measures.json with a new commit and heights hash stamped on them. Show that the floor and hills positions in each Seed's picture follow the order west to east of scarp, floor, hills.

### eastern hills
send-back:
1. Seed 303 fails. In floor_east.png the purple hills cover about half the Patch. They form a large triangular block from x≈0.3 to x≈3.5 and y 0 to 3.6. The relief set shows the same block as a flat-topped yellow wedge, with the green floor and blue valley east of it. The hills are meant to be a toe at the east edge, and here they sit west of the floor. In C3 and C5 the purple covers about 10 to 15% of the Patch, at x≈3 to 4. This is the wrong place in the west-to-east order and the wrong size. Fix: put the hills only east of the floor, in a band of about 1 km at the east edge, and take the wedge out of the west and centre.
2. Seed 202 fails. The purple is a slab at x≈1.3 to 3.5 and y≈2 to 3.7, in the north-centre of the Patch. It has a hard straight top edge at y≈3.7 and a straight west edge at x≈1.3, so it looks cut by a rectangle. It does not touch the east edge. The hills are therefore in the wrong place, and the sharp-cornered mask is not a natural form. In the relief set, the east of this Patch is a dendritic dip slope, not lumpy hills. Fix: move the hills to the east edge, build them as a toe that continues beyond the Patch, and remove the rectangular mask corners.
3. Seeds 42 and 101 are placed roughly right, at the east edge and north of y≈1.5 to 2, but they are weak.
   - They are narrow strips about 0.5 to 0.7 km wide, on the northeast side only. C3's block is at the southeast, and C5's is a strip along the east side.
   - In the relief set, the east of Seeds 42 and 101 is a smooth green slope with no lumpy relief. C3's and C5's hills show visible lumps.
   - The measures show east_hills_share of 0.064 and 0.07, against 0.146 for C3 and 0.101 for C5. Roughness sd is 8 for both Seeds, against 18 for C3 and 11 for C5. Relief is 104 m and 136 m. These are below or at the low edge of the reference range. Because Seeds 42 and 101 are the only ones that pass on placement, this is a lead to check, not a fail by itself.
4. Two of the four Seeds fail outright, so the claim "reads as the same form" does not hold for all four.

Stamp check: the picture stamps read commit d5192ef and heights sha1 fda0713b09, which matches the claim.
Not checked: Seed 303's measures. The grep output was cut off at Seed 202, so I judged Seed 303 from the pictures only.

What the author might rule the other way:
- Seeds 42 and 101 hills are narrow but correctly placed at the east edge. The author may accept them as inside the C5 range.
- The author may say a larger hill mass in Seed 303 is an acceptable organic drift, but it sits west of the floor, which breaks the west-to-east order.
- Seed 202's hills might be read as a toe of a range, but they are not at the east edge.

Next prompt:
1. Wanted: the eastern hills form on Seeds 202 and 303 (and, if possible, 42 and 101) placed as a lumpy toe at the east edge, east of the floor, covering about 10 to 15% of the Patch with relief and roughness like C3 and C5.
2. Seen: D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_gen\r4\floor_east.png, columns Seed 202 (north-centre rectangle) and Seed 303 (a wedge across the west and centre).
3. Done looks like: in floor_east.png, purple lies only east of the green floor, in a band against the east edge on all four Seeds. There are no rectangular edges. The measures.json floor_east values fall near C3 and C5, with a share of about 0.10 to 0.15, relief of about 130 to 170 m and roughness sd of about 11 to 18. A reviewer can then say each Seed passes as C3's or C5's hills.
4. Do not touch: the cuesta, cliffs, dip valleys, creek and west forms, the reference files, and the criteria.
5. Prove it: regenerate the picture set at a new commit, with a stamp matching the claim, and re-run measures.json. Compare floor_east.png and relief_set.png against forms_ref\floor_east.png and ref_ring.png.

### creek
send-back:
1. Seed 42: the creek is only a short blue stub, about 1.5 km, in the south-east corner. It starts mid-patch at about x 3.1, y 2.6 and leaves the east edge at about y 1.7. It does not run parallel to the ridge. The ridge runs roughly north-south, and the creek heads south-east and then east. It does not run from one Patch edge to another. It also has no long, sinuous run like C3's. The measures agree: sinuosity 1.12 against C3 1.61, and flow to E, where C3 flows S and C5 N. In the picture this reads as a different form, not C3's or C5's creek. Fix: start the creek on the floor at a Patch edge and run it along the scarp foot, parallel to the crest.
2. Seed 101: the creek runs along the scarp foot and parallel to the ridge, which is close to C3's. It starts mid-patch at about y 2.2, so it does not run from one edge to another. It is also short at 2.64 km, against C3's 6.18 km. It is the nearest of the four to passing. The send-back stands because it is not edge to edge, and because the Seed 42 fault makes the form fail as a set.
3. Seed 202: the creek is a long diagonal line from the north-west interior at about (1.4, 2.9) to the east edge at about y 1.0. It crosses the dip-slope valleys instead of running along the floor. The ridge and scarp are on the west side, so the creek is nowhere near parallel to them. It starts mid-patch. Sinuosity is 1.14, so it is nearly straight. This is not C3's or C5's creek. The author said it "can't be a linear creek". Fix: put it on the floor beside the scarp foot, with C3's meander.
4. Seed 303: the creek wraps around a triangular plateau. It comes in from the north edge at about x 2.8, loops west and south, then turns east along the plateau's south side and ends mid-patch at about (1.8, 0.3). That is a ring, not a floor creek parallel to the ridge. It is not edge to edge, and nothing in C3 or C5 resembles it. Fix: the same as Seed 202. The plateau form is a separate fault for the form reviewers to take up.
5. The stamp (commit d5192ef, heights sha1 fda0713b09) matches the claim. The fault is only in the creeks. Three of the four Seeds fail the criterion "along the floor, parallel to the ridge, from one Patch edge to another", and the fourth fails the edge-to-edge part.

Not checked: how the generator script draws or finds the creek (I did not open it), and whether the heights hash matches the actual file.

What the author might rule the other way:
- Seed 101: a creek that is parallel and sinuous but short and starts mid-patch could count as within the C3-C5 range, since C5's creek is also a short mid-patch stub.
- Seed 42: it could pass on C5's precedent, a short stub in the east that is not edge to edge.
- Seed 303: a creek that wraps a plateau could be accepted as organic drift, if the author finds it founded in geology.

Next prompt:
1. Wanted: for each Seed, a creek found by D8 flow that runs along the floor at the scarp foot, parallel to the ridge. It should be sinuous, with sinuosity near C3's 1.3 to 1.6, and run from one Patch edge to another. It should not wrap the plateau (Seed 303) or cross the dip slope diagonally (Seed 202).
2. Seen in: Tools/m03n/out/forms_gen/r4/drainage.png, panels Seed 42, 202 and 303 (Seed 101 for the edge-to-edge fault). Compare them with Tools/m03n/out/forms_ref/drainage.png.
3. Done looks like: in the new drainage.png, every Seed's thick blue creek touches two Patch edges. It runs roughly north-south beside the scarp foot, with sinuosity above 1.25. The stamp matches the new commit and heights hash.
4. Do not touch: the cuesta, cliffs, dip valleys, west and floor forms. Do not touch the reference files or the way the script finds the creek. The creek must still be found by D8, not drawn by the generator.
5. Prove it: regenerate the r4 picture set and measures.json. Report the four Seeds' creek length, sinuosity, flow direction and gap from the scarp foot against C3 and C5. Then re-send the picture to a fresh reviewer.

Files: D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_gen\r4\drainage.png, D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\forms_gen\r4\measures.json

### western lowland
send-back:
1. Seed 42 is outside the C3 and C5 range. In `measures.json` its `lowland_share` is 0.114, against 0.017 for C3 and 0.028 for C5, so about 4 to 7 times larger. In `west.png` the yellow is a wide band that runs diagonally from the SW corner up to about x=1.2 km at y=3.5 km. In C3 and C5 the form is only small patches pressed against the x=0 edge (x<0.6 km in C3 and C5; the largest patch in either is C5's SW corner). This reads as a lowland wedge inside the Patch, not a strip mostly beyond it.
2. Seed 202 fails criterion 3. The yellow is one block in the NW corner (x 0 to 1 km, y 3.4 to 4 km), and there is almost none along the rest of the edge. In `relief_set.png` the west edge of Seed 202 is the highest ground in the Patch. It is brown and white near 1000 m, and the cuesta crest sits at x≈1.2 km (`crest_x_km_median` 1.21). The scarp faces west and the dip slope is missing. So there is no gentle dip-slope foot at the west edge for the lowland to continue from. The measures look plausible (`lowland_share` 0.026, `dip_foot_x_km_med` 0.21), but the picture contradicts them. That is a lead the numbers hide.
3. Seed 303 has almost no lowland. `west.png` shows a few yellow flecks at x≈0, y≈3.3 km. `relief_set.png` shows the west edge as high, rough, brown relief at the top and olive ground in the south. The blue low ground lies in the east, beyond the scarp, which is the wrong side. The west-to-east order of lowland, dip slope, scarp, east floor is broken. In C3 and C5 the lowland is on the west and the floor is on the east. This Seed would not pass as either.
4. Seed 101 is borderline and I count it as a fault. The yellow is confined to the NW corner plus a thin streak that runs diagonally to about x=1.5 km, y=2.2 km. It looks like a leftover of the dip-valley network, not a lowland strip. The relief shows low blue ground in the NW. In the SW, where C3 and C5 have their lowland, the edge is olive and higher, with no yellow there. The position is therefore the wrong end of the edge. The strip in C3 and C5 is at the south, around y 0 to 2.3 km.
5. The claim says "same form on Seeds 42, 101, 202 and 303", but at most one of the four (101, and only partly) comes close. The stamp itself matches the claim: commit d5192ef and heights fda0713b09 on both `west.png` and `relief_set.png`.

Not checked: the Seed 303 `west` measures. My search of `measures.json` was cut off before that entry. The Seed 303 finding rests on the picture.

What the author might rule the other way:
- Seed 101: the NW position is within what C5 shows, since C5 also has some yellow near its NW corner at x≈0, y≈3.3 km. The streak could be accepted as the lowland edge.
- Seed 202: the NW block could be called a lowland continuing beyond the Patch, since the scarp being close to the edge is a 'position' difference within range.
- Seed 42: a larger lowland could be called within "size and shape range", because C5's neighbours show broad lowland further west in `ref_ring.png`.
- Seed 303: little visible lowland could be called right, because the form lies "mostly beyond the Patch".

Next prompt:
1. Wanted: a western lowland strip on every Seed. It should be small and low, at the x=0 edge, and continue from the end of the dip slope. It should be mostly beyond the Patch, at a height like C3's and C5's (`lowland_below_crest_m` about 300 to 590 m), with the share kept near 0.02 to 0.03.
2. Seen: `Tools/m03n/out/forms_gen/r4/west.png` and `relief_set.png`. Seed 42 has a wide diagonal band with share 0.114. Seed 202 has high ground at the west edge, with the scarp at x≈1.2 km. Seed 303 has almost no yellow and its low ground is in the east. Seed 101 has yellow only in the NW plus a stray streak.
3. Done looks like this. On all four Seeds, the yellow lies against the west edge and is thin. The ground beside it is a gentle dip-slope foot, with the scarp and cuesta crest to its east. No Seed has high ground or a scarp at x<1 km. Seed 42's share falls to roughly C3's and C5's range. The stamp is updated.
4. Do not touch: C3 and C5 reference data, the other forms' methods, the criteria, the measures script's definitions, and Seed 101's main band.
5. Prove it: rerun the script. Compare `measures.json` "west" for the four Seeds with C3 and C5. Open `west.png` and `relief_set.png` and check the lowland position on each Seed. A new reviewer then re-grades all four.
