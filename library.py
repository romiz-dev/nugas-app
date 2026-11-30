from rich.console import Console
from rich.prompt import Prompt


def get_number(
    prompt: str,
    minimum: int,
    maximum: int,
    console: Console,
    allowed_values: set[int] | None = None,
) -> int:
    if minimum > maximum:
        raise ValueError("minimum cannot be greater than maximum")

    while True:
        response = Prompt.ask(prompt, console=console).strip()
        if not response:
            console.print("[red]Input tidak boleh kosong. Masukkan angka.[/red]")
            continue

        try:
            number = int(response)
        except ValueError:
            console.print("[red]Input harus berupa angka.[/red]")
            continue

        if not minimum <= number <= maximum:
            console.print(f"[red]Masukkan angka antara {minimum} dan {maximum}.[/red]")
            continue
        if allowed_values is not None and number not in allowed_values:
            console.print("[red]Pilihan tersebut tidak tersedia.[/red]")
            continue

        return number


def get_confirmation(
    prompt: str,
    console: Console,
    default: bool = True,
) -> bool:
    default_answer = "Y" if default else "n"

    while True:
        response = Prompt.ask(prompt, default=default_answer, console=console).strip().lower()
        if response in {"y", "yes"}:
            return True
        if response in {"n", "no"}:
            return False

        console.print("[red]Masukkan Y atau n.[/red]")
