import os

ENTRY_TEXT = "I can't come in: my goldfish staged an intervention, my sock vanished, and my doctor says I'm allergic to Mondays."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
