# Mengatur tampilan dan keyboard binding
from mine.library import ischar
from mine.logic import add_task

header_length = 0

def display_header(title: str, decorator: str, content_lines: list[str] = []):
    global header_length
    
    if not isinstance(title, str):
        raise TypeError("[!] Title must be a string")
    ischar(decorator)

    mid_decorator = decorator * 3
    header_title = mid_decorator + " " + title + " " + mid_decorator
    section_length = max(
        len(header_title),
        *(len(line.expandtabs()) for line in content_lines),
    )
    header_length = max(header_length, section_length)
    
    print(decorator * section_length)
    print(header_title)
    print(decorator * section_length)
    
def end_of_line(decorator: str):
    global header_length
    
    ischar(decorator)
    
    print(decorator * header_length)
    
def _task_lines(new_task=None):
    tasks = ["Task1", "Task2", "Task3"]
    if new_task is not None:
        tasks.append(new_task)
    return [f"[] {task}" for task in tasks]

def dummy_list(new_task=None):
    for line in _task_lines(new_task):
        print(line)
        
def _shortcut_lines(key: list, function: list):
    return [f"{key[i]}\t: {function[i]}" for i in range(len(key))]

def main_menu_shortcut(key: list, function: list):
    for line in _shortcut_lines(key, function):
        print(line)

def main():
    global header_length
    header_length = 0
    new_task = add_task()
    # task_lines = _task_lines(new_task)
    keys = ["F2", "F1"]
    functions = ["Edit task", "Credits"]
    shortcut_lines = _shortcut_lines(keys, functions)
    
    display_header("Header", "=", shortcut_lines)
    dummy_list(new_task)
    display_header("Shortcut", "-", shortcut_lines)
    main_menu_shortcut(keys, functions)
    end_of_line("=")

if __name__ == "__main__":
    main()