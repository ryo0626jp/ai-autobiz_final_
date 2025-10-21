from __future__ import annotations
import argparse
from typing import List
from .config import Settings
from . import content_plan, gemini_client, fetch_offers, render_post, wordpress_client, social

def run(dry_run: bool = False) -> None:
    cfg = Settings()
    cfg.validate(strict=not dry_run)

    plan = content_plan.pick_topic()
    title = f"{plan['keyword']}の選び方と比較｜{plan['category'].upper()}高還元ガイド"
    sections = gemini_client.generate_article(plan, plan['headings'])
    offers = fetch_offers.build_offers(plan['keyword'])

    html = render_post.render_article(
        title=title,
        lede=plan['lede'],
        headings=plan['headings'],
        sections=sections,
        offers=offers,
        base_url=cfg.wp_base_url2
    )

    if dry_run:
        print("[DRY-RUN] title:\n", title)
        print("[DRY-RUN] offers:", offers)
        print("[DRY-RUN] html head:", html[:800])
        return

    res = wordpress_client.create_post(title, html, status="publish")
    link = res.get("link", "")
    xpost = social.build_x_post(title, link, offers)
    print("Published:", link)
    print("X post:", xpost)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scheduler", nargs="?")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    run(dry_run=args.dry_run)

if __name__ == "__main__":
    main()
