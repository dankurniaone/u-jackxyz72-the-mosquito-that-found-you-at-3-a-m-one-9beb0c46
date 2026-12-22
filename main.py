import os
from pathlib import Path

LINE = (
    "3:06 a.m. by the sock drawer you left open, I bit your right calf. "
    "Your sock line drew the map."
)


def main():
    assert len(LINE) <= 100
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.append(Path("/output"))
    targets.append(Path("./output"))
    for target in targets:
        try:
            target.mkdir(parents=True, exist_ok=True)
            (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    main()
