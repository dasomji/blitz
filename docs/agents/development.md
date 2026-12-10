# Development

Use Go compatible with `go.mod` and Python 3 for the repository checks. The module has no third-party Go dependencies (`go.mod`).

```sh
make hooks-install
make check:fast
go build -o /tmp/blitz ./cmd/blitz
```

Run isolated CLI smoke checks by pointing the CLI home and Codex home at temporary directories (see `cmd/blitz/main.go#initialConfig`). Never reuse a personal login in automated checks.

No database, migrations or dev/test account seeds apply to this CLI (`cmd/blitz/main.go#run`). See the maintained README for public usage; use the local executable's help for current flag defaults (`cmd/blitz/main.go#printUsage`).
