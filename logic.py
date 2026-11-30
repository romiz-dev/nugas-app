import json
from dataclasses import dataclass
from pathlib import Path


class TaskStorageError(Exception):
    pass


@dataclass(frozen=True)
class Task:
    title: str
    completed: bool = False

    @classmethod
    def from_dict(cls, data: object) -> "Task":
        if not isinstance(data, dict):
            raise ValueError("Setiap tugas harus berupa objek.")

        title = data.get("title")
        completed = data.get("completed")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Judul tugas harus berupa teks yang tidak kosong.")
        if not isinstance(completed, bool):
            raise ValueError("Status tugas harus bernilai true atau false.")

        return cls(title=title, completed=completed)

    def to_dict(self) -> dict[str, str | bool]:
        return {"title": self.title, "completed": self.completed}


class TodoApp:
    def __init__(self, storage_path: str | Path | None = None) -> None:
        self._storage_path = (
            Path(storage_path)
            if storage_path is not None
            else Path(__file__).with_name("tasks.json")
        )
        self._tasks = self._load_tasks()

    @property
    def tasks(self) -> tuple[Task, ...]:
        return tuple(self._tasks)

    def add_task(self, title: str) -> Task:
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Judul tugas tidak boleh kosong.")

        task = Task(title=title.strip())
        self._save_tasks([*self._tasks, task])
        self._tasks.append(task)
        return task

    def complete_task(self, task_number: int) -> Task:
        task = self._get_task(task_number)
        if task.completed:
            raise ValueError("Tugas tersebut sudah selesai.")

        updated_task = Task(title=task.title, completed=True)
        updated_tasks = list(self._tasks)
        updated_tasks[task_number - 1] = updated_task
        self._save_tasks(updated_tasks)
        self._tasks = updated_tasks
        return updated_task

    def delete_task(self, task_number: int) -> Task:
        task = self._get_task(task_number)
        updated_tasks = list(self._tasks)
        del updated_tasks[task_number - 1]
        self._save_tasks(updated_tasks)
        self._tasks = updated_tasks
        return task

    def delete_completed_tasks(self) -> int:
        updated_tasks = [task for task in self._tasks if not task.completed]
        deleted_count = len(self._tasks) - len(updated_tasks)
        if deleted_count:
            self._save_tasks(updated_tasks)
            self._tasks = updated_tasks
        return deleted_count

    def _get_task(self, task_number: int) -> Task:
        if not isinstance(task_number, int) or not 1 <= task_number <= len(self._tasks):
            raise ValueError("Nomor tugas berada di luar rentang.")
        return self._tasks[task_number - 1]

    def _load_tasks(self) -> list[Task]:
        try:
            data = json.loads(self._storage_path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        except json.JSONDecodeError as error:
            raise TaskStorageError(
                f"File tugas bukan JSON yang valid: {self._storage_path}"
            ) from error
        except OSError as error:
            raise TaskStorageError(
                f"Tidak dapat membaca file tugas {self._storage_path}: {error}"
            ) from error

        if not isinstance(data, list):
            raise TaskStorageError("Data tugas harus berupa daftar.")

        try:
            return [Task.from_dict(item) for item in data]
        except ValueError as error:
            raise TaskStorageError(f"Data tugas tidak valid: {error}") from error

    def _save_tasks(self, tasks: list[Task]) -> None:
        data = [task.to_dict() for task in tasks]
        try:
            self._storage_path.parent.mkdir(parents=True, exist_ok=True)
            self._storage_path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        except OSError as error:
            raise TaskStorageError(
                f"Tidak dapat menyimpan file tugas {self._storage_path}: {error}"
            ) from error