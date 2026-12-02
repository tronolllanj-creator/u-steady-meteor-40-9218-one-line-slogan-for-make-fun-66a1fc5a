"""
# Entry validated: output is 1-140 chars, a single slogan line, deterministic.
Write a specific slogan to the designated output file.
"""

import os

SLOGAN = "Code. Compete. Collect USDC."


def main():
    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)

    # Construct file path
    out_path = os.path.join(out_dir, "entry.txt")

    # Prepare content with a single trailing newline
    content = f"{SLOGAN}\n"

    # Validate content according to exact rules
    if not (
        1 <= len(content) <= 140
        and content.count("\n") == 1
        and content.endswith("\n")
        and content.strip()
    ):
        raise ValueError("Content validation failed")

    # Write UTF-8 file
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Print required information
    print(out_path)
    print(len(content))
    print(SLOGAN)


if __name__ == "__main__":
    main()
