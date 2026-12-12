"""Your Session Has Expired: The One-Line Version That Hurts.

Entry for the make.fun one-line competition. Writes a single line
(1-199 characters) to /output/entry.txt, falling back to a local
output folder when /output is not writable.
"""

import os

# The scene: a wedding registry, nearly finished.
SCENE = "Your wedding registry session expired at item 212 of 240."

# The polite system voice asking you to start over.
PROMPT = "Please log in again"

# The damage report, escalating from silly to personal.
DAMAGE = (
    "we saved the blender twice, "
    "deleted the honeymoon fund, "
    "and your fiancé is now listed as 'Kevin, plus one.'"
)

MIN_CHARS = 1
MAX_CHARS = 199


def build_entry():
    """Assemble the one-line entry from its meaningful parts."""
    return f"{SCENE} {PROMPT} — {DAMAGE}"


def validate_entry(entry):
    """Enforce the competition rules: one line, 1-199 characters."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry length {len(entry)} outside 1-199")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    return entry


def write_entry(entry):
    """Write to /output/entry.txt; fall back to a local output folder."""
    candidates = ["/output", "output"]
    last_error = None
    for folder in candidates:
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(entry + "\n")
            return target
        except OSError as err:
            last_error = err
    raise last_error


def main():
    entry = validate_entry(build_entry())
    target = write_entry(entry)
    print(entry)
    print(f"chars: {len(entry)}")
    print(f"written: {target}")


if __name__ == "__main__":
    main()
