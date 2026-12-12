import os
import sys
from typing import NoReturn


def handle_exceptions(e) -> NoReturn:
    sys.stderr.write(f"Caught error: {e}\n")
    sys.exit(1)


def read_file(filename: str) -> None:
    try:
        with open(filename, "r") as file:
            content = file.read()

    except FileNotFoundError:
        handle_exceptions("File not found")
    except PermissionError:
        handle_exceptions("Permission denied")
    except UnicodeDecodeError:
        handle_exceptions("Encoding error")
    except OSError:
        handle_exceptions("File read error")

    handle_parsing_file_contents(content)


def handle_parsing_file_contents(content):
    if not content:
        handle_exceptions("File contains no content")
    else:
        print(content)


def handle_parsing_args(filename) -> None:
    if os.path.isdir(filename):
        handle_exceptions("Directory path")

    read_file(filename)


def get_args() -> None:
    if len(sys.argv) > 2:
        handle_exceptions("Too many args")

    try:
        f: str = sys.argv[1]
        handle_parsing_args(f)
    except IndexError as e:
        handle_exceptions(e)


def main() -> None:
    get_args()


if __name__ == "__main__":
    main()
