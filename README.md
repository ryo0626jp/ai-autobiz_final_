# Gemini版 インターネット系・高単価アフィリエイト自動投稿システム

このリポジトリは、**Gemini API** を用いて記事を自動生成し、**WordPress REST API** で投稿、
**OGP最適化** と **ASP連携（A8.net / もしも / バリューコマース）** のリンク差し込み、
さらに **GitHub Actions** でスケジュール実行まで行う最小〜実運用向けの構成です。

> 前回データがない前提で **“今回ver”** として再構築しています。  
> 一文トリガー（再掲）：  
> **「Gemini版のインターネット系高単価アフィリエイト自動投稿システムの続きです。前回の最終構成（scriptsフォルダ＋GitHub Actions含む）を引き継いで進めたいです。」**

---

## 1. 構成

```
.
├─ .github/
│  └─ workflows/
│     └─ publish.yml        # GitHub Actions: CRON/手動実行で毎回1本投稿
├─ data/
│  └─ keywords_internet.csv # 高単価インターネット系キーワード種
├─ scripts/
│  ├─ config.py             # .envとGH Secretsのローダー
│  ├─ content_plan.py       # キーワード選定・見出し素案
│  ├─ gemini_client.py      # Gemini呼び出し（Google Generative AI or Vertex AI）
│  ├─ fetch_offers.py       # A8/もしも/VCの簡易リンク生成（実APIキーで拡張可）
│  ├─ render_post.py        # 記事HTML生成（OGP+構造化データ）
│  ├─ wordpress_client.py   # WP REST API 投稿
│  ├─ social.py             # X投稿文の生成（送信は任意拡張）
│  ├─ scheduler.py          # CLIエントリポイント（1本投稿）
│  └─ __main__.py           # `python -m scripts` で動作
├─ templates/
│  └─ post_template.html    # WordPressに掲載する本文テンプレ
├─ .env.sample              # ローカル検証用の環境変数テンプレ
├─ requirements.txt
└─ LICENSE
```

> **注意**: 本サンプルは「即運用可能」な最小構成。ASPの実API仕様は頻繁に更新されるため、`fetch_offers.py` の `TODO` 部分を実運用環境に合わせて拡張してください。

---

## 2. セットアップ

### 2-1. 依存
- Python 3.10+
- pip

```bash
pip install -r requirements.txt
cp .env.sample .env
# .env を編集して APIキーなどを入力
```

### 2-2. 必須環境変数（.env）
- `WP_BASE_URL2`: 例 `https://yourdomain.com` または `https://yourdomain.com/blog`
- `WP_USER`: WordPressのユーザー名
- `WP_APP_PASSWORD`: WordPress Application Password
- `GEMINI_API_KEY`: Google Generative AI (Gemini) APIキー
- `GEMINI_MODEL`: 例 `gemini-1.5-pro`（必要に応じて変更）
- （任意）`A8_APP_ID`, `MOSHIMO_AFFILIATE_ID`, `VALUECOMMERCE_SID`, `VALUECOMMERCE_PID` など

> **REST API エンドポイント形式**: `WP_BASE_URL2 + /wp-json/wp/v2/posts`  
> 例: `https://yourdomain.com/wp-json/wp/v2/posts`

---

## 3. 使い方

### 3-1. ローカルで1本投稿（テスト）
```bash
python -m scripts scheduler --dry-run   # 生成内容をコンソール出力のみ
python -m scripts scheduler             # 実際にWPへ投稿
```

### 3-2. GitHub Actionsで自動投稿
- リポジトリの **Settings → Secrets and variables → Actions → New repository secret** に以下を登録
  - `WP_BASE_URL2`, `WP_USER`, `WP_APP_PASSWORD`
  - `GEMINI_API_KEY`, `GEMINI_MODEL`（任意）
  - `A8_APP_ID`, `MOSHIMO_AFFILIATE_ID`, `VALUECOMMERCE_SID`, `VALUECOMMERCE_PID`（任意）
- `publish.yml` は **UTC** で `00,03,06,09,12` に実行設定（JSTの 09,12,15,18,21 相当）

手動実行は **Actions → publish → Run workflow** からOK。

---

## 4. カスタマイズ
- **キーワード**: `data/keywords_internet.csv` に追記
- **ライティング指示**: `gemini_client.py` の `SYSTEM_PROMPT` を調整
- **OGP/構造化データ**: `render_post.py` と `templates/post_template.html` を変更
- **SNS**: `social.py` を拡張してX/Instagram API連携を追加

---

## 5. ライセンス
MIT License
