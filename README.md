# Chat Log — Elyzium

**English** · [Українська](README.uk.md)

Writes global and local chat, commands, joins and quits to rotating log files.

## Features
- Hourly files
- Global/local channel marks

## Installation
1. Open **Releases** on the right and download **`endstone_chat_log-1.0.0-py3-none-any.whl`** from the latest release.
2. Copy the `.whl` file into the `plugins/` folder of your [Endstone](https://github.com/EndstoneMC/endstone) server.
3. Restart the server. In the console you should see `Enabling chat_log`.

**Requirements:** Endstone 0.11 or newer, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Other Elyzium plugins
- **elyzium-local-chat** — optional, enables extra features

## Commands
This plugin has no commands.

## Permissions
This plugin has no permissions of its own.

Grant permissions with any permission plugin (on Elyzium: [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Configuration
The default config is `src/endstone_chat_log/config.toml`; on first start it is copied to `plugins/chat_log/config.toml` in the server folder (edit it there, then restart). Comments in the file are in Ukrainian. Top-level sections/options: `interval_hours`.

## Languages
Texts are built into the plugin (Ukrainian / English).

## Building from source
```bash
pip install build
python -m build --wheel   # the wheel appears in dist/
```

---
Private repository of Timoxa Craft Studio (TCS). Part of the Elyzium Network plugin set.
