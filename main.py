import os

ENTRY = "I needed 400 lines to feature-flag the second 'l' in 'hello world', in case one felt too committed."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    line = ENTRY.strip()
    assert "\n" not in line and 1 <= len(line) <= 300
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
