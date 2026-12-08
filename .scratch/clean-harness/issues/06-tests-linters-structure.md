# Tests linters structure

Type: grilling
Status: open
Blocked by: 02, 05

## Question

Which deterministic tests, linters and structural constraints enforce clean code and the project's standards? Which rules that are now reviewed by gates could become structure instead (e.g. a landform that can only write inside its own mask, in place of a locality gate)?

Language-level (Python lint, types, format; C++ per Epic's standard), test determinism (same Seed gives the same bytes), and which checks run where (pre-commit, CI, hook). No current code is read; this designs the standard.
