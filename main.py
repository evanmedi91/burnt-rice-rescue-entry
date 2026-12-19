# Writes the three-step burnt rice rescue to entry.txt.
# Exactly three steps, 278 characters, texture kept, smoke cut.
import os

ENTRY = """1. Off the heat, no stirring: spoon only the pale top layer into a bowl, leaving dark grains behind.
2. Cover with a damp towel and lid; rest 5 minutes so steam softens it, loosening smoke.
3. Fluff with a fork, add lemon juice: separate grains, no char, barely a trace of burn."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
