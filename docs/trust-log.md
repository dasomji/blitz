# Trust log

## 2026-12-10 · Kitchen contract v5 migration
- Case: bring the repo to kitchen contract v5 (agent docs, verification toolbox, trust log); no deployment.
- Proposal: the agent's migration gap list and the verification toolbox listed in the PR.
- Decision: Daniel, "Alle aktiven jetzt" (migrate all active repos now), "Pauschal, Abweichungen im PR" (accept each proposed toolbox, objections in the PR) and "Du, nach CI + Review" (the orchestrating agent merges after green CI and a clean cross-family review); T3 thread of 2026-12-10.
- Scope: this migration PR; merged by the orchestrating agent after green CI on the head, a clean cross-family review with nothing weakened, and the deploy check afterwards.
- Rule: none.
- Link: https://github.com/dasomji/blitz/pull/1

## 2026-12-10 · User runtime storage
- Case: preserve runtime OAuth credentials and user output behavior without making public CLI users depend on maintainer infrastructure.
- Proposal: agent; apply S1 only to Daniel-owned developer/CI secrets and D2 only to owned product storage.
- Decision: Daniel, "Nutzer-Sache, n.a."; DECISIONS.md items 10+11 in the migration T3 thread of 2026-12-10.
- Scope: this migration PR; runtime inputs and outputs belong to the user.
- Rule: none.
- Link: https://github.com/dasomji/blitz/pull/1
