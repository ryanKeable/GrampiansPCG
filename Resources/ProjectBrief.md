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
- At all times, the AI will confer with me over ambiguoity and assumptions for tasks and processess
- All AI developed work will be generated in a way as to be easily readable/parsable and editable by myself or explained in simple terms if knowledge gaps exist
- AI will independently fact check and review work it's created on the assumption that it may be incorrect or have drifted from the intended purpose
- All planning done via an AI agent will adhere to the Matt-Pocock skills templates for wayfinding and grilling
- All AI planning will be done with higher tier models such as Opus or Fable with high reasoning while development, research and execution tasks will be executed by lesser models as required
- CI planning will be important to reduce bottlenecks created by simultaneous agents requesting to work in the editor or with assets/scripts at the same time
- GITNexus will be used to maintain a memory map of the project that orchestrators and planning sessions can refer to for exsiting functionality and utilities that can be used or will be impacted by development
- All tasks that produce work will be segemneted and broken down so that they are single purpose in design and intent 
- Critical thinking should be applied to all problems or hurdles as there are often more than one solution to a given task. However no solutions should break the rules  


DEFINITION OF DONE:
A 4x4 km (16 square kilometer) AAA real time rendered diorama explorable as a fly over running at 60fps built as a windows app   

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
- classify terrain modelling as a set of rules based on research (tectonic shifts, geological make up, ancient volcanic/river activity, erosion)
- build an offline simulation of those forces and calibrate it against the Vicmap DEM (Python prototype first)
- port the calibrated simulation to C++ and PCG graphs that generate terrain offline in the editor; a landscape is a recipe (a Seed plus author-set dials such as erosion amount and tectonic force)


(Added during M01 planning, proposed, not original brief; see Resources/Docs/Plan.md. M03, M04 and M08 above were revised on 2026-11-17 to match the offline-simulation decision.)

04 - Seeded runtime terrain
- Prove baked terrain cooks and loads in a Shipping build and bake the 4x4 km Patch from a recipe (Seed plus dials) with a visible bounded edge.

05 - Real-data rules and review Seeds
- Apply cited Grampians data rules (DEM, EVC) to the terrain and name the three review Seeds.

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
