import os
import sys
from typing import NoReturn


def handle_arg_exceptions(e) -> NoReturn:
    sys.stderr.write(f"Caught error: {e}\n")
    sys.exit(1)


def read_file(filename: str) -> str:
    with open(filename, "r") as file:
        content = file.read()

    return content


def handle_parsing_args(filename) -> None:
    if os.path.exists(filename):
        if os.path.isdir(filename):
            handle_arg_exceptions("Directory path")
        if not os.access(filename, os.R_OK):
            handle_arg_exceptions("File is not readable: Permission denied")

        print(read_file(filename))  # Debug to show file is working
    else:
        handle_arg_exceptions("File does not exist")


def get_args() -> None:
    if len(sys.argv) > 2:
        handle_arg_exceptions("Too many args")

    try:
        f: str = sys.argv[1]
        handle_parsing_args(f)
    except IndexError as e:
        handle_arg_exceptions(e)


def main() -> None:
    get_args()


if __name__ == "__main__":
    main()
