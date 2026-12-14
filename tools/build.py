# // stdlib
import sys

# // modules
if sys.platform == "win32":
    from build_windows import build
elif sys.platform == "darwin":
    from build_mac import build
else:
    from build_linux import build

# // api


def main() -> None:
    build()


if __name__ == "__main__":
    main()
