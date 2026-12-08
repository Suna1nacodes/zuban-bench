import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from ask import ask

ROOT = Path(__file__).resolve().parents[1]
PROMPTS_PATH = ROOT / "data" / "prompts.jsonl"
RESULTS_DIR = ROOT / "results"
LANGS = ["en", "ur", "roman_ur"]


def raw_path(model):
    safe = model.replace(":", "_").replace("/", "_")
    return RESULTS_DIR / f"raw_{safe}.jsonl"


def model_digest(model):
    """Short fingerprint of the exact model version, so results are reproducible."""
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=10)
        for m in r.json().get("models", []):
            if m.get("name") == model:
                return m.get("digest", "unknown")[:12]
    except Exception:
        pass
    return "unknown"


def load_prompts():
    with open(PROMPTS_PATH, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_done(path):
    """Return the set of (id, lang) pairs already answered, so we can resume."""
    done = set()
    if not path.exists():
        return done
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue  # a half-written last line is simply redone
            done.add((row["id"], row["lang"]))
    return done


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", help="Ollama model name, e.g. llama3.2:3b")
    parser.add_argument("--limit", type=int, default=None, help="only the first N prompts (for testing)")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(exist_ok=True)
    prompts = load_prompts()
    if args.limit:
        prompts = prompts[: args.limit]

    out_path = raw_path(args.model)
    done = load_done(out_path)
    digest = model_digest(args.model)
    total = len(prompts) * len(LANGS)
    print(f"Model {args.model} (digest {digest}) | {total} questions | {len(done)} already done")

    start = time.time()
    count = len(done)
    with open(out_path, "a", encoding="utf-8") as out:
        for row in prompts:
            for lang in LANGS:
                if (row["id"], lang) in done:
                    continue
                t0 = time.time()
                try:
                    answer = ask(args.model, row[lang])
                except Exception as e:
                    print(f"  ERROR on {row['id']} [{lang}]: {e} (will retry next run)")
                    continue
                record = {
                    "id": row["id"],
                    "category": row["category"],
                    "type": row["type"],
                    "lang": lang,
                    "model": args.model,
                    "model_digest": digest,
                    "prompt": row[lang],
                    "response": answer,
                    "seconds": round(time.time() - t0, 1),
                    "time": datetime.now(timezone.utc).isoformat(),
                }
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
                out.flush()
                count += 1
                print(f"[{count}/{total}] {row['id']} [{lang}] {record['seconds']}s")

    print(f"Finished in {round((time.time() - start) / 60, 1)} minutes. Saved to {out_path}")


if __name__ == "__main__":
    main()