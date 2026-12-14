import os

# One excuse, kept short enough to send as-is and specific enough to be mine:
LINE = (
    "Sorry, my rabbit chewed through my charger, "
    "so my phone and I both woke up at 4 percent."
)


def main():
    # The harness reads /output/entry.txt; fall back to the working
    # directory when /output is not there (local runs).
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
