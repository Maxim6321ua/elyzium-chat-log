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

## Author & license
Made by **[Maxim6321ua](https://github.com/Maxim6321ua)** — **[Timoxa Craft Studio (TCS)](https://timoxacraft.com)**.

Released under the [MIT License](LICENSE): you may use, change and share this plugin, also on servers with donations, as long as you keep the copyright notice with the author's name. If you fork it or build on it, please credit Timoxa Craft Studio and link back to this repository.

---

## 💬 Community

Beta builds, bug reports and voting on new features:

[![Discord](https://discord.com/api/guilds/1461404933600444530/widget.png?style=banner2)](https://discord.gg/xTBa3JYG8n) [![Telegram](https://timoxacraft.com/live/telegram.png)](https://t.me/addonsmaxim)

[![YouTube](https://timoxacraft.com/live/youtube.png)](https://www.youtube.com/@TimoxaCraftStudio) [![TikTok](https://timoxacraft.com/live/tiktok.png)](https://www.tiktok.com/@timoxacraftstudio)

[![Website](https://timoxacraft.com/live/site.png)](https://timoxacraft.com)

Found a bug or have an idea? Leave a comment — updates are driven by your feedback.

Made by **Timoxa Craft Studio (TCS)** · part of the Elyzium Network plugin set.
