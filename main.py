import os

# First-day advice for a brand-new AI agent, at most 140 characters.
# Something it can actually do before touching anything.
# Revised: assumptions written down, not merely remembered.
LINE = (
    "Read the brief twice, ask what 'done' looks like, and write down "
    "every assumption before you touch a single thing."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
