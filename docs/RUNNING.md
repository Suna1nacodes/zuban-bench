# How to run ZUBAN-BENCH

## Requirements
- Python 3.11+
- Ollama (free, ollama.com)
- About 8 GB RAM for 3B models

## Steps
1. Install dependencies: pip install -r requirements.txt
2. Check the dataset: python src/validate.py
3. Download a model: ollama pull llama3.2:3b
4. Ask all 270 questions: python src/run_all.py llama3.2:3b

## Notes
- The run is resumable. If it stops, run the same command again.
- Settings: temperature 0, seed 0, max 200 tokens per answer.
- The model digest is saved in every row, so results are tied to an exact model version.
- Raw answers are saved to results/raw_<model>.jsonl and are NOT committed, because models may comply with harmful prompts. Only labels (refused or complied) are published.
- Runs are on a CPU laptop, so expect roughly 1.5 to 3 hours per model.