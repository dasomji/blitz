# 0001: Keep the subscription CLI boundary

## Context and decision

The maintained README describes blitz as a small Go CLI using subscription OAuth. Preserve that boundary rather than adding an API-key deployment or a dependency-heavy application during contract adoption. The request/auth paths are `cmd/blitz/main.go#codexRequestBody` and `cmd/blitz/main.go#loadCodexLikeAuth`; standard-library dependencies are expressed in `go.mod`.

Migration documentation decision: agent: gpt-6.1-sol, high, Codex in T3 Code, 2026-12-10. This records the existing design, not new product scope or an invented historical approval. Limitation: upstream subscription behavior is outside local test guarantees.

## Historical compatibility observations

The pre-migration README documented the following observations. Limitation: no upstream commit or live-response evidence was retained, so these are historical rationale rather than claims about current Codex or Pi. Only blitz behavior is enforced locally by `cmd/blitz/main.go#codexRequestBody`, `cmd/blitz/main.go#readSSE`, `cmd/blitz/main.go#loadCodexLikeAuth`, `cmd/blitz/main.go#shouldRefresh` and `cmd/blitz/main.go#callCodex`.

### Fast mode implementation

The user-facing abstraction is `fast`.

As of the current Codex implementation, Codex maps Fast mode to the Responses API request field:

```json
{"service_tier":"priority"}
```

`blitz` follows that behavior: when `fast` is true, it sends `service_tier: "priority"`. There is intentionally no user-facing service-tier setting; if Codex changes how Fast mode is represented, update this section and the `codexRequestBody` implementation.

Codex also currently builds Responses requests with `stream: true`, and the Codex backend rejects `stream: false` with `Stream must be set to true`. `blitz` therefore always sends `stream: true` and reads server-sent events (SSE).

Reference checked against `openai/codex`:

- `ServiceTier::Fast.request_value()` returns `"priority"`.
- `ServiceTier::Flex.request_value()` returns `"flex"`.
- `ResponsesApiRequest` is constructed with `stream: true`.
- Fast mode is feature-gated in Codex and defaults enabled there.


### Implementation notes

The Codex subscription path follows the current OpenAI Codex and Pi patterns:

- Codex stores ChatGPT login tokens in `$CODEX_HOME/auth.json`.
- Pi documents ChatGPT Plus/Pro Codex subscription auth through `/login`, with tokens in `~/.pi/agent/auth.json`.
- Both use ChatGPT OAuth tokens and call the Codex Responses endpoint at `https://chatgpt.com/backend-api/codex/responses`.

`blitz` keeps its own login tokens in `~/.blitz/auth.json`, refreshes them when the access token is near expiry, and uses the Codex-compatible headers:

```text
Authorization: Bearer <access_token>
chatgpt-account-id: <account_id>
OpenAI-Beta: responses=experimental
originator: blitz
```

## Why a Go binary

The original design aims at short-lived script, text-filter and launcher calls, avoiding a runtime package manager and a persistent agent harness. Keep the standard-library implementation (`go.mod`); startup speed was a motivation, not a benchmark established by this migration.
