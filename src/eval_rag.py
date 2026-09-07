import json
from pathlib import Path
from src.rag import answer

GOLD = [
    {"q": "ISS period?", "must_include": "92"},
    {"q": "watt hours ten lights five hours", "must_include": "500"},
    {"q": "Hohmann how many burns", "must_include": "two"},
    {"q": "period from mean motion", "must_include": "1440"},
]


def main():
    ok = 0
    rows = []
    for item in GOLD:
        a = answer(item["q"]).lower()
        hit = item["must_include"].lower() in a and "[" in answer(item["q"])
        ok += int(hit)
        rows.append({"q": item["q"], "pass": hit, "answer": answer(item["q"])})
    print(f"pass {ok}/{len(GOLD)}")
    Path("eval_results.json").write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
