# commands

operations for the backend, run from the backend directory.

## build and run

```bash
docker compose build
docker compose up -d
docker compose logs -f backend
```

## migrations

```bash
docker compose run --rm backend alembic revision --autogenerate -m "message"
docker compose run --rm backend alembic upgrade head
```

## tests and lint

tests run inside docker; ruff runs directly.

```bash
docker compose run --rm backend pytest
ruff check .
ruff format --check .
```

## backup

a backup writes a single custom-format dump. it can be triggered from the web ui or directly.

```bash
docker compose run --rm backend sh -lc 'PGPASSWORD=$POSTGRES_PASSWORD pg_dump -Fc -h db -U chat -d chat_diary -f backups/chat_diary_latest.dump'
```

## recovery after the data volume is lost

bring the stack up, create the empty schema, then load the data back. this restores into empty tables and does not overwrite existing rows.

```bash
docker compose up -d
docker compose run --rm backend alembic upgrade head
docker compose run --rm backend sh -lc 'PGPASSWORD=$POSTGRES_PASSWORD pg_restore --data-only --disable-triggers -t chats -t messages -t user_settings -h db -U chat -d chat_diary backups/chat_diary_latest.dump'
```
