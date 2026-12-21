import os
import sys
from pathlib import Path

TEXT = "I fixed the clock by hitting it. Your father says that is not a repair. The clock has not missed a minute since."


def output_dir() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
