# AGENTS.md — elyzium-chat-log

## Purpose
Writes global and local chat, commands, joins and quits to rotating log files. Endstone plugin `chat_log` (package `endstone_chat_log`), entry point in `pyproject.toml`.
Live copy runs on Elysium (`/opt/endstone/endstone-chat-log`, editable install) — this repo is the source of truth after 2026-11-30.

## Structure
- `src/endstone_chat_log/__init__.py` — plugin class, commands, events
- `src/endstone_chat_log/config.toml` — default config (copied to the data folder on first start)
- `src/endstone_chat_log/i18n.py` — `T()` client-side lang keys, `tr(player, …)` server-side by `player.locale`

## Rules
- All player texts are lang keys `ely.*` (source: repo `elyzium-i18n`, `strings/*.toml`). No hard-coded Ukrainian strings.
- No emoji / Unicode icons in game strings; form buttons: main text `§2`, subtitle `§6`, Back/Close `§8`.
- Endstone `usages`: never repeat a literal word in several lines (duplicate enum → "Syntax error").
- Never commit server data (db, player files, tokens).

## Build and release
`python -m build --wheel` → `dist/*.whl` → GitHub Release asset. Server deploy: backup to `/opt/backup/`, copy sources, restart `endstone.service`, check the log.
