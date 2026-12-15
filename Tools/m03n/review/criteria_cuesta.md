# Review criteria: form grade, the cuesta (crest line and dip slope) (M03N, try 3)

The card: Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md. The method: Resources/Docs/method-objective.md. Forms list and methods: Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md.

You grade one form against the same form in the reference relief (C3 and C5), on Seeds 42, 101, 202 and 303. The reference picture and DEM are a loose benchmark: the form must read as the same kind of form, in the same place in the west-to-east order and with the same connections, with its position, size and shape within the range C3 and C5 show. Numbers only diagnose; the pictures judge. Send back if any Seed's the cuesta (crest line and dip slope) would not pass as C3's or C5's the cuesta (crest line and dip slope) to someone who knows the reference, and say which Seed and what is wrong in a way the builder can act on.

1. The picture Tools/m03n/out/forms_gen/r3/cuesta.png shows C3, C5 and the four Seeds with the form drawn on by the same script. Open it and Tools/m03n/out/forms_gen/r3/relief_set.png (whole Patches, same colours and light). For the reference alone: Tools/m03n/out/forms_ref/cuesta.png, Tools/m03n/out/ref_c3_c5.png, Tools/m03n/out/ref_ring.png (neighbouring cells).
2. Measures for C3, C5 and each Seed: Tools/m03n/out/forms_gen/r3/measures.json, key "cuesta". A Seed far outside the C3-C5 range on a measure is a lead to check in the picture, not a fail by itself.
3. Specific to this form: A single north-south ridge crosses the whole Patch; gentle dip slope on the west, steep face on the east; the crest bends and changes height along strike, with notches; the cross-section (lower row) has the reference's shape: dip slope fairly straight, east side steep then waning.
4. The stamp on the picture names the commit and a heights hash; it must match the claim.
