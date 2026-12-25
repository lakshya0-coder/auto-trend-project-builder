from .models import ReelIdea

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
    from rich import box

    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False


def render_plain(topic: str, ideas: list[ReelIdea]) -> str:
    """Render reel ideas as clean plain text (used as fallback or for --plain)."""
    lines: list[str] = []
    title = f"INSTAGRAM REEL IDEAS FOR: {topic.strip().upper()}"
    border = "=" * len(title)
    lines.extend([border, title, border, ""])

    for idea in ideas:
        lines.append(f"--- Idea #{idea.index}: {idea.format_name} ---")
        lines.append(f"Hook (0-3s)  : {idea.hook}")
        lines.append("Script (30s) :")
        for beat in idea.script:
            lines.append(f"  {beat}")
        lines.append(f"Caption      : {idea.caption}")
        lines.append(f"Hashtags (5) : {' '.join(idea.hashtags)}")
        lines.append("")

    return "\n".join(lines)


def display_ideas(topic: str, ideas: list[ReelIdea], plain: bool = False) -> None:
    """Display generated reel ideas cleanly in the terminal."""
    if plain or not RICH_AVAILABLE:
        print(render_plain(topic, ideas))
        return

    console = Console()
    console.print()
    console.print(
        Panel(
            Text.from_markup(
                f"[bold white]Instagram Reel Idea Generator[/bold white]\n"
                f"[dim]Topic:[/dim] [bold cyan]{topic.strip()}[/bold cyan]  |  "
                f"[dim]Ideas:[/dim] [bold green]{len(ideas)}[/bold green]"
            ),
            box=box.DOUBLE,
            border_style="magenta",
            padding=(1, 2),
        )
    )

    for idea in ideas:
        table = Table(
            show_header=False,
            box=None,
            padding=(0, 1),
            expand=True,
        )
        table.add_column("Section", style="bold yellow", width=15, no_wrap=True)
        table.add_column("Content", style="white")

        table.add_row("Hook (0-3s)", f"[bold bright_white]{idea.hook}[/bold bright_white]")
        table.add_row("", "")
        table.add_row("Script (30s)", "\n".join(idea.script))
        table.add_row("", "")
        table.add_row("Caption", f"[italic]{idea.caption}[/italic]")
        table.add_row("", "")
        table.add_row("Hashtags (5)", f"[cyan]{' '.join(idea.hashtags)}[/cyan]")

        console.print(
            Panel(
                table,
                title=f"[bold magenta]Idea #{idea.index}[/bold magenta] [dim]•[/dim] [bold green]{idea.format_name}[/bold green]",
                title_align="left",
                border_style="bright_blue",
                box=box.ROUNDED,
                padding=(1, 2),
            )
        )

    console.print()
