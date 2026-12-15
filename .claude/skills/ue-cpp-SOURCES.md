# ue-cpp skills provenance

Source: https://github.com/quodsoler/unreal-engine-skills  commit f3742d7b688690810df369802b90430324e380b9
Licence: MIT, Copyright (c) 2025 quodsoler. Copied unmodified except: frontmatter `name`, an added "verify against UE 5.8" note under the H1, and `references/...` links flattened to plain text.

## Imported
- ue-cpp-foundations  <- skills/ue-cpp-foundations/SKILL.md (reflection macros, containers, delegates, GC/pointers, subsystems)
- ue-cpp-module-build <- skills/ue-module-build-system/SKILL.md (Build.cs, Target.cs, .uproject, modules, build errors)

The `references/` subfolders (91 KB) were not imported: not reviewed.

## Rejected
- ue-blueprint-cpp-interop: Blueprint-facing nodes/latent/async actions; project has no Blueprint-interop need, and basic UFUNCTION specifiers are already in ue-cpp-foundations.
- All other 24 (gameplay, GAS, networking, rendering, animation, audio, UI, AI, Mass, Niagara, physics, sequencer, etc.): out of scope for a PCG landscape generator. ue-procedural-generation and ue-project-context were not imported or read in full.
