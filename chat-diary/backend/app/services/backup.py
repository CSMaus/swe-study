import asyncio
import os
import subprocess

from app.core.config import settings


def dump() -> str:
    cfg = settings.backup
    cfg.dir.mkdir(parents=True, exist_ok=True)
    target = cfg.dir / cfg.filename
    db = settings.db
    env = {**os.environ, "PGPASSWORD": os.getenv("POSTGRES_PASSWORD", "")}
    cmd = [
        "pg_dump",
        "-Fc",
        "-h",
        db.host,
        "-p",
        str(db.port),
        "-U",
        db.user,
        "-d",
        db.name,
        "-f",
        str(target),
    ]
    subprocess.run(cmd, env=env, check=True)
    return str(target)


def restore() -> str:
    cfg = settings.backup
    target = cfg.dir / cfg.filename
    db = settings.db
    env = {**os.environ, "PGPASSWORD": os.getenv("POSTGRES_PASSWORD", "")}
    cmd = [
        "pg_restore",
        "--data-only",
        "--disable-triggers",
        "-t",
        "chats",
        "-t",
        "messages",
        "-t",
        "user_settings",
        "-h",
        db.host,
        "-p",
        str(db.port),
        "-U",
        db.user,
        "-d",
        db.name,
        str(target),
    ]
    subprocess.run(cmd, env=env, check=True)
    return str(target)


async def run_loop() -> None:
    while True:
        await asyncio.sleep(settings.backup.interval_seconds)
        await asyncio.to_thread(dump)
