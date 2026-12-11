import os

ENTRY = (
    "300g frozen peas, 50g butter, 30g parmesan. Brown butter 3 min toasty, "
    "blitz half peas in it silky, fold rest whole 30s, sweet pop, "
    "snow parmesan: $28 velouté."
)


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
