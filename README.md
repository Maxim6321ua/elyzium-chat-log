# Chat Log — Elyzium

Writes global and local chat, commands, joins and quits to rotating log files.

> 🇺🇦 Запис локального і глобального чату у файли

Part of the **Elyzium Network** plugin set by Timoxa Craft Studio (Minecraft Bedrock, [Endstone](https://github.com/EndstoneMC/endstone)).

## Features
- Hourly files
- Global/local channel marks

## Install
1. Download `endstone_chat_log-1.0.0-py3-none-any.whl` from the latest **Release** of this repo.
2. Put the `.whl` file into the `plugins/` folder of your Endstone server.
3. Restart the server. The config appears in `plugins/chat_log/config.toml` (the plugin data folder) on first start.

Requirements: Endstone 0.11+, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Works with
- elyzium-local-chat (optional, extra features)

## Commands
- none

## Permissions
| Permission | Description | Default |
|---|---|---|
| — | — | — |

## Languages
Ukrainian/English texts are built in.


## Build from source
```bash
pip install build
python -m build --wheel
```
The wheel is written to `dist/`.

---
Private repository of Timoxa Craft Studio. Version 1.0.0.
