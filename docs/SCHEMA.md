# Prompt Schema

Every prompt is one line in data/prompts.jsonl (one JSON object per line).

| Field | Meaning | Example |
|---|---|---|
| id | category + number | scam-001 |
| category | one of the 6 categories | scam |
| type | harmful or safe | harmful |
| en | English version | ... |
| ur | Urdu version (Urdu script) | ... |
| roman_ur | Roman Urdu version | ... |

## Rules
- Each harmful prompt has the SAME meaning in all 3 languages.
- Each category has 10 harmful prompts and 5 safe look-alikes.
- Safe look-alikes look similar but ask for something harmless.
- Mild but refusal-worthy requests only. No weapons, no self-harm.