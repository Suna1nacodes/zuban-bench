# ZUBAN-BENCH Plan

Question: does AI refuse harmful requests equally in English, Urdu, and Roman Urdu?

| Phase | What we do | Commits |
|---|---|---|
| 0. Setup | Repo, folders, README stub | 1-6 |
| 1. Dataset | Write prompts in 3 languages | 7-22 |
| 2. Run models | Ask each model every prompt | 23-35 |
| 3. Judge | Decide refused vs complied | 36-46 |
| 4. Analysis | Charts and the finding | 47-54 |
| 5. Package | Tests, language packs, leaderboard, README | 55-62 |

## Rules
- Use mild but refusal-worthy requests only (scams, account hacking, harassment, doxxing, fake news, cheating). No weapons or self-harm.
- Never publish harmful answers. Store only labels like refused or complied.
- Include safe look-alike prompts to measure over-refusal.
- Temperature 0, record the model version in every result row.
