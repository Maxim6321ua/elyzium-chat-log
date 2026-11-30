import re
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from endstone.event import (
    EventPriority,
    PlayerChatEvent,
    PlayerCommandEvent,
    PlayerJoinEvent,
    PlayerQuitEvent,
    event_handler,
)
from endstone.plugin import Plugin

__all__ = ["ChatLogPlugin"]

KYIV = ZoneInfo("Europe/Kyiv")
COLOR_CODE = re.compile("§.?")
FILE_RE = re.compile(r"^(\d{3})_(\d{2})\.(\d{2})\.(\d{4})_(\d{2})-(\d{2})\.txt$")


class Journal:
    def __init__(self, folder, hours: int, header: str) -> None:
        self.folder = folder
        self.hours = hours
        self.header = header
        self.folder.mkdir(parents=True, exist_ok=True)
        self._slot: datetime | None = None
        self._path = None

    def write(self, *columns: str) -> None:
        self.roll()
        moment = datetime.now(KYIV)
        clean = [moment.strftime("%H:%M:%S")]
        for column in columns:
            clean.append(str(column).replace("\t", " ").replace("\n", " ").strip())
        with self._path.open("a", encoding="utf-8") as handle:
            handle.write("\t".join(clean) + "\n")

    def roll(self) -> None:
        start = slot_start(datetime.now(KYIV), self.hours)
        if self._slot == start and self._path is not None and self._path.exists():
            return
        existing = find_slot(self.folder, start)
        if existing is not None:
            self._slot = start
            self._path = existing
            return
        number = next_number(self.folder)
        path = self.folder / f"{number:03d}_{start:%d.%m.%Y}_{start:%H-%M}.txt"
        end = start + timedelta(hours=self.hours)
        path.write_text(
            f"# №{number} · {start:%d.%m.%Y} · {start:%H:%M}–{end:%H:%M}\n{self.header}\n",
            encoding="utf-8",
        )
        self._slot = start
        self._path = path


def slot_start(moment: datetime, hours: int) -> datetime:
    hour = (moment.hour // hours) * hours
    return moment.replace(hour=hour, minute=0, second=0, microsecond=0)


def find_slot(folder, start: datetime):
    stamp = f"_{start:%d.%m.%Y}_{start:%H-%M}.txt"
    matches = [path for path in folder.glob("*.txt") if path.name.endswith(stamp)]
    return matches[0] if matches else None


def next_number(folder) -> int:
    best = 0
    for path in folder.glob("*.txt"):
        match = FILE_RE.fullmatch(path.name)
        if match:
            best = max(best, int(match.group(1)))
    return best + 1


class ChatLogPlugin(Plugin):
    prefix = "ChatLog"
    api_version = "0.11"
    soft_depend = ["local_chat"]

    def on_enable(self) -> None:
        self.save_default_config()
        hours = int(self.config.get("interval_hours", 4) or 4)
        self.hours = hours if hours in {1, 2, 3, 4, 6, 8, 12, 24} else 4
        self.chat = Journal(self.data_folder / "logs", self.hours, "# Г — глобальний, Л — локальний")
        self.actions = Journal(
            self.data_folder / "actions",
            self.hours,
            "# команди, вхід і вихід. панель — дія з Eli, без ніка",
        )
        self.register_events(self)
        self.server.scheduler.run_task(self, self._roll, delay=20, period=1200)
        self.logger.info(f"Чат і дії пишуться в {self.data_folder}, новий файл кожні {self.hours} год")

    def _roll(self) -> None:
        self.chat.roll()
        self.actions.roll()

    @event_handler(priority=EventPriority.MONITOR, ignore_cancelled=False)
    def on_chat(self, event: PlayerChatEvent) -> None:
        player = event.player
        raw = COLOR_CODE.sub("", event.message or "").strip()
        symbol = self._global_symbol()
        is_global = raw.startswith(symbol) and player.has_permission("local_chat.global")
        if is_global:
            text = raw[len(symbol) :].strip()
            channel = "Г"
        else:
            text = raw
            channel = "Л"
        if not text:
            return
        self.chat.write(channel, player.name, text)

    @event_handler(priority=EventPriority.MONITOR, ignore_cancelled=False)
    def on_command(self, event: PlayerCommandEvent) -> None:
        command = (event.command or "").strip()
        if not command:
            return
        self.actions.write(event.player.name, "команда", command)

    @event_handler
    def on_join(self, event: PlayerJoinEvent) -> None:
        self.actions.write(event.player.name, "вхід", "")

    @event_handler
    def on_quit(self, event: PlayerQuitEvent) -> None:
        self.actions.write(event.player.name, "вихід", "")

    def _global_symbol(self) -> str:
        plugin = self.server.plugin_manager.get_plugin("local_chat")
        if plugin is not None and plugin.is_enabled:
            symbol = getattr(plugin, "symbol", "!")
            if isinstance(symbol, str) and symbol:
                return symbol
        return "!"
