# Демо-проект 02

Исходники второго демо: Next.js + Tailwind + Prisma, с отдельными
статическими лендингами в `public/` и `brew/`.

## Запуск

```bash
cp .env.example .env
bun install
bun run db:push
bun run dev
```

Приложение поднимется на `http://localhost:3000`.

## Состав

- `src/` — Next.js App Router;
- `public/` — статические ассеты и лендинг;
- `brew/` — отдельный статический лендинг;
- `download/` — собранный статический экспорт сайта;
- `db/custom.db` — пустая локальная SQLite-база со схемой Prisma;
- `.env.example` — пример переменных окружения.

Файл `.env` в репозиторий не публикуется.
