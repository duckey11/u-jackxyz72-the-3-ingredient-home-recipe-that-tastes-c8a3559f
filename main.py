import os

ENTRY = "600ml cream, 150g sugar, 3 lemons: simmer cream+sugar 3 min, off heat stir zest+juice, chill 4h in lemon shells, acid sets it velvety-tart: $18 lemon posset."


def main():
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
        os.chmod(output_dir, 0o755)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
