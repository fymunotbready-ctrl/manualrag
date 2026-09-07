"""ManualRAG v0 — keyword retrieval with citations."""

from pathlib import Path

MANUAL = Path(__file__).with_name("manual.txt").read_text().splitlines()


def snippets() -> list[tuple[str, str]]:
    out = []
    for line in MANUAL:
        line = line.strip()
        if not line:
            continue
        cid, _, text = line.partition("] ")
        out.append((cid.strip("["), text.strip()))
    return out


def retrieve(question: str, k: int = 2) -> list[tuple[str, str, int]]:
    words = [w.lower().strip("?.,") for w in question.split() if len(w.strip("?.,")) >= 3]
    scored = []
    for cid, text in snippets():
        score = sum(text.lower().count(w) for w in words)
        scored.append((score, cid, text))
    scored.sort(reverse=True)
    return [(cid, text, score) for score, cid, text in scored[:k] if score > 0]


def answer(question: str) -> str:
    hits = retrieve(question)
    if not hits:
        return "No citation. I do not know."
    cid, text, _ = hits[0]
    return f"{text} [{cid}]"


if __name__ == "__main__":
    for q in [
        "How long is the ISS period?",
        "How many watt hours for ten lights?",
    ]:
        print(q)
        print(" ", answer(q))
