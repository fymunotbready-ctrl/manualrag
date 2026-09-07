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
