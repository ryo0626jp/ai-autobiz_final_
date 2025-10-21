from __future__ import annotations
import csv, random, pathlib
from typing import Dict, Any, List

DATA = pathlib.Path(__file__).resolve().parents[1] / "data" / "keywords_internet.csv"

def pick_topic(seed: int | None = None) -> Dict[str, Any]:
    if seed is not None:
        random.seed(seed)
    rows: List[Dict[str, str]] = []
    with open(DATA, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            rows.append(r)
    topic = random.choice(rows)
    # 見出し素案
    headings = [
        f"{topic['keyword']}とは？仕組みとメリット",
        f"{topic['keyword']}の選び方チェックリスト",
        f"他社比較：{topic['keyword']}の代表サービス",
        f"よくある失敗例と回避策",
        f"申込み〜開通までの流れと注意点",
        f"Q&A：{topic['keyword']}の疑問解消"
    ]
    return {
        "keyword": topic["keyword"],
        "category": topic["category"],
        "notes": topic["notes"],
        "headings": headings,
        "lede": f"{topic['keyword']}を徹底解説。失敗しない選び方と高還元の申込先を紹介します。"
    }
