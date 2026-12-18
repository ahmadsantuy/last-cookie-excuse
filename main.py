import os

ENTRY = (
    "I labeled the last Christmas cookie DO NOT EAT, then spent "
    "20 minutes obeying it in smaller and smaller bites."
)


def main():
    assert 1 <= len(ENTRY) <= 120
    assert len((ENTRY + "\n").encode("utf-8")) <= 121
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
