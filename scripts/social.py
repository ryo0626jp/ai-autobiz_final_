from __future__ import annotations
from typing import Dict, Any, List

def build_x_post(title: str, url: str, offers: List[Dict[str, str]]) -> str:
    tail = ""
    if offers:
        tail = " | " + " / ".join([o['name'] for o in offers[:2]])
    hashtags = "#インターネット回線 #アフィリエイト #節約"
    return f"{title} {tail} {hashtags} {url}"[:270]
