import sys
from typing import NoReturn


def handle_arg_exceptions(e) -> NoReturn:
    print(f"Caught error: {e}")
    sys.exit(1)


def read_file(filename: str) -> str:
    with open(filename, "r") as file:
        content = file.read()

    return content


def get_args() -> str:
    try:
        f: str = sys.argv[1]
        return f
    except IndexError as e:
        handle_arg_exceptions(e)


def main() -> None:
    filename: str = get_args()
    if filename:
        print(read_file(filename))
    else:
        pass


if __name__ == "__main__":
    main()
