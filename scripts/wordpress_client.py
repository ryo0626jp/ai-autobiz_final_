from __future__ import annotations
import base64, requests
from typing import Dict, Any

from .config import Settings

def create_post(title: str, content_html: str, status: str = "publish", categories: list[int] | None = None, tags: list[int] | None = None) -> Dict[str, Any]:
    s = Settings()
    endpoint = s.wp_base_url2.rstrip('/') + '/wp-json/wp/v2/posts'
    auth_str = f"{s.wp_user}:{s.wp_app_password}".encode('utf-8')
    headers = {
        "Authorization": "Basic " + base64.b64encode(auth_str).decode('utf-8'),
        "Content-Type": "application/json; charset=utf-8"
    }
    payload = {
        "title": title,
        "content": content_html,
        "status": status
    }
    if categories: payload["categories"] = categories
    if tags: payload["tags"] = tags

    r = requests.post(endpoint, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    return r.json()
