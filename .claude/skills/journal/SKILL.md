---
name: journal
description: Draft or fact-check a Journal entry for a verified Kanban card in PGenAusLandscape. Invoke with `/journal draft <card>` or `/journal check <card>`. Run `draft` when a milestone's tick is closed, at the same time as the Autopsy. Do not run it otherwise unless the author asks.
---

# Journal

Rules live in `Resources/Docs/Journal/PROCESS.md`; read it first. Entry layout is `Resources/Docs/Journal/TEMPLATE.md`. Terms (Journal entry, Fact-check, Autopsy) are in `Resources/Docs/GLOSSARY.md`. No hook is needed; the milestone-close step (with the Autopsy) invokes it.

## `draft <card>`

1. Read the card in full (`Resources/Docs/Kanban/<card>.md`), its Build notes and Review, and any research or doc it links. Check `git log` for its commits.
2. Only draft if the card's `status:` is `verified`. Otherwise stop and say so.
3. Copy `TEMPLATE.md` into the Milestone's evidence file (`Resources/Docs/Journal/<milestone-slug>-evidence.md`, under `## Entries`). The public `<milestone-slug>.md` is rewritten from it after the fact-check: short, third person, plain, no tags.
4. Fill "What was done" and "Decisions made and why". Every factual claim gets an `[E#]` tag pointing at a real file, commit hash or card section. Decisions and their reasons come only from grilling answers or card text; if the reason was never recorded, write "reason not recorded", do not invent one.
5. Leave Fact-check as `unchecked`. Do NOT run `check` on your own entry.

## `check <card>`

Run in a fresh opus session that did not draft the entry.

1. Read the entry, then open every `[E#]` source and read it.
2. For each claim and each decision/reason: is it supported by its cited evidence? Also flag any claim with no `[E#]` tag.
3. Write unsupported claims into the entry's Fact-check section (claim, what is missing). Set Status `checked`, record who and when.
4. Report the flags to the author. Flags never block; the author decides whether to fix or accept.
5. Do not rewrite the entry's wording. Fix nothing silently.
