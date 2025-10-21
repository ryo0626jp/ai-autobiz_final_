from __future__ import annotations
from typing import Dict, Any, List
import google.generativeai as genai
from .config import Settings

SYSTEM_PROMPT = ("""あなたはSEOに強い日本語テクニカルライターです。下記の制約を厳密に守り、専門的でわかりやすい記事本文（HTML断片可）を出力してください。- 文章は日本語で、分かち書き不要、冗長表現を避ける- E-E-A-T: 具体事例・数値・比較表・手順- 一般論だけでなく、読者の意思決定に役立つ説明- セクションごとにh2→段落→箇条書き→表（必要時）- 過度な誇張は避け、最新トレンドや比較観点を示す- 1セクション 250〜500字程度- ASPリンクはプレースホルダ（{{OFFER_x}}）を挿入""")

def generate_article(topic: Dict[str, Any], headings: List[str]) -> List[Dict[str, Any]]:
    s = Settings()
    genai.configure(api_key=s.gemini_api_key)
    model = genai.GenerativeModel(s.gemini_model)

    sections: List[Dict[str, Any]] = []
    for h in headings:
        user_prompt = f"話題: {topic['keyword']}\n見出し: {h}\n出力: HTML断片（<p>,<ul>,<ol>,<table> 可）。CTAやリンクは {{OFFER_1}} などプレースホルダに。"
        resp = model.generate_content([SYSTEM_PROMPT, user_prompt])
        html = resp.text or ""
        sections.append({"h2": h, "html": html, "img": None})
    return sections
