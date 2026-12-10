.PHONY: check\:fast check\:full hooks-install
check\:fast:
	@python3 scripts/check.py fast
check\:full:
	@python3 scripts/check.py full
hooks-install:
	@python3 scripts/install_hooks.py
