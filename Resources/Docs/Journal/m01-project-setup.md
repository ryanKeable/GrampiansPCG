# M01: Project set up

Getting the rules, tools and checks in place so AI agents can build the landscape safely. No landscape yet.

### Scope

- The Patch (the landscape being built) is 4 km by 4 km, with a visible edge and nothing beyond it. The brief's 10 km² was wrong and has been corrected.
- Required: terrain, plants, sky and lighting, free-flight camera, a small menu (enter a Seed, quit).
- Should: water. Extras: animals, sound, walk mode.
- Target: 60 fps average (45 fps worst 1%) at 1440p in a packaged build.
- "AAA" means Nanite and Lumen are on and the speed target is hit. Then the author signs off on fixed screenshots. The AI never judges how it looks.
- Three fixed Seeds (42, 1337, 2026) are used for every review. Same-Seed-same-terrain has since been demoted to a nice-to-have.

### Rules for Claude (CLAUDE.md)

- Explain things with a picture first, saved as a doc, because chat can't show images.
- Read the planning docs in full before planning.
- Say "unverified" when something wasn't checked, and finish every task by showing the check that was run.
- Edit Unreal assets only through the Unreal connection, never as files.
- Only one agent drives the editor at a time.
- Terrain randomness comes only from the Seed.
- Every generation rule cites a free or open-source data source and its licence.
- Cards on the board move through a fixed set of statuses, and builders never mark their own card verified.

### Future milestones

- M02 to M11 now exist on the board, each waiting on the one before.
- M02: research how the Grampians formed. M03: turn that into rules and tools.
- M04 to M11: terrain, real-data rules, plants, sky and lighting, camera and menu, performance, water, then animals and sound.

### Unreal skills and hooks research

- Looked at what tooling already exists for Claude and Unreal.
- Decided to turn on three of Epic's built-in tool sets (Editor, Live Coding, Automation Test) and to guard Claude's writes to assets.
- Decided only one agent controls the editor at a time.
- Testing that the same Seed gives the same terrain is a nice-to-have.

### Build plan

- Terrain: Unreal's Mesh Terrain, driven by the procedural graph tool (PCG). Plants and rocks: PCG scatter.
- Backup if Mesh Terrain doesn't work in a packaged build: build the terrain in code.
- Pre-baked terrain rejected, because terrain must be generated at launch.
- Real data is the Victorian 10 m height map and the Victorian vegetation map (both CC BY 4.0). They're boiled down to a few numbers offline, and only the numbers ship.
- Eight build stages, from a packaged-build test through to animals and sound.

### Installing PCG

- Switched on 12 plugins: PCG, Geometry Scripting and its PCG link, Mesh Partition, Mesh Terrain Mode and its PCG link, Biome Core, Biome Sample, the two Primitives libraries, the PCG Toolset and PCG Python Interop.
- The PCG Toolset, PCG Python Interop and Mesh Terrain Mode work only inside the editor, so they can't ship.
- Water, Niagara and a few other PCG links were left off for now.
- Nine small sample graphs built as examples for later work.
- A new Mesh Terrain starts empty and nothing can fill it yet. The graphs that need that are on the backlog.
- The packaged-build test and the Seed test moved to M02.

### VS Code

- Set up so VS Code understands the Unreal C++ code (IntelliSense) and can attach a debugger to the running editor.
- Short setup note in `Resources/Docs/VSCODE-SETUP.md`.

### Journal process

- Each finished card gets a short journal entry, and where no reason was recorded the entry says so.
- Each milestone ends with an autopsy.
- A `journal` skill does the drafting. It runs when a milestone is closed.

### Unreal connection (MCP)

- Claude can now talk to the running Unreal editor, which has to be open.
- `.mcp.json` points Claude at the editor on port 8000.
- The editor's server was off by default, so a setting was committed to turn it on.

### Core Unreal tools

- Three more tool sets switched on: Editor, Live Coding (compile without restarting) and Automation Test.
- Epic's skills plugin added at a pinned version (3.1.2).
- A hook blocks Claude editing Unreal asset files directly. Another backs up the asset before any change through the connection, and keeps the last 20 backups.
- Binary assets go through Git LFS (large-file storage).
- A project skill (`pgen-unreal`) holds the Unreal conventions. Two open-source C++ skills were added.

## Autopsy

Went well:
- The editor connection works and the plugins load.
- The write-guard hooks pass their tests.
- M02 to M11 are on the board.

Didn't:
- Six cards were closed on the author's sign-off with checks left undone (editor, VS Code, a fresh copy of the project).
- Two file paths only work on this machine, and many setup files aren't committed, so a fresh copy wouldn't work.

For M02:
- Commit the loose files.
- Give the packaged-build test its own card.
- Plan the checks so only one needs the editor at a time.

Reviewer context usage wasn't captured. Paste `/insights`, `/usage`, `/skill-doctor` and `/context` output here later.
