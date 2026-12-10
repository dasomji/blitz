# Glossary

- **Fast mode:** user intent mapped into request options by `cmd/blitz/main.go#codexRequestBody`.
- **Skill:** a saved Markdown system prompt discovered by `cmd/blitz/main.go#discoverSkills`.
- **Stream:** server-sent events parsed by `cmd/blitz/main.go#readSSE`.
- **Subscription auth:** a Codex-compatible OAuth login loaded by `cmd/blitz/main.go#loadCodexLikeAuth`.
