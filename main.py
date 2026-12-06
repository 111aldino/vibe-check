import os

TEXT = "My codebase gives off the vibe of a 2021 comment saying do not touch this, nobody knows why it works, on the function everything depends on."


def main():
    targets = ["/output/entry.txt", "output/entry.txt"]
    for path in targets:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt")


if __name__ == "__main__":
    main()
