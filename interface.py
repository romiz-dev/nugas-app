from collections.abc import Sequence

from rich import box
from rich.align import Align
from rich.console import Console, Group, RenderableType
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

from logic import Task


class NugasInterface:
    def __init__(self, console: Console | None = None) -> None:
        self.console = console or Console()

    def show_main_menu(self, tasks: Sequence[Task]) -> None:
        self._show_screen(
            "Nugas App",
            self._task_table(tasks),
            Rule(style="dim"),
            Text(
                "1. Edit daftar tugas\n"
                "2. Hapus tugas yang sudah selesai\n"
                "3. Catatan pengembang\n"
                "4. Keluar"
            ),
        )

    def show_edit_menu(self, tasks: Sequence[Task]) -> None:
        self._show_screen(
            "Edit Tugas",
            self._task_table(tasks),
            Rule(style="dim"),
            Text(
                "1. Tambah tugas\n"
                "2. Centang tugas\n"
                "3. Hapus tugas yang dipilih\n"
                "4. Kembali"
            ),
        )

    def show_add_task(self, tasks: Sequence[Task]) -> None:
        self._show_screen(
            "Tambah Tugas",
            self._task_table(tasks),
            Rule(style="dim"),
            Text("Tambahkan tugas baru dengan mengisi nama tugas baru."),
        )

    def show_complete_tasks(self, tasks: Sequence[Task]) -> None:
        available_numbers = [
            index
            for index, task in enumerate(tasks, start=1)
            if not task.completed
        ]
        if available_numbers:
            available_text = self._format_number_ranges(available_numbers)
            instruction = Text(
                f"Pilih tugas yang ingin dicentang ({available_text}, 0 untuk kembali)."
            )
        else:
            instruction = Text("Horee! Semua tugas sudah selesai. (0 untuk kembali).")

        self._show_screen(
            "Centang Tugas",
            self._task_table(tasks),
            Rule(style="dim"),
            instruction,
        )

    def show_delete_tasks(self, tasks: Sequence[Task]) -> None:
        if len(tasks) == 1:
            instruction = Text(
                f"Pilih tugas yang ingin dihapus (1, 0 untuk kembali)."
            )
        elif tasks:
            instruction = Text(
                f"Pilih tugas yang ingin dihapus (1-{len(tasks)}, 0 untuk kembali)."
            )
        else:
            instruction = Text("Belum ada tugas untuk dihapus. (0 untuk kembali).")

        self._show_screen(
            "Hapus Tugas",
            self._task_table(tasks),
            Rule(style="dim"),
            instruction,
        )

    def show_exit_confirmation(self) -> None:
        self._show_screen(
            "Konfirmasi",
            Text("Apakah anda yakin ingin keluar?"),
        )

    def show_developer_notes(self) -> None:
        self._show_screen(
            "Catatan Pengembang",
            Text("Aplikasi ini dibuat karena gabut."),
            Rule(style="dim"),
            Text("Tekan Enter untuk kembali...", style="dim"),
        )

    def show_message(self, message: str, style: str = "yellow") -> None:
        self._center_panel(
            Panel(
                Text(message, style=style),
                border_style=style,
                width=self._panel_width(),
                expand=True,
            )
        )

    def show_error(self, message: str) -> None:
        self.show_message(message, style="red")

    def _task_table(self, tasks: Sequence[Task]) -> RenderableType:
        if not tasks:
            return Align.center(
                Text("Belum ada tugas.", style="dim"),
                width=max(1, self._panel_width() - 4),
            )

        table = Table(
            show_header=False,
            box=box.SIMPLE,
            pad_edge=False,
            padding=(0, 0),
            expand=True,
        )
        table.add_column("Tugas", overflow="fold", max_width=34)

        for task in tasks:
            row = Text()
            if task.completed:
                row.append("[✔]", style="green")
            else:
                row.append("[ ]", style="dim")
            row.append(" ")
            row.append(task.title)
            table.add_row(row)

        return table

    @staticmethod
    def _format_number_ranges(numbers: Sequence[int]) -> str:
        if not numbers:
            return ""

        ranges: list[str] = []
        range_start = previous_number = numbers[0]
        for number in numbers[1:]:
            if number == previous_number + 1:
                previous_number = number
                continue

            ranges.append(
                NugasInterface._format_number_range(range_start, previous_number)
            )
            range_start = previous_number = number

        ranges.append(NugasInterface._format_number_range(range_start, previous_number))
        return ", ".join(ranges)

    @staticmethod
    def _format_number_range(start: int, end: int) -> str:
        return str(start) if start == end else f"{start}-{end}"

    def _show_screen(self, title: str, *contents: RenderableType) -> None:
        self.console.clear()
        panel = Panel(
            Group(*contents),
            title=title,
            title_align="center",
            border_style="blue",
            width=self._panel_width(),
            expand=True,
        )
        self._center_panel(panel)

    def _panel_width(self) -> int:
        terminal_width = max(self.console.width, 1)
        return min(terminal_width, max(10, terminal_width // 2))

    def _center_panel(self, panel: Panel) -> None:
        self.console.print(Align.left(panel, width=max(self.console.width, 1)))
