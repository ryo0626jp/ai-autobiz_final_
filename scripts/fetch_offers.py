from __future__ import annotations
from typing import Dict, Any, List
from .config import Settings

# 実運用では各ASPの正式API/リンク生成仕様に合わせて拡張してください。
# ここでは「高単価インターネット系」向けのプレースホルダ生成に留めます。

def build_offers(keyword: str) -> List[Dict[str, str]]:
    s = Settings()
    offers: List[Dict[str, str]] = []

    # 簡易ルール例
    if "光回線" in keyword:
        offers.append({
            "name": "光回線A（公式）",
            "url": f"https://example.com/lp?hikari=1&sid={s.vc_sid}&pid={s.vc_pid}",
            "note": "開通で成果"
        })
    if "格安SIM" in keyword:
        offers.append({
            "name": "格安SIM B（MNP）",
            "url": f"https://example.com/lp?sim=1&a8={s.a8_app_id}",
            "note": "MNPで成果"
        })
    if "VPN" in keyword or "vpn" in keyword.lower():
        offers.append({
            "name": "VPN Pro",
            "url": f"https://example.com/vpn?ref={s.moshimo_affiliate_id}",
            "note": "新規登録"
        })

    # デフォルトで2〜3件は埋める
    if not offers:
        offers = [
            {"name": "レンタルサーバーX", "url": f"https://example.com/rs?sid={s.vc_sid}&pid={s.vc_pid}", "note": "新規契約"},
            {"name": "VPS Y", "url": f"https://example.com/vps?a8={s.a8_app_id}", "note": "申込"},
        ]
    return offers[:3]
