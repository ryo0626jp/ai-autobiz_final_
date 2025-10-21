from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    # WordPress
    wp_base_url2: str = os.getenv("WP_BASE_URL2", "").rstrip("/")
    wp_user: str = os.getenv("WP_USER", "")
    wp_app_password: str = os.getenv("WP_APP_PASSWORD", "")

    # Gemini
    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")

    # ASP
    a8_app_id: str = os.getenv("A8_APP_ID", "")
    moshimo_affiliate_id: str = os.getenv("MOSHIMO_AFFILIATE_ID", "")
    vc_sid: str = os.getenv("VALUECOMMERCE_SID", "")
    vc_pid: str = os.getenv("VALUECOMMERCE_PID", "")

    def validate(self, strict: bool = False) -> None:
        missing = []
        if not self.wp_base_url2: missing.append("WP_BASE_URL2")
        if not self.wp_user: missing.append("WP_USER")
        if not self.wp_app_password: missing.append("WP_APP_PASSWORD")
        if not self.gemini_api_key: missing.append("GEMINI_API_KEY")
        if strict and missing:
            raise RuntimeError(f"Missing env: {missing}")
