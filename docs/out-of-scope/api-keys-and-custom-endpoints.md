# API keys and custom endpoints

The existing README declares blitz subscription-only and excludes API keys/custom endpoints. Preserve this product boundary: the one-call CLI deliberately shares a Codex-compatible OAuth path rather than becoming a generic provider client (`cmd/blitz/main.go#loadCodexLikeAuth`, `cmd/blitz/main.go#callCodex`).

Documentation extraction decided by agent: gpt-6.1-sol, high, Codex in T3 Code, 2026-12-10. Limitation: the original author's separate decision record is unavailable; this entry records the existing README boundary, not a new historical attribution.
