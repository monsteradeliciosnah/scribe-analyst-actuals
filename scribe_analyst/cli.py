import asyncio
import json

import typer

from .core import Agent
from .tools import TOOLS

app = typer.Typer(help="Scribe Analyst CLI")


@app.command()
def run(task: str = "extract headings from this doc and answer a question about it"):
    out = asyncio.get_event_loop().run_until_complete(Agent().run(TOOLS, task))
    typer.echo(json.dumps(out, indent=2))


if __name__ == "__main__":
    app()
