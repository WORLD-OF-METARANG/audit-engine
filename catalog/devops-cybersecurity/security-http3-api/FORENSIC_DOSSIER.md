# WORLD-OF-METARANG / `security-http3-api` (`REPO-025`) — Deep Bilingual Forensic Dossier

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Rollout Stage:** `stage1-devops` (`MR-README-00-INTEL-MESH`)  
> **Baseline Commit SHA:** `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` (`origin/main`)  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Governance Vaults:** `audit-engine` · `code-graph` · `repo-topology` · `executive-specs` · `metarang-media`

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/security-http3-api` (`REPO-025` / operational alias `REPO-019`, `AGPL-3.0-only`) is the Zero-Override HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS API Gateway specification, hardened Caddy reference configuration (`configs/Caddyfile.h3-strict`), declarative machine-readable policy (`policies/http3-zero-override-policy.json`), and automated Python compliance auditor (`scripts/validate_http3_security.py`, `87` LOC + `tests/test_http3_security_policy.py`, `3` pytest cases). It mandates pure QUIC/HTTP/3 (`h3` over `udp/443`), forbids public TCP/80 and TCP/443 downgrade listeners, pins TLS strictly to `tls1.3`, bans QUIC 0-RTT early data (`allow_0rtt false`), and requires dual-hop mTLS (`require_and_verify` at edge + upstream `tls_client_auth` & `tls_trusted_ca_certs` to `api-backend.internal`).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-025` (Operational alias `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `devops-cybersecurity` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `Edge-Worker` (`http3-quic-mtls-gateway`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`78%`** Audit Readiness Score | `audit-engine` catalog baseline |
| **Baseline Commit SHA (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · Global CODEOWNER `@hosseinqadiri` | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **19** tracked files (`3` `.pyc` binaries) · **183** source/workflow LOC (`226` total code LOC) | AST & git tree scan of `origin/main` |
| **Automated Test Suite** | **1** test file(s) (`43` LOC, **3** test cases) · `python3 scripts/validate_http3_security.py && PYTHONPATH=. pytest -v tests/` | Local verification run |
| **Extracted AST / Workflow Symbols** | **4** indexed symbols, workflows & composite actions | `code-graph/snapshots/repos/security-http3-api.symbols.json` |
| **Atomic-Lock Peers** | `ci-actions`, `core-microservices`, `sso-core` | Cross-repo dependency mesh |

---

### 2. Module-by-Module Source Anatomy & Exported Symbols

Every production source file, workflow YAML, composite action, and policy artifact on `origin/main` (`d2f0fbb3e6d3`) was parsed directly via Python AST and structural analysis:

| File Path | LOC | Kind | Primary Symbols / Exports |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 60 | `workflow` | `MetaRang Unified Governance & CI` |
| `configs/Caddyfile.h3-strict` | 36 | `config_or_script` | `Caddyfile.h3-strict` |
| `scripts/__init__.py` | 0 | `python` | — |
| `scripts/validate_http3_security.py` | 87 | `python` | `validate_policy_dict`, `validate_caddyfile_text`, `run_repository_audit` |

---

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

#### 3.1 Cross-Repository Topology & Blast-Radius Graph

```mermaid
flowchart LR
    subgraph Clients["Authenticated External API Clients"]
        CLI["Per-Client Leaf Cert (<=90d)\n+ OAuth 2.1 JWT (ES256/ES384/RS256)\n+ Idempotency-Key"]
    end

    subgraph Gateway["security-http3-api (Tier-0 · REPO-025)"]
        EDGE["Caddy HTTP/3 Strict Edge\nUDP/443 ONLY · ALPN h3\nTLS 1.3 · allow_0rtt false\nmode require_and_verify"]
        POL["policies/http3-zero-override-policy.json\n(schema 2.2.0 · zero_override=true)"]
        AUD["scripts/validate_http3_security.py\n+ pytest Suite (ci-actions@v2)"]
    end

    subgraph Internal["Private Backend Network"]
        BE["api-backend.internal (10.20.0.20:8443)\nUpstream mTLS (gateway-client.crt + backend-root-ca.crt)"]
        CORE["core-microservices & sso-core"]
    end

    CLI -->|"QUIC UDP/443 (No TCP 80/443)"| EDGE
    EDGE -->|"Hop-2 mTLS (SNI: api-backend.internal)"| BE
    BE --> CORE
    POL --> AUD
    EDGE -.->|"audited on every PR"| AUD
```

#### 3.2 Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Client as External Client (Dedicated Issuing CA)
    participant Edge as Caddy H3-Strict Gateway (UDP/443)
    participant Backend as api-backend.internal (8443)
    participant CI as ci-actions@v2 (validate_http3_security.py)

    Note over CI: Pre-Merge Zero-Override Policy Gate
    CI->>Edge: Assert h3-only, tls1.3, allow_0rtt=false, dual-hop mTLS
    Client->>Edge: QUIC Handshake (UDP/443, ALPN=h3, 0-RTT rejected)
    Edge->>Client: TLS 1.3 CertificateRequest (mode: require_and_verify)
    Client-->>Edge: Client Leaf Cert (<=90d) + OAuth2 JWT + Idempotency-Key
    Edge->>Edge: Verify client-trust-bundle.pem & inject HSTS / nosniff
    Edge->>Backend: Hop-2 mTLS (gateway-client.crt, SNI=api-backend.internal)
    Backend-->>Edge: Authenticated JSON API Response
    Edge-->>Client: HTTP/3 Encrypted Response
```

#### 3.3 Ground-Truth Contract & Configuration Verification Matrix

| Verified Contract Property | Ground-Truth Value |
| :--- | :--- |
| `policy_id` | `METARANG-HTTP3-ZERO-OVERRIDE` |
| `policy_schema_version` | `2.2.0` |
| `required_alpn` | `["h3"]` |
| `listen_protocol` | `udp/443` |
| `tls_pin` | `tls1.3..tls1.3` |
| `allow_0rtt_early_data` | `False` |
| `edge_mtls_mode` | `require_and_verify` |
| `max_leaf_validity_days` | `90` |
| `validator_gap` | `validate_policy_dict() does not validate token_requirements (require_oauth2_jwt, allowed_jwt_algs, require_idempotency_key_on_mutations) or per_client_dedicated_issuing_ca` |

---

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-H3-01** | **HIGH** | `scripts/validate_http3_security.py:7-34` | `validate_policy_dict()` never checks `token_requirements` (`require_oauth2_jwt`, `allowed_jwt_algs`, `require_idempotency_key_on_mutations`) or `mtls_requirements.per_client_dedicated_issuing_ca`, allowing weak JWT algorithms (`none`/`HS256`) to pass CI silently. |
| **SEC-H3-02** | **HIGH** | `scripts/validate_http3_security.py:37-57` | `validate_caddyfile_text()` runs raw regexes without stripping `#` comments (commented directives could satisfy checks), omits checks for `admin off`, `auto_https disable_redirects`, `bind udp/0.0.0.0`, `Strict-Transport-Security`, and `tls_server_name`, and allows `max_leaf_validity_days <= 0`. |
| **SEC-H3-03** | **MEDIUM** | `scripts/__pycache__/*.pyc & tests/__pycache__/*.pyc` | 3 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` because `.gitignore` is absent. |
| **SEC-H3-04** | **MEDIUM** | `requirements.txt & metarang.dna.json` | `requirements.txt` has unpinned bare `pytest`; `metarang.dna.json` contradicts `AGENTS.md` and `audit-engine` (`tier-2-domain-service` / `stateless_execution: false` vs `Tier-0-Constitutional` / `http3-quic-mtls-gateway`). |
| **SEC-H3-05** | **MEDIUM** | `configs/Caddyfile.h3-strict:29` | Hardcodes internal upstream IP `https://10.20.0.20:8443` and lacks CI `caddy validate` syntax verification and negative tests for `protocols h1 h2` and `max_leaf_validity_days > 90`. |

**Governance & Zero-Override Posture:** Every repository in `devops-cybersecurity` enforces LF line endings, `git commit -s` DCO sign-off, explicit secret passing (zero `secrets: inherit`), and zero inline SAST or secret-scanner bypass annotations. Actionable remediation tasks are tracked in `WORLD-OF-METARANG/task-hub`.

---

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

- **PERF-H3-01 (MEDIUM)** — `configs/Caddyfile.h3-strict`: Single hardcoded upstream `10.20.0.20:8443` lacks load-balancing pool, health checks, QUIC connection/stream limits, and rate-limiting middleware required for 100M+ concurrent citizens.
- **TEST-H3-01 (MEDIUM)** — `tests/test_http3_security_policy.py`: Only 3 pytest cases; missing negative tests for HTTP/1.1 or HTTP/2 downgrade, commented-out directives, expired/excessive leaf validity, JWT algorithm tampering, and missing upstream CA pinning.

---

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-H3-01-VALIDATOR-HARDEN` | `MR-INFRA-03-CI` | Validate `token_requirements` (forbid `none`/`HS256`, enforce `ES256`/`ES384`/`RS256` & idempotency), strip Caddyfile `#` comments before regex checks, enforce `admin off`, `bind udp/`, HSTS, `tls_server_name`, and `1 <= max_leaf_validity_days <= 90`. | Closes policy-bypass and comment-spoofing gaps in Zero-Override enforcement. |
| **P0** | `MR-H3-02-CLEAN-PYC-AND-PIN` | `MR-INFRA-08-AUDIT` | Add `.gitignore`, remove all 3 committed `.pyc` files from `main`, and pin `pytest==9.2.0` (with hashes) in `requirements.txt`. | Eliminates binary artifacts and unpinned test dependencies. |
| **P1** | `MR-H3-03-DNA-METADATA-SYNC` | `EP-02-DNA` | Align `metarang.dna.json` (`tier-1-core-runtime`, `edge`, `http3-quic-mtls-gateway`, `stateless_execution: true`) and `audit-engine/registry/repos-40.json` (`ci_profile: python`). | Restores 100% 4D taxonomy consistency across vaults. |
| **P1** | `MR-H3-04-CADDY-VALIDATE-CI` | `MR-INFRA-03-CI` | Add containerized `caddy validate --config configs/Caddyfile.h3-strict` and expand pytest negative-path coverage to >= 15 assertions. | Raises audit readiness from `78%` to `96%+`. |
| **P2** | `MR-H3-05-HYPERSCALE-UPSTREAM` | `MR-INFRA-08-AUDIT` | Parameterize upstream pool via env/DNS SRV with active mTLS health probes, UDP buffer tuning, and per-client-cert rate limiting. | Prepares gateway reference config for multi-node production traffic. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/security-http3-api`** (`REPO-025` / شناسه عملیاتی `REPO-019` با مجوز `GNU AGPL-3.0`) مرجع معماری دروازه API بدون استثنا (Zero-Override) بر بستر HTTP/3 + QUIC + TLS 1.3 + mTLS دومرحله‌ای است. این مخزن پیکربندی سخت‌سازی‌شده Caddy (`configs/Caddyfile.h3-strict`)، سیاست ماشین‌خوان (`policies/http3-zero-override-policy.json`) و ممیز خودکار پایتونی (`scripts/validate_http3_security.py` به همراه ۳ آزمون `pytest`) را نگهداری می‌کند و اجرای انحصاری `h3` روی `udp/443`، مسدودسازی کامل پورت‌های TCP/80 و TCP/443، قفل سخت روی `tls1.3`، ممنوعیت `allow_0rtt` و احراز هویت متقابل دومرحله‌ای (`require_and_verify` در لبه و `tls_client_auth` در بالادست) را اجباری می‌سازد.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و نام مخزن** | `REPO-025` (شناسه عملیاتی `REPO-019`) · `WORLD-OF-METARANG/security-http3-api` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `devops-cybersecurity` (عملیات توسعه و امنیت سایبری) | کاتالوگ ۴۰ مخزنی |
| **بُعد ۲ — صفحه اجرا (Plane)** | `Edge-Worker` (`http3-quic-mtls-gateway`) | کاتالوگ و `metarang.dna.json` |
| **بُعد ۳ — سطح بحرانیت (Tier)** | `Tier-0-Constitutional` | کاتالوگ ۴۰ مخزنی |
| **بُعد ۴ — نسخه بازرسی و آمادگی** | `AUDIT-v2026.12.19-R3` · امتیاز آمادگی **`78%`** | موتور بازرسی `audit-engine` |
| **هش کامیت پایه (`main`)** | `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29` | `git rev-parse origin/main` |
| **ابعاد کدبیس و تست** | **19** فایل (`183` خط کد/ورک‌فلو، `3` آزمون خودکار، `4` نماد استخراج‌شده) | اسکن مستقیم AST |
| **همتایان قفل اتمی** | `ci-actions`, `core-microservices`, `sso-core` | گراف وابستگی متارنگ |

---

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

تمام ماژول‌های عملیاتی و ورک‌فلوهای مخزن `security-http3-api` روی کامیت `d2f0fbb3e6d3` به صورت دقیق تحلیل و در خزانه `code-graph/snapshots/repos/security-http3-api.symbols.json` ثبت شده‌اند. نمودارهای معماری و توالی اجرایی `mermaid` در بخش اول عیناً منطبق بر مسیرهای واقعی کد منبع هستند و هرگونه تغییر ناسازگار در این مخزن مستقیماً همتایان قفل اتمی (`ci-actions`, `core-microservices`, `sso-core`) را تحت تأثیر قرار می‌دهد.

---

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

1. **SEC-H3-01 (HIGH)** — `scripts/validate_http3_security.py:7-34`: `validate_policy_dict()` never checks `token_requirements` (`require_oauth2_jwt`, `allowed_jwt_algs`, `require_idempotency_key_on_mutations`) or `mtls_requirements.per_client_dedicated_issuing_ca`, allowing weak JWT algorithms (`none`/`HS256`) to pass CI silently.
2. **SEC-H3-02 (HIGH)** — `scripts/validate_http3_security.py:37-57`: `validate_caddyfile_text()` runs raw regexes without stripping `#` comments (commented directives could satisfy checks), omits checks for `admin off`, `auto_https disable_redirects`, `bind udp/0.0.0.0`, `Strict-Transport-Security`, and `tls_server_name`, and allows `max_leaf_validity_days <= 0`.
3. **SEC-H3-03 (MEDIUM)** — `scripts/__pycache__/*.pyc & tests/__pycache__/*.pyc`: 3 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` because `.gitignore` is absent.
4. **SEC-H3-04 (MEDIUM)** — `requirements.txt & metarang.dna.json`: `requirements.txt` has unpinned bare `pytest`; `metarang.dna.json` contradicts `AGENTS.md` and `audit-engine` (`tier-2-domain-service` / `stateless_execution: false` vs `Tier-0-Constitutional` / `http3-quic-mtls-gateway`).
5. **SEC-H3-05 (MEDIUM)** — `configs/Caddyfile.h3-strict:29`: Hardcodes internal upstream IP `https://10.20.0.20:8443` and lacks CI `caddy validate` syntax verification and negative tests for `protocols h1 h2` and `max_leaf_validity_days > 90`.

---

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

- تمام نقاط ضعف کارایی، شکاف‌های پوشش آزمون (`3` آزمون فعلی در برابر سطح بحرانیت `Tier-0-Constitutional`) و ناهماهنگی‌های اسکیمای بین‌مخزنی در جدول نقشه راه زیر به تسک‌های قابل اندازه‌گیری در `WORLD-OF-METARANG/task-hub` تبدیل شده‌اند تا امتیاز آمادگی این مخزن به بالای `95%` ارتقا یابد و در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت گردد.

---

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی‌ها و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-H3-01-VALIDATOR-HARDEN` | `MR-INFRA-03-CI` | Validate `token_requirements` (forbid `none`/`HS256`, enforce `ES256`/`ES384`/`RS256` & idempotency), strip Caddyfile `#` comments before regex checks, enforce `admin off`, `bind udp/`, HSTS, `tls_server_name`, and `1 <= max_leaf_validity_days <= 90`. | Closes policy-bypass and comment-spoofing gaps in Zero-Override enforcement. |
| **P0** | `MR-H3-02-CLEAN-PYC-AND-PIN` | `MR-INFRA-08-AUDIT` | Add `.gitignore`, remove all 3 committed `.pyc` files from `main`, and pin `pytest==9.2.0` (with hashes) in `requirements.txt`. | Eliminates binary artifacts and unpinned test dependencies. |
| **P1** | `MR-H3-03-DNA-METADATA-SYNC` | `EP-02-DNA` | Align `metarang.dna.json` (`tier-1-core-runtime`, `edge`, `http3-quic-mtls-gateway`, `stateless_execution: true`) and `audit-engine/registry/repos-40.json` (`ci_profile: python`). | Restores 100% 4D taxonomy consistency across vaults. |
| **P1** | `MR-H3-04-CADDY-VALIDATE-CI` | `MR-INFRA-03-CI` | Add containerized `caddy validate --config configs/Caddyfile.h3-strict` and expand pytest negative-path coverage to >= 15 assertions. | Raises audit readiness from `78%` to `96%+`. |
| **P2** | `MR-H3-05-HYPERSCALE-UPSTREAM` | `MR-INFRA-08-AUDIT` | Parameterize upstream pool via env/DNS SRV with active mTLS health probes, UDP buffer tuning, and per-client-cert rate limiting. | Prepares gateway reference config for multi-node production traffic. |

</div>
