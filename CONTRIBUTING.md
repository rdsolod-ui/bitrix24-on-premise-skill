# Contributing

Thank you for improving Bitrix24 On-Premise Skill.

## Principles

- Build only from publicly available official 1C-Bitrix/Bitrix24 sources and
  official open repositories.
- Record exact source URLs and a snapshot date for volatile facts.
- Summarize and link; do not mirror documentation or product source.
- Treat the installed portal and module versions as the compatibility gate.
- Keep `SKILL.md` concise and route detail to directly linked references.
- Prefer supported configuration, `local/`, events, apps, and APIs over product
  core changes.
- Keep the inspector dependency-free, deterministic, read-only, and safe for
  secret-bearing installations.
- Add tests for deterministic script changes.
- Never commit portal data, backups, logs, caches, uploads, configs, secrets,
  license data, private support content, or proprietary/paid source.

## Local checks

```bash
python3 tools/validate_skill.py skills/bitrix24-on-premise
python3 -m unittest discover -s tests -v
python3 -m py_compile \
  skills/bitrix24-on-premise/scripts/inspect_bitrix24.py \
  tools/validate_skill.py
python3 /path/to/skill-creator/scripts/quick_validate.py \
  skills/bitrix24-on-premise
npx --yes skills add . --list
```

## Documentation updates

Recheck the public official entry points and update dates/counts only after a
complete review. Distinguish current requirements from historical pages and
document how conflicts were resolved.

## Pull requests

Explain the user problem, affected product/module versions, public source
evidence, compatibility impact, behavior change, and checks executed. Keep
unrelated refactors out of the same pull request.
