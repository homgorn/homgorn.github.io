# MCP-сервер с OAuth 2.1, PKCE и per-user токенами

> «Сделайте сервер, который смотрит в нашу БД. Но чтобы не было, когда модель покажет чужому клиенту чужую строку.»

- Canonical: https://homgorn.github.io/ru/services/item/agents-automation-data-t2-mcp-002/
- Cluster: Агенты, автоматизация и данные
- Tier: T3 · Сложная система
- Effort: 40–70 ч
- Refertur Budget: $1 400–$2 450
- Market Benchmark: $3 200–$7 000
- Direct Hourly Rate: $35/ч

## Solution
Реализация per-user OAuth с PKCE, идентичность выводится из токена на каждый вызов, фильтрация доступа зашивается в WHERE, а не в системный промпт. Плюс аудит-лог и ротация секретов.

## Verified Backing Repositories
- [homgorn-mcp-stack](https://homgorn.github.io/ru/projects/homgorn-mcp-stack/) (delivery, MIT)

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
