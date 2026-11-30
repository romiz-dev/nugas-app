import time

from rich.console import Console
from rich.prompt import Prompt

from interface import NugasInterface
from library import get_confirmation, get_number
from logic import TaskStorageError, TodoApp


def main() -> int:
    console = Console()
    interface = NugasInterface(console)

    try:
        app = TodoApp()
    except TaskStorageError as error:
        interface.show_error(f"Gagal memuat tugas: {error}")
        return 1

    try:
        _run_app(app, interface, console)
    except (EOFError, KeyboardInterrupt):
        console.print("\n[yellow]Aplikasi dihentikan.[/yellow]")

    return 0


def _run_app(app: TodoApp, interface: NugasInterface, console: Console) -> None:
    while True:
        interface.show_main_menu(app.tasks)
        choice = get_number("Pilihanmu", 1, 4, console)

        if choice == 1:
            _run_edit_menu(app, interface, console)
        elif choice == 2:
            _delete_completed_tasks(app, interface, console)
        elif choice == 3:
            interface.show_developer_notes()
            Prompt.ask("Tekan Enter untuk kembali", default="", console=console)
        elif choice == 4:
            interface.show_exit_confirmation()
            if get_confirmation("[Y/n]", console):
                console.print("[bold green]Menghentikan program...[/bold green]")
                time.sleep(2)
                console.clear()
                return


def _run_edit_menu(
    app: TodoApp,
    interface: NugasInterface,
    console: Console,
) -> None:
    while True:
        interface.show_edit_menu(app.tasks)
        choice = get_number("Pilihanmu", 1, 4, console)

        if choice == 1:
            _add_task(app, interface, console)
        elif choice == 2:
            _complete_task(app, interface, console)
        elif choice == 3:
            _delete_task(app, interface, console)
        elif choice == 4:
            return


def _add_task(
    app: TodoApp,
    interface: NugasInterface,
    console: Console,
) -> None:
    interface.show_add_task(app.tasks)
    while True:
        title = Prompt.ask("Nama tugas baru", console=console).strip()
        if not title:
            interface.show_error("Nama tugas tidak boleh kosong.")
            continue

        try:
            app.add_task(title)
        except (ValueError, TaskStorageError) as error:
            interface.show_error(f"Tugas tidak dapat ditambahkan: {error}")
            Prompt.ask("Tekan Enter untuk melanjutkan", default="", console=console)
        return


def _complete_task(
    app: TodoApp,
    interface: NugasInterface,
    console: Console,
) -> None:
    while True:
        tasks = app.tasks
        interface.show_complete_tasks(tasks)
        pending_numbers = {
            index
            for index, task in enumerate(tasks, start=1)
            if not task.completed
        }
        if not pending_numbers:
            get_number("Pilihanmu", 0, 0, console)
            return

        task_number = get_number(
            "Pilihanmu",
            0,
            len(tasks),
            console,
            allowed_values=pending_numbers | {0},
        )
        if task_number == 0:
            return

        try:
            app.complete_task(task_number)
        except (ValueError, TaskStorageError) as error:
            interface.show_error(f"Tugas tidak dapat dicentang: {error}")
            Prompt.ask("Tekan Enter untuk melanjutkan", default="", console=console)


def _delete_task(
    app: TodoApp,
    interface: NugasInterface,
    console: Console,
) -> None:
    while True:
        tasks = app.tasks
        interface.show_delete_tasks(tasks)
        task_number = get_number("Pilihanmu", 0, len(tasks), console)
        if task_number == 0:
            return

        try:
            app.delete_task(task_number)
        except (ValueError, TaskStorageError) as error:
            interface.show_error(f"Tugas tidak dapat dihapus: {error}")
            Prompt.ask("Tekan Enter untuk melanjutkan", default="", console=console)


def _delete_completed_tasks(
    app: TodoApp,
    interface: NugasInterface,
    console: Console,
) -> None:
    interface.show_main_menu(app.tasks)
    if not get_confirmation("Hapus semua tugas yang sudah selesai? [Y/n]", console):
        return

    try:
        deleted_count = app.delete_completed_tasks()
    except TaskStorageError as error:
        interface.show_error(f"Tugas selesai tidak dapat dihapus: {error}")
        Prompt.ask("Tekan Enter untuk melanjutkan", default="", console=console)
        return

    message = (
        f"{deleted_count} tugas selesai dihapus."
        if deleted_count
        else "Tidak ada tugas selesai untuk dihapus."
    )
    interface.show_message(message, style="green")
    Prompt.ask("Tekan Enter untuk kembali", default="", console=console)


if __name__ == "__main__":
    raise SystemExit(main())