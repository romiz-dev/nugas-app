from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

console = Console()
CHECKMARK = "\u2714"  # ✔


def render_tasks(tasks: list[tuple[str, bool]], width: int = 44) -> None:
    console.clear()

    header = Panel(
        "[bold]Kelola tugas harian Anda dengan rapi[/bold]",
        title="[bold cyan]Nugas App[/bold cyan]",
        title_align="center",
        width=width,
        border_style="blue",
    )

    table = Table(
        show_header=False,
        box=box.SIMPLE,
        width=width,
        pad_edge=False,
    )
    table.add_column("Status", width=5, justify="center", no_wrap=True)
    table.add_column("Tugas", justify="left", overflow="fold")

    if not tasks:
        table.add_row("[dim]-[/dim]", "[dim]Belum ada tugas.[/dim]")
    else:
        for title, is_done in tasks:
            status = f"[bold green]{CHECKMARK}[/bold green]" if is_done else "[yellow][ ][/yellow]"
            styled_title = f"[strike dim]{title}[/strike dim]" if is_done else title
            table.add_row(status, styled_title)

    console.print(header)
    console.print(table)
    