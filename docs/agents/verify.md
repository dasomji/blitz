# Verification toolbox

The wrappers (`scripts/check.py#main`) print one result line and keep complete output under ignored `.kitchen/logs/`. Failures print diagnostics in CI and upload logs (`.github/workflows/check.yml#check`). Underlying Go tools print their usual diagnostics.

| Command | Coverage | Rough warm runtime / output | Recommended |
| --- | --- | --- | --- |
| `make check:fast` | Changed-file gofmt, Python syntax and text whitespace; Go vet/compiler checks and all existing unit/HTTP fixture tests; all documentation references | 1–30 s / one line plus full log | Every commit and during development |
| `make check:full` | Whole tracked-file formatting/syntax, vet, complete tests, references, CLI build | 1–60 s / one line plus full log | Handoff and CI |
| `go test ./...` | Retained deterministic tests (`cmd/blitz/main_test.go`) | 1–10 s / package summary | Focused iteration |

File selection uses `scripts/check.py#selected`: no changed files means the whole repository. These tiny suites deliberately use a conservative full-test fallback. No separate linter is needed beyond gofmt and go vet for this standard-library CLI. Reference checking is `scripts/check_refs.py#main`, copied unchanged from kitchen; README is explicitly included.

Install the hook with `make hooks-install` (`scripts/install_hooks.py#main`). `scripts/hook.py#snapshot` exports staged bytes to a temporary repository and chains existing default/configured hooks. Partially staged changes cannot be hidden by an unstaged repair; the index and worktree are never stashed or rewritten. Hook logs are copied back before the snapshot is removed.

## Applicability and coverage limits

Daniel, 2026-12-10: “Nutzer-Sache, n.a.” Runtime OAuth logins and user-chosen output files belong to the user; S1 and D2 do not apply to them. See `cmd/blitz/main.go#loadCodexLikeAuth` and `cmd/blitz/main.go#run`. No developer/CI secret is configured in the inspected repository or GitHub Actions secret-name inventory; therefore S1 is n.a. and no Phase linkage is needed. A future maintainer-owned secret must use Phase. No owned product dataset was found in the fresh clone; original user storage was not inspected or changed.

No automated live subscription login or paid provider generation is declared: it requires personal auth and external spend, while local fixtures cover request construction and parsing. A manual live CLI journey, if separately authorized, must use isolated user config and an explicit output destination. Limitation: local fixtures do not establish live provider availability or token refresh acceptance. Web/device journeys, application account seeding and database migration coverage are inapplicable. There is no no-op journey command.

S2 is n.a. for this locally invoked CLI; there is no hosting workflow or deployment configuration in the repository. No production settings are changed by this migration.
