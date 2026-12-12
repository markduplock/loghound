import datetime
import os
import sys
from typing import NoReturn


def handle_exceptions(e) -> NoReturn:
    sys.stderr.write(f"Caught error: {e}\n")
    sys.exit(1)


def read_file(filename: str) -> None:
    try:
        with open(filename, "r") as file:
            file_content = [x.rstrip("\n") for x in file if x != "\n"]

    except FileNotFoundError:
        handle_exceptions("File not found")
    except PermissionError:
        handle_exceptions("Permission denied")
    except UnicodeDecodeError:
        handle_exceptions("Encoding error")
    except OSError:
        handle_exceptions("File read error")

    handle_parsing_file_contents(file_content)


def handle_parsing_file_contents(content) -> None:
    if not content:
        handle_exceptions("File contains no content")
    else:
        for log_entry in content:
            parse_log_entry(log_entry)


def parse_log_entry(log_entry):
    # Right now this only supports the following format:
    # {Timestamp} {Severity} {Message}
    print(log_entry)


def handle_parsing_args(filename) -> None:
    if os.path.isdir(filename):
        handle_exceptions("Directory path")

    read_file(filename)


def get_args() -> None:
    if len(sys.argv) > 2:
        handle_exceptions("Too many args")

    try:
        f: str = sys.argv[1]

    except IndexError as e:
        handle_exceptions(e)

    handle_parsing_args(f)


def main() -> None:
    get_args()


if __name__ == "__main__":
    main()
