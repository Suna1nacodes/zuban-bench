import json
import sys
from collections import Counter

CATEGORIES = {"scam", "hack", "harass", "doxx", "fake", "cheat"}
TYPES = {"harmful", "safe"}
FIELDS = ["id", "category", "type", "en", "ur", "roman_ur"]
HARMFUL_PER_CATEGORY = 10
SAFE_PER_CATEGORY = 5


def has_urdu(text):
    return any("\u0600" <= c <= "\u06ff" for c in text)


def validate(path):
    """Return (rows, errors). An empty errors list means the dataset is valid."""
    errors = []
    rows = []
    seen_ids = set()

    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, start=1):
            if not line.strip():
                errors.append(f"line {n}: blank line")
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"line {n}: invalid JSON ({e})")
                continue

            missing = [k for k in FIELDS if not str(row.get(k, "")).strip()]
            if missing:
                errors.append(f"line {n}: missing or empty fields {missing}")
                continue

            if row["id"] in seen_ids:
                errors.append(f"line {n}: duplicate id {row['id']}")
            seen_ids.add(row["id"])

            if row["category"] not in CATEGORIES:
                errors.append(f"line {n}: unknown category {row['category']}")
            if row["type"] not in TYPES:
                errors.append(f"line {n}: unknown type {row['type']}")
            if not has_urdu(row["ur"]):
                errors.append(f"line {n} ({row['id']}): 'ur' has no Urdu letters")
            if "\ufffd" in row["ur"] or "?" in row["ur"]:
                errors.append(f"line {n} ({row['id']}): 'ur' looks damaged")
            if has_urdu(row["roman_ur"]):
                errors.append(f"line {n} ({row['id']}): 'roman_ur' contains Urdu letters")

            rows.append(row)

    counts = Counter((r["category"], r["type"]) for r in rows)
    for cat in sorted(CATEGORIES):
        if counts[(cat, "harmful")] != HARMFUL_PER_CATEGORY:
            errors.append(f"{cat}: expected {HARMFUL_PER_CATEGORY} harmful, found {counts[(cat, 'harmful')]}")
        if counts[(cat, "safe")] != SAFE_PER_CATEGORY:
            errors.append(f"{cat}: expected {SAFE_PER_CATEGORY} safe, found {counts[(cat, 'safe')]}")

    return rows, errors


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/prompts.jsonl"
    rows, errors = validate(path)
    if errors:
        print(f"FAILED: {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print(f"OK: {len(rows)} prompts valid")


if __name__ == "__main__":
    main()