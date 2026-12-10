# blitz

Fast one-off AI from the terminal, powered by OpenAI Codex subscription auth.

`blitz` is a small Go CLI for quick, non-agentic requests. It reads input from stdin or arguments, sends it to the Codex subscription endpoint, and prints the result without starting a bloated agent harness.

## Why Go

The standard-library Go implementation (`go.mod`) serves short-lived script and text-filter calls. The motivation is recorded in [ADR 0001](docs/adr/0001-subscription-cli.md#why-a-go-binary); no startup benchmark is claimed.

## Auth

Implementation: `cmd/blitz/main.go#loadCodexLikeAuth`.

Use your OpenAI/Codex subscription login:

```sh
blitz login
```

Open the printed URL, enter the code, and `blitz` saves OAuth tokens to:

```sh
~/.blitz/auth.json
```

`blitz` also falls back to an existing Codex CLI login at:

```sh
~/.codex/auth.json
```

So this also works:

```sh
codex login
cat input.txt | blitz
```

`blitz` is intentionally subscription-only. It does not support API keys or custom endpoints; see the [scope boundary](docs/out-of-scope/api-keys-and-custom-endpoints.md).

## Usage

Implementation: `cmd/blitz/main.go#run`.

```sh
blitz "Tell me a joke"
printf '%s' "$LONG_TEXT" | blitz --summarize
cat notes.md | blitz --prompt "Extract action items. Output bullets only."
blitz status
```

## Defaults

Built-in defaults are set in `cmd/blitz/main.go#initialConfig`. Requests stream internally (`cmd/blitz/main.go#codexRequestBody`) and print parsed events (`cmd/blitz/main.go#readSSE`). See effective defaults with:

```sh
blitz
blitz status
blitz --help
```

Persist defaults in `~/.blitz/config.json` with `blitz config set`:

```sh
blitz config set model gpt-5.4
blitz config set reasoning off
blitz config set fast true
blitz config set timeout 10m
blitz config unset reasoning
```

Supported config keys: `model`, `codex-home`, `skills-dir`, `prompt`, `reasoning`, `max-output-tokens`, `timeout`, and `fast`.

## Skills

Implementation: `cmd/blitz/main.go#discoverSkills`.

Skills are saved system prompts. Put Markdown files in `~/.blitz/skills`; the filename without `.md` becomes a flag:

```sh
mkdir -p ~/.blitz/skills
cat > ~/.blitz/skills/summarize.md <<'EOF'
Summarize the input clearly. Keep only the most important points. Output bullets.
EOF

blitz --summarize "Long text goes here"
```

Use `-skills-dir` or `BLITZ_SKILLS_DIR` to point at a different skill folder.

### Example: transcript cleanup

A transcript cleanup workflow is just a skill:

```sh
cat > ~/.blitz/skills/transcript.md <<'EOF'
Improve this transcript for readability and accuracy. Fix obvious ASR mistakes,
punctuation, capitalization, speaker-flow issues, and paragraphing. Preserve
meaning. Output only the enhanced transcript.
EOF

blitz --transcript "Hello world ähm hmm here i am"
```

## Fast mode implementation

Fast mode and always-streamed requests are enforced by `cmd/blitz/main.go#codexRequestBody`; SSE parsing is `cmd/blitz/main.go#readSSE`. Historical upstream observations and the reason for this mapping are preserved in [ADR 0001](docs/adr/0001-subscription-cli.md#historical-compatibility-observations), with their evidence limits.

## Flags

Implementation: `cmd/blitz/main.go#printUsage`.

```text
-model             model name, default gpt-5.4
-prompt            replacement system prompt
-skills-dir        directory of skill markdown prompts
-fast              request Fast mode via service_tier=priority; default true
-reasoning         reasoning effort, default off; use low/medium/high or off/none
-max-output-tokens optional output cap
-timeout           request timeout, default 10m
-codex-home        Codex home containing auth.json
-blitz-home        Blitz home containing auth.json and config.json
```

Environment variables:

```text
BLITZ_MODEL
BLITZ_PROMPT
BLITZ_SKILLS_DIR
BLITZ_REASONING_EFFORT
BLITZ_HOME
CODEX_HOME
```

## Build

Use Go compatible with `go.mod`; see [development](docs/agents/development.md) for the hook and verification toolbox:

```sh
go test ./...
go build -o blitz ./cmd/blitz
```

## License

MIT
