import os

LINE = "Sorry, Bimo: after 37 storms of shielding your hair while my ribs bent backwards, I hid behind the café door. You called it vanishing; I call it my first dry day off."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
