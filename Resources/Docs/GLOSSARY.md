# Glossary

**Milestone**
A numbered phase of the project from the brief (M01, M02, …). On the Kanban board it is an epic card.

**Map**
A milestone's epic card once it has been charted with wayfinder: it holds the destination, notes, decisions so far, and what is not yet specified.

**Card**
A child ticket of a milestone, one single-purpose piece of work on the Kanban board.

**Test & pass requirements**
The numbered criteria a card is reviewed against: what to check, how to check it, and the expected result. Written before the card is built.

**Journal**
The author's write-up of the work being done, kept to meet the case-study requirements. Separate from the project's deliverable.

**Journal entry**
The Journal's write-up of one verified card: what was done, plus the decisions made and why.

**Fact-check**
Verifying a Journal entry's claims against evidence (card notes, reviews, commits, files). Unsupported claims are flagged for the author, not blocked.

**Autopsy**
A Milestone's closing review of process and outcome, appended to its Journal.

**Patch**
The bounded square of generated Grampians-style landscape that is the project's deliverable.

**Seed**
A value that fixes what a Patch generates: the same Seed gives the same terrain.

**Tier**
A feature's priority class: Must, Should or Nice. Only Must items block "done".

**Review shots**
The fixed camera views, taken on the fixed review Seeds, that the user signs off on and compares to reference photos.

**Mesh Terrain**
Unreal 5.8's experimental terrain system, which PCG can drive. The Patch's ground.

**PCG**
Unreal's Procedural Content Generation framework: graphs of rules that create content such as points, meshes and terrain.

**Scatter**
Placing vegetation and rocks over the terrain by rules such as height and slope.

**Rule**
A generation instruction derived from real Grampians data, for example which plants grow at what elevation.

**Stage**
One step of the build order in `Plan.md`, with a check to pass before moving on.

**Bedding**
The flat layers sediment was laid down in. In a cliff face it shows as stripes and ledges.

**Desert varnish**
A thin dark skin of iron and manganese on a rock surface. It hides the rock's paler colour underneath.

**Form**
One landform you can pick out in the reference relief, such as the cuesta, a cliff, the valley or the creek. The generator is built and graded form by form (`method-objective.md`).

**Reference relief**
The real ground the Patch is measured against: C3 and C5, plus the neighbouring cells where they shape C3's or C5's forms. Read from the 10 m Vicmap DEM and its pictures.

**C3, C5**
Two 4x4 km squares of the real DEM on the same ridge. C3 is the main reference; C5 is 8 km north of it.

**Neighbouring cells**
The real squares around C3 and C5. They count where a form reaches into C3 or C5 from outside, for example a range whose spur tips enter the Patch.

**Form grade, overall grade**
A form grade compares one form with the same form in the reference relief. The overall grade compares the whole Patch with C3 and C5. Both are judged on picture and DEM as a loose benchmark; numbers only diagnose.
