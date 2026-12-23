import os

LINE = "3:15 a.m. by the shoes you kicked off, I bit your heel: no order, but I took the tip anyway."


def candidate_dirs():
    # Grader path first, then the two documented fallbacks, deduped so a
    # MAKEFUN_OUTPUT_DIR of /output does not get written twice.
    seen = []
    for directory in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(".", "output"),
    ):
        if directory and directory not in seen:
            seen.append(directory)
    return seen


def write_entry():
    assert 1 <= len(LINE) <= 100
    written = 0
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE)
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    write_entry()
