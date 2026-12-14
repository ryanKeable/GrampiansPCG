# Real 1 km windows with cliffs, gullies and a valley floor (2026-12-14)

Visible feature it explains: whether a real, uncondensed 1 x 1 km of the Grampians DEM already shows cliffs, gullies and a valley floor together.

The author's words (2026-12-14): "are there any 1x1 km patches in the whole DEM that have cliffs, gullies and a valley floor"

Method (the builder's own thresholds, not from a source; they could be too strict or too loose): every 1 km window of the 10 m Vicmap DEM clip (50 x 50 km), 250 m apart. Cliff = a 10 m cell steeper than 45 deg; gully = a cell on a slope over 15 deg cut 4 m or more below the 50 m smoothed ground; valley floor = a cell under 4 deg in the lowest fifth of the window's height range. A window passes with cliffs >= 1%, gullies >= 3%, floor >= 15% and relief >= 150 m. Script and picture: `Tools/c3patch/out/km1/scan_forms.py`, `scan_forms.png`.

## Result
- 2977 windows have cliffs and gullies with 150 m+ relief; 17 also have a valley floor; 7 distinct places (windows 1 km apart).
- Each is a cliffed slope or spur falling to flat ground; relief 190-370 m, against about 540 m crest-to-floor in C3's north kilometre.
- Window 4 (DEM row 3950, col 2900) is the closest in layout to C3: cliffed ridge on the west, apron, floor to the east. It overlaps C3's south edge, 1 km east of C3's west side.
- None holds an east mountain face as well (the scan did not ask for one; Q2 of `patch-1km-2026-12-14--condensing-c3.md` asked for all four and found none that read like C3).

## So what for the Patch
- A real km with cliffs, gullies and a floor exists, at about half C3's relief and without the east range. Using one would trade the east mountains and C3's height for real, unsqueezed ground.
