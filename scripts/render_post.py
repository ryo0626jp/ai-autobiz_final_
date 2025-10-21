from __future__ import annotations
import json
from datetime import datetime, timezone, timedelta
from typing import Dict, Any, List
from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path

def render_article(title: str, lede: str, headings: List[str], sections: List[Dict[str, Any]], offers: List[Dict[str, str]], base_url: str) -> str:
    env = Environment(
        loader=FileSystemLoader(str(Path(__file__).resolve().parents[1] / "templates")),
        autoescape=select_autoescape(['html', 'xml'])
    )
    template = env.get_template("post_template.html")

    # 仮のOGP
    og_title = title
    og_description = lede[:120]
    og_url = base_url.rstrip('/') + '/'
    og_image = base_url.rstrip('/') + '/wp-content/uploads/ogp_default.jpg'

    # 構造化データ
    jst = timezone(timedelta(hours=9))
    article_schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "datePublished": datetime.now(jst).isoformat(),
        "author": {"@type": "Person", "name": "Kirei Days 編集部"},
        "image": [og_image],
        "description": og_description
    }

    html = template.render(
        og_title=og_title,
        og_description=og_description,
        og_url=og_url,
        og_image=og_image,
        title=title,
        lede=lede,
        headings=headings,
        sections=sections,
        offers=offers,
        article_schema_json=json.dumps(article_schema, ensure_ascii=False, indent=2)
    )
    return html
