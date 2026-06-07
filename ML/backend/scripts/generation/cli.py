from pathlib import Path

import typer

from app.core.config import settings
from app.services.llm import provider
from scripts.generation.generate import generate_mcq, generate_open

cli = typer.Typer()


@cli.command("mcq")
def mcq_cmd(topic_md: Path) -> None:
    out = generate_mcq(topic_md, settings.generation.mcq_dir, provider.complete)
    typer.echo(f"wrote {out}")


@cli.command("open")
def open_cmd(topic_md: Path) -> None:
    out = generate_open(topic_md, settings.generation.open_dir, provider.complete)
    typer.echo(f"wrote {out}")


if __name__ == "__main__":
    cli()
