# Tests linters structure

Type: grilling
Status: open
Blocked by: 05 (02 closed 2026-12-09)

## Question

Which deterministic tests, linters and structural constraints enforce clean code and the project's standards? Which rules now checked by gates should be dropped, and which of the rest could become structure instead (e.g. a landform that can only write inside its own mask, in place of a locality gate)?

Language-level (Python lint, types, format; C++ standard, with Epic's as the default under test), test determinism (same Seed gives the same bytes), which checks run where (pre-commit, CI, hook), and which checks are worth their run time. No current code is read; this designs the standard.

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08 (from 13's closing): Gets the correctness half of the old Phase 1 (the `hybrid` determinism test, the export-bundle check, pinned requirements, the `to20` fix) and locality as structure: a form changes ground only inside its own box. Tests, same-Seed-same-bytes and locality are the only checks that block a claim. Also here: whether "one form per run" becomes structural, and the fate of D2's "dial off gives the old macro bit for bit" test (or the engine effort's).
