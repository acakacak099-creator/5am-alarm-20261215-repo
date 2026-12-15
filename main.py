"""Write the 5 A.M. alarm-clock text to entry.txt."""

import os

ENTRY = (
    "Rise and shine! Your bed just filed a restraining order, "
    "effective immediately — I get custody until coffee."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
