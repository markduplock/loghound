import os
import sys
from genericpath import isdir
from typing import NoReturn


def handle_arg_exceptions(e) -> NoReturn:
    print(f"Caught error: {e}")
    sys.exit(1)


def read_file(filename: str) -> str:
    with open(filename, "r") as file:
        content = file.read()

    return content


def handle_parsing_args(filename) -> None:
    if os.path.exists(filename):
        if os.path.isdir(filename):
            handle_arg_exceptions("Directory path")
        else:
            print(read_file(filename))  # Debug to show file is working
    else:
        handle_arg_exceptions("File does not exist")


def get_args() -> None:
    try:
        f: str = sys.argv[1]
        handle_parsing_args(f)
    except IndexError as e:
        handle_arg_exceptions(e)


def main() -> None:
    get_args()


if __name__ == "__main__":
    main()
