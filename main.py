"""One unsent text message, written to entry.txt."""

import os

# 150 characters: within the 1-240 character, single-sentence gate.
ENTRY = "mom, i still have your last voicemail saved as 'grocery list' because renaming it to your name would mean admitting i'll never hear you say mine again"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
