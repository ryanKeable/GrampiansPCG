BRIEF:

Casestudy: Using AI for full lifecycle development by building a procedurally generated environment modelled of The Grampians in Unreal


DESCRIPTION:

A casestudy on using AI Development for full lifecycle project development in the Unreal Engine. The demonstratable project being to generate a high fidelity Tech Demo of a procedurally generated landscape modelled off the Grampians in Western Victoria Victoria


EXPECTED BENEFITS:

Referencable documentation and use-cases for full lifecycle project development work using frontier AI models and workflows


OVERVIEW:

Build a high fidelity procedurally generated scene environment in the Unreal Engine modelled off the Grampians in Western Victoria using AI development processess exclusively 


OVERALL GOALS:

- A project vehicle for me to upskill from Unity to the Unreal Engine
- Apply the AI development knowledge I have gained from previous projects into the Unreal platform
- Use a clearly defined and well scoped project deliverable to guide actions and choices
- Investigate and demonstrate the application of expansive research into the project’s topic and it’s development process
- Demonstrate how to use AI to move through the development cycles: ideation, research, prototyping, implementation and refinement for a stated deliverable. 
- Develop tools, frameworks and speficifiations for each phase, especially review and validation 


AI USAGE TENANTS:
- this project will leverage AI to assist in the planning and researching of the project as well as in orchestrating the development of the project's code and assets.
- The AI asks only about forks I would see in the picture; it decides and logs the rest (revised 2026-11-23, independent review: 152 questions asked before, 66 % answered with the AI's own pick)
- All AI developed work will be generated in a way as to be easily readable/parsable and editable by myself or explained in simple terms if knowledge gaps exist
- AI will independently fact check and review work it's created on the assumption that it may be incorrect or have drifted from the intended purpose
- All planning done via an AI agent will adhere to the Matt-Pocock skills templates for wayfinding; grill at milestone start or when the route changes (revised 2026-11-23)
- All AI planning will be done with higher tier models such as Opus or Fable with high reasoning while development, research and execution tasks will be executed by lesser models as required. The planning model judges shape (2026-11-23: a smaller agent once dropped the face-width row)
- CI planning will be important to reduce bottlenecks created by simultaneous agents requesting to work in the editor or with assets/scripts at the same time
- ~~GITNexus will be used to maintain a memory map of the project that orchestrators and planning sessions can refer to for exsiting functionality and utilities that can be used or will be impacted by development~~ (dropped 2026-12-10, clean-harness ticket 08: it was never called in this project)
- One session per sub-goal (revised 2026-11-23: single-purpose tasks led to 16 handoffs and 15-16 compactions)
- Critical thinking should be applied to all problems or hurdles as there are often more than one solution to a given task. However no solutions should break the rules. Common route first: start from what is usually done for the problem (added 2026-11-23)


DEFINITION OF DONE:
A 4x4 km (16 square kilometer) AAA real time rendered diorama explorable as a fly over running at 60fps built as a windows app. "AAA ... 60 fps" is made checkable in `Resources/Docs/Scope.md`: Nanite and Lumen, 60 fps average and 45 fps 1 % lows at 1440p, and author sign-off on the Review shots. Terrain is done when the author signs off Seeds 42, 101, 202 and 303 by eye as new Patches of C3's kind of country, shown beside C3 and C5 (revised 2026-12-09, clean-harness ticket 02: `.scratch/clean-harness/assets/02-objective.md`; replaces the 12 C3 forms in `c3-features.md`, whose reading the DEM partly contradicts)

DEPENDENCIES:

- TBD
- all research, plugins, code libraries, geographic and evironmental data must be sourced from free or open source resources


NOTES:

- With limited domain knowledge on C++ and Unreal I will be heavily reliant on the AI to review itself. This will need to be guided with spcifications and frameworks of existing best practices for these tools for independent review and validation 


PROJECT MANAGEMENT:

- usage of an Internal Kanban board to write and track tasks
- personal git repo for CI
- all documentation to be stored in Resources/Docs
- all source images and references to be stored in Resource/References


MILESTONES:

01 - Project set up
- integreate Unreal with vscode
- integreate Unreal MCP with claude
- detail project scope
- install Unreal PCG frameworks 
- investigate relevant skills/hooks for Unreal development with claude/unreal mcp
- develop CLAUDE rules for project
- develop journalistic review process to meet project's goal 
- plan future Milestones

02 - Research phase
- research grampian's topology, geology, environment and biome classifications
- research PCG terrain and biome techniques and methods
- research additional project dependencies and their usage
- install any other relevant dependencies

03 - Terrain modelling
- 03a: a generator prototyped in Python that makes new Patches of C3's kind of country; the author signs off Seeds 42, 101, 202 and 303 beside C3 and C5 (revised 2026-12-09, ticket 02); the research is a source of ideas, not a test
- 03b: C++ and PCG tools that generate that relief as Mesh Terrain in the editor from a recipe (a Seed plus author-set dials)


(Added during M01 planning, proposed, not original brief; see Resources/Docs/Plan.md. M03, M04 and M08 above were revised on 2026-11-17 to match the offline-simulation decision; M03 revised again on 2026-11-19 (reshape grill: three-stage model, landform schema); split into 03a and 03b on 2026-11-21 (M03 autopsy).)

04 - Seeded runtime terrain
- Prove baked terrain cooks and loads in a Shipping build and bake the 4x4 km Patch from a recipe (Seed plus dials) with a visible bounded edge.

05 - Real-data rules and review Seeds
- Apply cited Grampians data rules (DEM, EVC) to the terrain. The review Seeds are 42, 101, 202 and 303 (decided 2026-12-09, ticket 02).

06 - Vegetation scatter
- PCG scatter of Nanite vegetation and rock following elevation and slope rules.

07 - Sky and lighting
- Sky and Lumen lighting with Nanite and Lumen enabled (metrics gate).

08 - Free-flight camera and HUD
- Free-flight camera and minimal HUD (pick a baked recipe, quit) that loads the Patch.

09 - Performance and Windows packaging
- Benchmark flight, tune to 60 fps average / 45 fps 1% lows at 1440p, ship the Windows build with data attribution.

10 - Water (Should tier)
- Add water to the Patch; does not block done.

11 - Fauna/FX, audio, walk mode (Nice tier)
- Optional polish; does not block done.
