---
id: "m11-performance-packaging-2026-11-11"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-12T00:00:00.000Z"
completedAt: null
labels: ["m11"]
order: "b7"
---
# M11 - Performance and Windows packaging

Blocked by: [M10](m10-camera-hud-2026-11-11.md)

Benchmark flight, tune to 60 fps average / 45 fps 1% lows at 1440p, ship the Windows build with data attribution. Source: Plan.md Stage 6; DoD gaps: 60 fps, Windows app.

Proposed, not from the brief. Added during M01 planning; goal only, to be mapped when the milestone starts.

## Reading (2026-11-20, `unverified`)

- [`performance-optimization`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/performance-optimization/SKILL.md): measure frame time in milliseconds with the frame rate uncapped. Precache shader pipelines (PSO precaching, a bundled PSO cache) so the first flight doesn't hitch. Only the section headings have been read.
- [`unreal-packaging`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/unreal/unreal-packaging/SKILL.md): see the M04 card's reading notes. The first cook is slow but isn't hung; watch the cook log grow.
