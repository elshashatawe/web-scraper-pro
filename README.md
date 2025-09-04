# Web Scraper Pro (CLI + Logging + Tests)

**AR (العربية)** | **EN (English below)**

سكرابر احترافي قابل للتكوين عبر ملف YAML، مع CLI، تسجيل (logging)، ريترايز، واختبارات.
تم إعداد مشروع نظيف جاهز للرفع على GitHub.

## كيف تشغل المشروع سريعًا
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
pre-commit install

python -m web_scraper.cli --config configs/config.yaml
```
ستجد النتائج في: `outputs/quotes.csv` و `outputs/quotes.json`، والسجل في `outputs/run.log`.

## تخصيص الهدف
- عدّل `configs/config.yaml` (الرابط، المسار، عدد الصفحات).
- لو هتجمع نوع بيانات مختلف، أضف دالة بارس جديدة في `web_scraper/parsers.py` واستخدمها داخل `web_scraper/scraper.py`.

## نصائح قانونية
- احترم `robots.txt` وشروط الموقع.
- لا تستخدم السكربت في أغراض مخالفة.

## هيكل المشروع
```
web-scraper-pro/
  web_scraper/ (الكود + CLI)
  configs/ (ملف الإعدادات)
  data/ (لا تُرفع)
  outputs/ (نتائج)
  tests/ (اختبارات)
  Dockerfile, Makefile, .pre-commit-config.yaml, pyproject.toml, README.md
```

---

## EN (English)

A production‑ready, configurable web scraping starter with YAML config, CLI entry,
logging, retry loop, unit tests, and pre-commit hooks.

### Quickstart
```bash
python -m venv .venv
. .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
pre-commit install
python -m web_scraper.cli --config configs/config.yaml
```

### Customize
Edit `configs/config.yaml` (base_url, path, page range). Add parsers in
`web_scraper/parsers.py` and call them from `web_scraper/scraper.py`.

### Lint & Test
```bash
make lint
make test
```

### Docker
```bash
docker build -t web-scraper-pro .
docker run --rm -v $PWD/outputs:/app/outputs web-scraper-pro
```

### License
MIT
