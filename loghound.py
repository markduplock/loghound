import sys
from typing import NoReturn


def handle_arg_exceptions(e) -> NoReturn:
    print(f"Caught error: {e}")
    sys.exit(1)


def read_file(filename: str) -> str:
    with open(filename, "r") as file:
        content = file.read()

    return content


def handle_parsing_args(filename):
    if filename:
        # check the filename exists
        pass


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
