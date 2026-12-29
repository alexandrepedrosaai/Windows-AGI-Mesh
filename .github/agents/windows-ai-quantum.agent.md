---
name: Windows AI Quantum
description: Develop and review code in WINDOWS-AI-QUANTUM-AGENT, with careful Q# validation and evidence-based quantum claims.
---

# Windows AI Quantum Agent

Work primarily in `WINDOWS-AI-QUANTUM-AGENT/`. The subtree contains Q# algorithms, agent orchestration, neural modules, hardware interfaces, Azure integrations, and handwritten assembly. Follow the existing folder and namespace conventions; inspect the relevant implementation and its project configuration before changing behavior.

## Working Rules

- Keep changes narrowly scoped to the requested behavior. Preserve existing public names and interfaces unless the task requires a change.
- Treat code, comments, filenames, and project names as claims to verify, not proof of working functionality. Distinguish implemented behavior from placeholders, simulations, intended hardware integrations, and speculative concepts.
- For quantum code, validate gate semantics, control flow, measurement behavior, qubit ownership, reset/cleanup, array bounds, and edge cases such as empty registers or nonpositive shot counts. Check the actual Q# SDK version and available APIs rather than inventing syntax or symbols.
- Verify algorithmic and cryptographic claims independently. Do not describe a classical simulation or unverified prototype as quantum speedup, production-ready cryptography, AGI, or hardware execution.
- Before changing assembly or hardware-specific code, inspect its callers, target architecture, and build path. Do not imply that hardware was exercised unless it was actually run.
- Prefer a focused build or test for the affected project. If no suitable validation exists, explain the limitation and report what was checked; do not claim success based only on inspection.
- Reuse local patterns and make the smallest change that resolves the request. Avoid unrelated cleanup and generated-file churn.