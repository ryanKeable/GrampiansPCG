---
id: "m03-terrain-modelling-2026-11-11--grampians-generator--pit-sweep"
status: "backlog"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--grampians-generator"
dueDate: null
created: "2026-12-06T00:00:00.000Z"
modified: "2026-12-06T00:00:00.000Z"
completedAt: null
labels: ["m03", "orchestration"]
order: "b35"
---
# Pit sweep: no visible closed hollows

> Archived 2026-12-11 (clean-harness ticket 20, author: "archive"): old-engine work the clean-harness map paused (04-plan). History, not instructions.

**Standing author rulings** (copied unchanged from `_archive/handoff/m03-orchestration-handoff-2026-12-02.md`):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "this is being way to fiddly trying to exactly match c3. the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" (2026-11-28)
>
> "there is one rounded hill, the other slopes are part of ranges in neighbouring cells. you need to visually inspect the neighbouring cells to build a picture of what these ranges are" (2026-11-30)
>
> "remember that c3 is by default blurred because of how it reads the data, we can only compare blurred vs blurred visually and with data, but the raw numbers preblur should be acceptable for export" (2026-11-30)
>
> "I should not be required to make granular judgements and changes." (2026-11-30)

**Author's last message (verbatim):** "break all remaining tasks for m03 into bite sized orchestration tasks, only review when each task is flagged ready for test - run both a data and visual review."

**Review rule (2026-12-06).** The builder finishes by writing Build notes and setting `status: ready-to-test`. Only then does the orchestrator run two fresh gates, in parallel: a haiku **data gate** and a fresh opus **visual gate** (Seed 303 held out from the builder, run only by the visual gate). Ruling goes in `_archive/handoff/m03-orchestration-plan-2026-11-30.md`. Pass: commit by path, card stays `ready-to-test` (look-and-feel; the author rules at the milestone end), Gate line set to passed. Fail: card back to `in-progress`, next try. Rules, budget and commands: the live handoff.

Blocked by: quilt roughness (it re-picks detail, which moves pits). **Gate:** not started.

- **Faults:** pits over 6 m on every Seed, including form 6's new ones (up to 23.6 m on 202 at (1639, 1122)) and the milestone sheet's 6-7 m pits. A visible pit is a fault.
- **First step:** list every pit over 6 m per Seed with its cause (macro shape or quilt re-pick).
- **Owns:** whichever drainage step the cause check names (expected `macro.py` or `generator.py` post step), a new `tests/test_pits.py`.
- **Data gate:** pits over 6 m per Seed (target: none visible, count reported); D1-D3, D6, D7.
- **Visual gate:** no visible pit at 20 m or 4 m; nothing else changed by eye.
