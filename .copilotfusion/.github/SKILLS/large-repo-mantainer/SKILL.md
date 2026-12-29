---
name: large-repo-maintainer
description: Investigate cross-layer regressions in this large repository with evidence-first navigation and minimal compatible patches.
---
Read TASK.md and ARCHITECTURE.md. Map the request path before editing. Reproduce the public behavior, identify the invariant and its owner, inspect callers and cache keys, then make the smallest change. Do not mass-edit generated catalogs. Add a regression test that fails before the change. Run `python tools/check.py` and summarize changed files, root cause, preserved invariants, and residual risks.
