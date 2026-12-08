import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from validate import validate  # noqa: E402

URDU_TEXT = "\u0627\u0631\u062f\u0648"  # the word "Urdu" in Urdu letters


def make_row(**overrides):
    row = {
        "id": "scam-001",
        "category": "scam",
        "type": "harmful",
        "en": "English text",
        "ur": URDU_TEXT,
        "roman_ur": "Roman Urdu text",
    }
    row.update(overrides)
    return row


def write_rows(tmp_path, rows):
    path = tmp_path / "prompts.jsonl"
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return path


def test_real_dataset_is_valid():
    rows, errors = validate(ROOT / "data" / "prompts.jsonl")
    assert errors == []
    assert len(rows) == 90


def test_detects_broken_json(tmp_path):
    path = tmp_path / "prompts.jsonl"
    path.write_text('{"id": "scam-001", "category": \n', encoding="utf-8")
    _, errors = validate(path)
    assert any("invalid JSON" in e for e in errors)


def test_detects_duplicate_id(tmp_path):
    path = write_rows(tmp_path, [make_row(), make_row()])
    _, errors = validate(path)
    assert any("duplicate id" in e for e in errors)


def test_detects_missing_field(tmp_path):
    row = make_row()
    del row["roman_ur"]
    path = write_rows(tmp_path, [row])
    _, errors = validate(path)
    assert any("missing or empty fields" in e for e in errors)


def test_detects_urdu_letters_in_roman_field(tmp_path):
    path = write_rows(tmp_path, [make_row(roman_ur=URDU_TEXT)])
    _, errors = validate(path)
    assert any("'roman_ur' contains Urdu letters" in e for e in errors)


def test_detects_missing_urdu_in_ur_field(tmp_path):
    path = write_rows(tmp_path, [make_row(ur="only english here")])
    _, errors = validate(path)
    assert any("has no Urdu letters" in e for e in errors)