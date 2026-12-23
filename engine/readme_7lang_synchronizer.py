"""
Cyclic 7+N Language README.md Synchronizer & Schema.org SoftwareSourceCode Microdata Engine
Driven by WORLD-OF-METARANG/audit-engine (`REPO-040`) and `i18n-engine/registry/locales.json`.
"""
import json
import re
from pathlib import Path

HEADER_START = "<!-- METARANG-7LANG-HEADER-START -->"
HEADER_END = "<!-- METARANG-7LANG-HEADER-END -->"

FALLBACK_LOCALES = [
    {"code": "en", "bcp47": "en-US", "nameEn": "English", "nameNative": "English", "dir": "ltr"},
    {"code": "fa", "bcp47": "fa-IR", "nameEn": "Persian", "nameNative": "فارسی", "dir": "rtl"},
    {"code": "ar", "bcp47": "ar-SA", "nameEn": "Arabic", "nameNative": "العربية", "dir": "rtl"},
    {"code": "ru", "bcp47": "ru-RU", "nameEn": "Russian", "nameNative": "Русский", "dir": "ltr"},
    {"code": "zh", "bcp47": "zh-CN", "nameEn": "Chinese", "nameNative": "简体中文", "dir": "ltr"},
    {"code": "tr", "bcp47": "tr-TR", "nameEn": "Turkish", "nameNative": "Türkçe", "dir": "ltr"},
    {"code": "ja", "bcp47": "ja-JP", "nameEn": "Japanese", "nameNative": "日本語", "dir": "ltr"},
]

LOCALE_TEMPLATES = {
    "fa": {
        "subtitle": "مستندات رسمی معماری، استانداردهای کیفیت و راهنمای مشارکت متن‌باز",
        "s1": "## ۱. معرفی مخزن و جایگاه در اکوسیستم ۴۰ مخزنی متارنگ",
        "p1": "مخزن **`WORLD-OF-METARANG/{slug}`** (`{repo_id}`) یکی از اجزای رسمی اکوسیستم بین‌المللی و متن‌باز **متاورس رنگ (WORLD-OF-METARANG)** در لایه معماری **«{domain}»** و مبتنی بر پشته فناوری **`{stack}`** است. عملکرد فنی: {summary}",
        "s2": "## ۲. شناسنامه فنی و شاخص‌های آخرین بازرسی خودکار (`audit-engine`)",
        "th": "| شاخص حاکمیتی | وضعیت تأییدشده |\n| :--- | :--- |",
        "k_repo": "شناسه و نام مخزن",
        "k_dom": "دامنه معماری",
        "k_stk": "پشته فناوری",
        "k_aud": "نسخه آخرین بازرسی",
        "k_scr": "شاخص آمادگی ۱۰لایه",
        "k_loc": "پوشش مستندات چندزبانه",
        "s3": "## ۳. قوانین مشارکت، گیت‌های چهارگانه و رزومه بین‌المللی (`XP`)",
        "p3": (
            "1. **ثبت اولویت‌دار تسک در `task-hub`:** تعریف هرگونه قابلیت یا تسک جدید در [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) انجام می‌شود.\n"
            "2. **امضای حقوقی `DCO` و پین ۴۰ کاراکتری SHA:** تمامی کامیت‌ها نیازمند `Signed-off-by` و عبور از ۴ دروازه `ci-actions@v2` (حاکمیت، تست خودکار، امنیت `Semgrep/Trivy/Gitleaks` و گیت مشخصات هوش مصنوعی) هستند تا امتیاز `XP` در کارنامه بین‌المللی ثبت گردد.\n"
            "3. **مستندات مرجع انگلیسی:** برای جزئیات دستورات خط فرمان و دیاگرام‌های کد، فایل مرجع [`{root_rel}`]({root_link}) را مشاهده فرمایید."
        ),
    },
    "ar": {
        "subtitle": "الوثائق الرسمية للبنية المعمارية ومعايير الجودة ودليل المساهمة مفتوحة المصدر",
        "s1": "## ١. نظرة عامة وموقع المستودع في منظومة متارنغ (٤٠ مستودعاً)",
        "p1": "يمثل المستودع **`WORLD-OF-METARANG/{slug}`** (`{repo_id}`) مكوناً رسمياً في منظومة الميتافيرس الدولية مفتوحة المصدر **WORLD-OF-METARANG** ضمن طبقة **«{domain}»** بالاعتماد على **`{stack}`**. الدور التقني: {summary}",
        "s2": "## ٢. البطاقة التقنية ومؤشرات التدقيق الآلي (`audit-engine`)",
        "th": "| مؤشر الحوكمة | الحالة المعتمدة |\n| :--- | :--- |",
        "k_repo": "معرف المستودع",
        "k_dom": "النطاق المعماري",
        "k_stk": "الحزمة التقنية",
        "k_aud": "إصدار التدقيق الآلي",
        "k_scr": "مؤشر الجاهزية (١٠ طبقات)",
        "k_loc": "تغطية اللغات الرسمية",
        "s3": "## ٣. حوكمة المساهمة وبوابات الفحص الأربع والسيرة الدولية (`XP`)",
        "p3": (
            "1. **بوابة المهام الموحدة (`task-hub`):** تُسجَّل جميع المهام الجديدة عبر [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub).\n"
            "2. **توقيع `DCO` وبوابات `ci-actions@v2`:** يشترط اجتياز بوابات الاختبار والأمان والمواصفات الأربع لتسجيل نقاط `XP` في السيرة المهنية الدولية.\n"
            "3. **المرجع الإنجليزي الكامل:** راجع الملف المرجعي [`{root_rel}`]({root_link}) للاطلاع على أوامر التشغيل."
        ),
    },
    "ru": {
        "subtitle": "Официальная архитектурная документация, стандарты качества и руководство контрибьютора",
        "s1": "## 1. Обзор репозитория в экосистеме WORLD-OF-METARANG (40 репозиториев)",
        "p1": "Репозиторий **`WORLD-OF-METARANG/{slug}`** (`{repo_id}`) — официальный модуль международной open-source метавселенной **WORLD-OF-METARANG** в домене **«{domain}»** на базе стека **`{stack}`**. Назначение: {summary}",
        "s2": "## 2. Технический паспорт и метрики аудита (`audit-engine`)",
        "th": "| Показатель управления | Подтверждённый статус |\n| :--- | :--- |",
        "k_repo": "Идентификатор репозитория",
        "k_dom": "Архитектурный домен",
        "k_stk": "Основной стек",
        "k_aud": "Версия авто-аудита",
        "k_scr": "Индекс готовности (10 уровней)",
        "k_loc": "Языковое покрытие",
        "s3": "## 3. Правила участия, 4 шлюза `ci-actions@v2` и международное резюме (`XP`)",
        "p3": (
            "1. **Единая точка входа (`task-hub`):** задачи регистрируются через [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub).\n"
            "2. **Подпись `DCO` и 40-символьный SHA:** каждый PR проходит 4 шлюза качества и безопасности для начисления подтверждённых `XP`.\n"
            "3. **Английский эталон:** полные CLI-инструкции доступны в [`{root_rel}`]({root_link})."
        ),
    },
    "zh": {
        "subtitle": "官方架构文档、质量门禁标准与开源贡献指南",
        "s1": "## 1. 仓库概览与 40 仓库生态定位",
        "p1": "**`WORLD-OF-METARANG/{slug}`** (`{repo_id}`) 是 **WORLD-OF-METARANG** 国际开源元宇宙生态在 **“{domain}”** 领域的官方模块，核心技术栈为 **`{stack}`**。模块职责：{summary}",
        "s2": "## 2. 技术规格与最新自动化审计指标 (`audit-engine`)",
        "th": "| 治理指标 | 已验证状态 |\n| :--- | :--- |",
        "k_repo": "仓库标识",
        "k_dom": "架构领域",
        "k_stk": "核心技术栈",
        "k_aud": "最新审计版本",
        "k_scr": "十层架构就绪度",
        "k_loc": "多语言文档覆盖",
        "s3": "## 3. 开源治理、四重门禁与国际工程师履历 (`XP`)",
        "p3": (
            "1. **统一任务入口 (`task-hub`)：** 所有新任务均在 [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) 统一立项。\n"
            "2. **`DCO` 签名与四重门禁：** PR 须通过 `ci-actions@v2` 构建、Semgrep/Trivy/Gitleaks 安全与 AI 规范门禁后自动计入国际 `XP` 履历。\n"
            "3. **英文主文档：** 详细命令行说明请参阅 [`{root_rel}`]({root_link})。"
        ),
    },
    "tr": {
        "subtitle": "Resmî Mimari Dokümantasyon, Kalite Kapıları ve Açık Kaynak Katkı Rehberi",
        "s1": "## 1. Depo Özeti ve 40 Depoluk Ekosistemdeki Rolü",
        "p1": "**`WORLD-OF-METARANG/{slug}`** (`{repo_id}`), **WORLD-OF-METARANG** uluslararası açık kaynak metaverse ekosisteminin **“{domain}”** katmanında **`{stack}`** yığınıyla çalışan resmî bileşenidir. Görevi: {summary}",
        "s2": "## 2. Teknik Kimlik ve Otomatik Denetim Metrikleri (`audit-engine`)",
        "th": "| Yönetişim Göstergesi | Doğrulanmış Değer |\n| :--- | :--- |",
        "k_repo": "Depo Kimliği",
        "k_dom": "Mimari Katman",
        "k_stk": "Teknoloji Yığını",
        "k_aud": "Denetim Sürümü",
        "k_scr": "10 Katmanlı Hazırlık Puanı",
        "k_loc": "Çok Dilli Kapsam",
        "s3": "## 3. Katkı Yönetişimi, 4 Kalite Kapısı ve Uluslararası `XP` Özgeçmişi",
        "p3": (
            "1. **Tek Görev Giriş Noktası (`task-hub`):** Yeni görevler [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) üzerinden açılır.\n"
            "2. **`DCO` İmzası ve 4 Kalite Kapısı:** Tüm PR'lar `ci-actions@v2` güvenlik ve spesifikasyon kapılarından geçerek uluslararası `XP` kazanır.\n"
            "3. **İngilizce Ana Belge:** Ayrıntılı komutlar için [`{root_rel}`]({root_link}) dosyasına bakın."
        ),
    },
    "ja": {
        "subtitle": "公式アーキテクチャ仕様・品質ゲート基準・オープンソース貢献ガイド",
        "s1": "## 1. リポジトリ概要と40リポジトリエコシステムにおける役割",
        "p1": "**`WORLD-OF-METARANG/{slug}`** (`{repo_id}`) は、国際オープンソースメタバース **WORLD-OF-METARANG** の **「{domain}」** ドメインを構成する公式コンポーネントであり、**`{stack}`** を採用しています。概要：{summary}",
        "s2": "## 2. 技術仕様および最新自動監査メトリクス (`audit-engine`)",
        "th": "| ガバナンス指標 | 検証済みステータス |\n| :--- | :--- |",
        "k_repo": "リポジトリID",
        "k_dom": "アーキテクチャ領域",
        "k_stk": "主要技術スタック",
        "k_aud": "最新監査バージョン",
        "k_scr": "10層レディネススコア",
        "k_loc": "多言語ドキュメント対応",
        "s3": "## 3. コントリビューション規約・4段階ゲート・国際エンジニア実績 (`XP`)",
        "p3": (
            "1. **一元化されたタスク管理 (`task-hub`)：** 新規タスクは [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) で登録されます。\n"
            "2. **`DCO` 署名と4段階ゲート：** すべてのPRは `ci-actions@v2` の4ゲートを通過後に国際 `XP` ポートフォリオへ記録されます。\n"
            "3. **英語版マスター文書：** 詳細なCLI手順は [`{root_rel}`]({root_link}) を参照してください。"
        ),
    },
}


def load_dynamic_locales(org_base: Path) -> list[dict]:
    loc_fp = org_base / "i18n-engine/registry/locales.json"
    if loc_fp.is_file():
        try:
            items = json.loads(loc_fp.read_text(encoding="utf-8")).get("locales", [])
            if items:
                return [x for x in items if x.get("code") == "en"] + [x for x in items if x.get("code") != "en"]
        except Exception:
            pass
    return FALLBACK_LOCALES


def build_language_switcher_bar(repo_slug: str, locales: list[dict], root_rel: str = "README.md") -> str:
    links = []
    for loc in locales:
        code = loc["code"]
        native = loc.get("nameNative") or loc.get("nameEn") or code
        target = root_rel if code == "en" else f"docs/i18n/README.{code}.md"
        links.append(f"[{native}](https://github.com/WORLD-OF-METARANG/{repo_slug}/blob/main/{target})")
    return " · ".join(links)


def build_audit_header_block(
    repo_slug: str,
    audit_version: str,
    locales: list[dict],
    stack: str = "Python, TypeScript, Go",
    domain: str = "Enterprise Metaverse Infrastructure",
    summary: str = "",
    root_rel: str = "README.md",
) -> str:
    switcher = build_language_switcher_bar(repo_slug, locales, root_rel=root_rel)
    ver_badge = "https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg"
    stab_badge = "https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg"
    flow_badge = "https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg"
    nl = "\n"
    geo_line = f"> **Architectural Role (`{domain}`):** {summary}{nl}" if summary else ""
    return (
        f"{HEADER_START}{nl}"
        f'<div itemscope itemtype="https://schema.org/SoftwareSourceCode">{nl}'
        f'  <meta itemprop="name" content="WORLD-OF-METARANG / {repo_slug}" />{nl}'
        f'  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/{repo_slug}" />{nl}'
        f'  <meta itemprop="programmingLanguage" content="{stack}" />{nl}'
        f'  <meta itemprop="version" content="{audit_version}" />{nl}'
        f'  <meta itemprop="inLanguage" content="en-US" />{nl}'
        f"</div>{nl}{nl}"
        f"![Audit Version]({ver_badge}) ![Org Repo Readiness]({stab_badge}) ![8 Operational Flows]({flow_badge}){nl}{nl}"
        f"**Official Languages ({len(locales)}/{len(locales)}):** {switcher}{nl}"
        f"{geo_line}"
        f"{HEADER_END}"
    )


def synchronize_repository_7lang_readmes(
    rdir: Path,
    repo_slug: str,
    repo_id: str,
    domain: str,
    stack: str,
    summary: str,
    audit_version: str,
    score_pct: int,
    locales: list[dict],
) -> list[str]:
    written_paths = []
    is_dot_github = (repo_slug == ".github" and (rdir / "profile/README.md").is_file())
    root_rel = "profile/README.md" if is_dot_github else "README.md"
    root_fp = rdir / root_rel

    existing = root_fp.read_text(encoding="utf-8", errors="replace") if root_fp.is_file() else ""
    # Strip any older header block idempotently while preserving 100% of existing body!
    if HEADER_START in existing and HEADER_END in existing:
        existing = re.sub(
            re.escape(HEADER_START) + r"[\s\S]*?" + re.escape(HEADER_END) + r"\s*",
            "",
            existing,
            count=1,
        )
    if len(existing.strip()) < 120:
        existing = (
            f"# WORLD-OF-METARANG / `{repo_slug}` (`{repo_id}`)\n\n"
            f"{summary}\n\n"
            f"- **Architectural Domain:** {domain}\n"
            f"- **Primary Technology Stack:** `{stack}`\n"
            f"- **Central Task Entry & XP Ledger:** [`WORLD-OF-METARANG/task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)\n"
            f"- **Continuous Observatory:** [`WORLD-OF-METARANG/audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) (`{audit_version}`)\n"
        )

    hdr_block = build_audit_header_block(
        repo_slug=repo_slug,
        audit_version=audit_version,
        locales=locales,
        stack=stack,
        domain=domain,
        summary=summary,
        root_rel=root_rel,
    )
    root_fp.parent.mkdir(parents=True, exist_ok=True)
    root_fp.write_text(hdr_block + "\n\n" + existing.lstrip(), encoding="utf-8", newline="\n")
    written_paths.append(root_rel)

    # Generate all non-English official locales under docs/i18n/README.<code >.md
    i18n_dir = rdir / "docs/i18n"
    i18n_dir.mkdir(parents=True, exist_ok=True)
    switcher = build_language_switcher_bar(repo_slug, locales, root_rel=root_rel)
    root_link = f"../../{root_rel}"

    for loc in locales:
        code = loc["code"]
        if code == "en":
            continue
        bcp47 = loc.get("bcp47") or code
        direction = loc.get("dir") or ("rtl" if code in ("fa", "ar") else "ltr")
        tpl = LOCALE_TEMPLATES.get(code) or LOCALE_TEMPLATES["fa"]

        loc_md = (
            f'<div dir="{direction}" lang="{bcp47}" itemscope itemtype="https://schema.org/SoftwareSourceCode">\n'
            f'  <meta itemprop="name" content="WORLD-OF-METARANG / {repo_slug}" />\n'
            f'  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/{repo_slug}" />\n'
            f'  <meta itemprop="programmingLanguage" content="{stack}" />\n'
            f'  <meta itemprop="version" content="{audit_version}" />\n'
            f'  <meta itemprop="inLanguage" content="{bcp47}" />\n\n'
            f"**🌐 Languages ({len(locales)}/{len(locales)}):** {switcher}\n\n"
            f"# `WORLD-OF-METARANG/{repo_slug}` — {tpl['subtitle']}\n\n"
            f"{tpl['s1']}\n\n"
            f"{tpl['p1'].format(slug=repo_slug, repo_id=repo_id, domain=domain, stack=stack, summary=summary)}\n\n"
            f"{tpl['s2']}\n\n"
            f"{tpl['th']}\n"
            f"| {tpl['k_repo']} | `WORLD-OF-METARANG/{repo_slug}` (`{repo_id}`) |\n"
            f"| {tpl['k_dom']} | `{domain}` |\n"
            f"| {tpl['k_stk']} | `{stack}` |\n"
            f"| {tpl['k_aud']} | `{audit_version}` ([`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine)) |\n"
            f"| {tpl['k_scr']} | **`{score_pct}%`** |\n"
            f"| {tpl['k_loc']} | **`{len(locales)}/{len(locales)}`** (`en, fa, ar, ru, zh, tr, ja`) |\n\n"
            f"{tpl['s3']}\n\n"
            f"{tpl['p3'].format(root_rel=root_rel, root_link=root_link)}\n\n"
            f"</div>\n"
        )
        out_fp = i18n_dir / f"README.{code}.md"
        out_fp.write_text(loc_md, encoding="utf-8", newline="\n")
        written_paths.append(f"docs/i18n/README.{code}.md")

    return written_paths
