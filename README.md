

![Tests](https://github.com/fymunotbready-ctrl/manualrag/actions/workflows/test.yml/badge.svg)




![Python](https://img.shields.io/badge/python-3.10%2B-blue)




![License](https://img.shields.io/badge/license-MIT-green)



# ManualRAG

Ask a technical note. Every answer must point at a sentence.

**Internship signal (2026):** RAG + citations + a scored question set.
**Dream:** space/energy knowledge, queryable.

## v1
- Tiny built-in manual (orbits + watts)
- Keyword retrieve (upgrade to embeddings later)
- Answer = best snippet + citation id
- 8 gold questions in `eval.json`

## Not v1
Fine-tuned LLM, "replaces engineers."

## Run
```
python3 rag.py
python3 eval_rag.py
```

## Project Structure

.
├── src/            # source code
├── tests/          # unit tests
├── .github/workflows/test.yml   # CI: runs tests on every push
├── LICENSE
└── README.md

## Running

python3 -m unittest discover -s tests -t .
