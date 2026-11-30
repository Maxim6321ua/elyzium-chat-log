# Лог чату — Elyzium

[English](README.md) · **Українська**

Пише глобальний і локальний чат, команди, входи й виходи у файли з ротацією.

## Можливості
- Файли по годинах
- Позначки каналу Г/Л

## Встановлення
1. Відкрийте **Releases** праворуч і завантажте **`endstone_chat_log-1.0.0-py3-none-any.whl`** з останнього релізу.
2. Скопіюйте файл `.whl` у папку `plugins/` вашого сервера [Endstone](https://github.com/EndstoneMC/endstone).
3. Перезапустіть сервер. У консолі має з’явитися `Enabling chat_log`.

**Вимоги:** Endstone 0.11 або новіший, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Інші плагіни Elyzium
- **elyzium-local-chat** — необов’язково, дає додаткові можливості

## Команди
У плагіна немає команд.

## Дозволи
Власних дозволів немає.

Дозволи видаються будь-яким плагіном дозволів (на Elyzium — [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Налаштування
Стандартний конфіг — `src/endstone_chat_log/config.toml`; під час першого запуску він копіюється в `plugins/chat_log/config.toml` у папці сервера (правити там, потім перезапуск). Розділи/опції верхнього рівня: `interval_hours`.

## Мови
Тексти вбудовані в плагін (українська / англійська).

## Збірка з вихідників
```bash
pip install build
python -m build --wheel   # wheel з’явиться в dist/
```

---
Приватний репозиторій Timoxa Craft Studio (TCS). Частина набору плагінів Elyzium Network.
