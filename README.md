# PersonalCA

This project is configured for **Python 3.10**.

## Setup (Python 3.10)

```bash
python3.10 -m venv .venv310
source .venv310/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python3.10 read_pdf.py
python3.10 chunk.py
python3.10 embed.py
```

Note: `embed.py` downloads model files from Hugging Face the first time, so internet access is required for that initial run.
# PersonalCA_using_RAG
