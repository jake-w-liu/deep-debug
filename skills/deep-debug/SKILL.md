---
name: deep-debug
description: "Run a fresh, iterative software bug audit: map the requested surface, verify candidates, fix confirmed defects, and CRC-reverify until an independent final pass finds no more confirmed bugs. Use for deep-debug, deep debugging, fresh audits, bug hunts, or explicit verify/fix/reverify loops."
---

# Deep Debug

Default to a fresh, complete audit of the applicable target unless the user explicitly narrows the scope. Rebuild the problem map from current code, commands, tests, logs, and documentation; prior conversation and findings are context, not verification or coverage.

Cover the relevant public entry points, internal flows, invariants, state transitions, boundaries, configuration, tests, and dependencies. Include these dimensions where applicable:

- domain correctness: formulas, units, tolerances, numerical methods, physical constraints, and trusted reference behavior;
- implementation correctness: control/data flow, contracts, persistence, configuration, and error paths;
- memory and resources: allocation, ownership, lifetime, cleanup, and files, sockets, GPU objects, or other handles;
- performance: asymptotic cost, measured hotspots, copies, allocation, synchronization, and explicit targets.

If the target is too large for one pass, state actual coverage and continue iterating. Never silently substitute a narrow audit.

## Workflow

1. Rebuild context from the current worktree, instructions, entry points, tests, CI, docs/contracts, logs, and relevant diffs.
2. Record an audit matrix for the target and the dimensions above. Mark a dimension irrelevant only after inspecting enough context to justify it.
3. Turn each candidate into a falsifiable claim: expected behavior, actual behavior, affected path, and evidence.
4. Verify before fixing. Use a reproduction, failing test, trace, build/type failure, direct control/data-flow proof, profile, allocation data, benchmark, invariant check, worked example, or trusted reference output. Discard candidates that do not survive verification.
5. Fix only confirmed bugs in the canonical path. Preserve unrelated changes and add regression coverage when feasible.
6. Reverify the fix under CRC:
   - **Correctness:** original failure, nearby cases, boundaries, and domain invariants;
   - **Robustness:** realistic variants, stress or error paths, partial failure, concurrency, and cleanup as risk warrants;
   - **Completeness:** the intended path works end to end without placeholders, swallowed errors, or partial behavior.

   Then compare the observable behavior before and after the fix. Whatever changed besides the defect is a side effect of the fix and counts as a new bug.
7. Start another pass from the current audit matrix, changing the angle or entry point rather than checking only the last fix.

Keep a compact ledger when useful: `candidate`, `dimension`, `verification`, `status`, `fix`, and `reverify`.

## Finding guardrails

- Do not label style issues, speculative improvements, missing features, or harmless edge cases as bugs without a violated requirement or observable behavior.
- Check compatibility behavior, generated or test-only code, feature flags, platform branches, and caller guarantees before judging suspicious code.
- Separate confirmed bugs from unverified risks and test gaps. State the exact test or evidence needed to resolve anything unverified.
- Verify current external facts or dependency behavior instead of guessing.
- Do not claim mathematical, physical, memory, or performance correctness without a proof, test, profile, benchmark, and, for optimization, a target.

## Scope and goals

For an explicitly bounded audit, state the boundary, audit deeply within it, and do not imply broader coverage. A later request for a fresh audit resets to the complete default.

Create a goal only when the user explicitly asks to make the deep-debug run a goal; invoking `$deep-debug` alone is not enough. If created, the objective must include the target, fresh audit, verify/fix loop, CRC revalidation, and applicable dimensions.

## Stop condition

Stop only when current-run evidence shows that:

- the applicable surface and audit matrix were rebuilt;
- every confirmed bug is fixed or explicitly blocked;
- every fix passed proportional CRC revalidation;
- each dimension was verified or justified as not applicable;
- specialized correctness and optimization claims have the required evidence;
- a final pass through an independent route (optionally a subagent only when authorized and worthwhile) found no new confirmed bugs; and
- the final response names fixes, checks run, actual coverage, and remaining unverified risks or test gaps.
