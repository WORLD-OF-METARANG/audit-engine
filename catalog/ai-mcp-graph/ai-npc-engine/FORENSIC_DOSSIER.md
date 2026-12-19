# WORLD-OF-METARANG / `ai-npc-engine` (`REPO-039`) — Deep Bilingual Forensic Dossier

> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Stage:** `stage3-ai-mcp` · **Science Branch:** `ai-mcp-graph`  
> **Baseline Commit SHA (`origin/main`):** `d65cf3925e49a8708623a0b87eb704a528ff9e1d`  
> **Auditor:** Principal Enterprise Architect & Chief Systems Auditor (`hosseinqadiri`, Citizen-ID `HM-2000001`)  
> **Schema Version:** `2.3.0` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## PART I — ENGLISH FORENSIC ARCHITECTURE & SYSTEMS AUDIT

### 1. Executive Identity & 4D Governance Taxonomy

`WORLD-OF-METARANG/ai-npc-engine` (`REPO-039`, `AGPL-3.0-only`) is the dual-architecture real-time conversational AI NPC voice-avatar backend (`Whisper STT -> Ollama/FAISS RAG LLM -> Coqui VITS TTS -> optional FreeVC/WavLM Voice Conversion`) serving **WORLD-OF-METARANG** 3D citizens. It pairs a modern LiveKit WebRTC control plane (`AgentAPI/` + `realtime_agent/worker.py` emitting `metarang.events.v1` + FastAPI `stt`/`llm` microservices) with legacy Django HTTP/WebSocket apps (`LLM/`, `STT/`, `TTS/`, `VC/`, `UnityWebSocketClient.cs`) across `298` tracked files (`16` committed `.pyc` binaries, `10,777` source/workflow LOC, `18` automated tests).

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-039` (alias `REPO-039`) · `WORLD-OF-METARANG/ai-npc-engine` | `audit-engine/catalog/index-40-repos.json` |
| **Science Branch** | `ai-mcp-graph` (`stage3-ai-mcp`) | Stage-3 Governance Scope |
| **Execution / Deployment Plane** | `Backend-Go-Laravel` · `docker-compose-gpu-microservices` | Direct source & deployment manifest audit |
| **Criticality Tier & Readiness** | `Tier-2-Core-Domain` · **`77%`** | `AUDIT-v2026.12.19-R3` |
| **Baseline Commit SHA (`main`)** | `d65cf3925e49a8708623a0b87eb704a528ff9e1d` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `package.json`, `.github/CODEOWNERS` |
| **Codebase Footprint** | `298` tracked files · `16` committed `.pyc` · `10777` source/workflow LOC (`11402` total code LOC) | Deterministic Git tree + AST scan |
| **Symbols & Tests** | `163` indexed AST/workflow symbols · `13` test file(s) (`18` test cases, `625` LOC) | `code-graph/snapshots/repos/ai-npc-engine.symbols.json` |
| **Atomic-Lock Peers** | `world-3d-client`, `world-3d-server`, `sso-core`, `shared-contracts`, `ai-mcp-server` | Cross-repo RPC, config & workflow inspection |

### 2. Module-by-Module Source Anatomy & Exported Symbols

| Module Path | Kind | LOC | Key Exported / Top-Level Symbols |
| :--- | :--- | :---: | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `60` | `MetaRang Unified Governance & CI` |
| `AgentAPI/__init__.py` | `python` | `1` | — |
| `AgentAPI/admin.py` | `python` | `12` | `AgentSessionAdmin` |
| `AgentAPI/apps.py` | `python` | `8` | `AgentApiConfig` |
| `AgentAPI/livekit.py` | `python` | `79` | `create_participant_token`, `provision_room_and_agent`, `delete_room` |
| `AgentAPI/models.py` | `python` | `36` | `AgentSession` |
| `AgentAPI/serializers.py` | `python` | `48` | `AgentSessionCreateSerializer`, `AgentSessionResponseSerializer`, `ErrorSerializer`, `HealthSerializer` |
| `AgentAPI/urls.py` | `python` | `22` | — |
| `AgentAPI/views.py` | `python` | `233` | `AgentSessionCreateView`, `AgentSessionDeleteView`, `LiveHealthView`, `ReadyHealthView`, `MetricsView` |
| `LLM/__init__.py` | `python` | `0` | — |
| `LLM/admin.py` | `python` | `3` | — |
| `LLM/apps.py` | `python` | `11` | — |
| `LLM/config.py` | `python` | `38` | — |
| `LLM/consumers.py` | `python` | `14` | `RAGChatConsumer` |
| `LLM/management/__init__.py` | `python` | `2` | — |
| `LLM/management/commands/__init__.py` | `python` | `2` | — |
| `LLM/management/commands/rebuild_vectorstore.py` | `python` | `34` | `Command` |
| `LLM/models.py` | `python` | `37` | `voice_sample_path`, `VoiceSample` |
| `LLM/rag_service.py` | `python` | `313` | `RAGService` |
| `LLM/rag_system.py` | `python` | `493` | `VectorStoreManager`, `MemoryManager`, `RSSUpdater`, `RAGSession` |
| `LLM/routing.py` | `python` | `8` | — |
| `LLM/rss_ingestor.py` | `python` | `214` | `RSSIngestResult`, `RSSIngestor` |
| `LLM/urls.py` | `python` | `18` | — |
| `LLM/utils.py` | `python` | `35` | `extract_text_from_file` |
| `LLM/views.py` | `python` | `669` | `get_user_id`, `get_user_memory_path`, `get_user_vector_store_path`, `resolve_vector_store_path`, `list_available_vector_stores`, `chat_page`, `rag_chat_api`, `tts_api` (+10 more) |
| `LLM/warmup.py` | `python` | `90` | `_default_vector_store_path`, `_warmup`, `_keepalive_loop`, `_start_keepalive_thread`, `schedule_rag_warmup` |
| `MetaRangNPC/__init__.py` | `python` | `4` | — |
| `MetaRangNPC/asgi.py` | `python` | `23` | — |
| `MetaRangNPC/celery.py` | `python` | `14` | `debug_task` |
| `MetaRangNPC/settings.py` | `python` | `170` | `env_bool`, `env_list` |
| `MetaRangNPC/urls.py` | `python` | `31` | — |
| `MetaRangNPC/wsgi.py` | `python` | `20` | — |
| `STT/__init__.py` | `python` | `0` | — |
| `STT/admin.py` | `python` | `15` | `Admin` |
| `STT/apps.py` | `python` | `6` | `SttConfig` |
| `STT/consumers.py` | `python` | `356` | `AudioTranscriptionConsumer` |
| `STT/forms.py` | `python` | `92` | `WhisperTrainingForm` |
| `STT/models.py` | `python` | `34` | `random_name`, `AudioRecording`, `FineTuningJob` |
| `STT/routing.py` | `python` | `6` | — |
| `STT/tasks.py` | `python` | `36` | `run_training_sequence` |
| *(+33 additional first-party Python/config modules)* | `python` | — | See `code-graph/snapshots/repos/ai-npc-engine.symbols.json` for complete AST symbol map |

### 3. Cross-Repository Architecture, Flows & Blast-Radius Verification

- **`livekit_event_topic`:** metarang.events.v1 (EVENT_VERSION=1: TranscriptionEvent, PipelineStateEvent, PipelineErrorEvent)
- **`session_api_endpoints`:** `["POST /api/v1/agent/sessions/", "DELETE /api/v1/agent/sessions/<uuid>/", "GET /api/v1/health/live/", "GET /api/v1/health/ready/", "GET /api/v1/metrics/", "GET /api/schema/", "GET /api/docs/"]`
- **`internal_service_endpoints`:** `["POST stt:5001/v1/transcriptions", "POST llm:5004/v1/chat/stream", "POST tts:5002/synthesize", "POST vc:5003/convert"]`
- **`legacy_endpoints_surface`:** 10 @csrf_exempt endpoints in LLM/views.py, 6 views in STT/views.py, 2 unauthenticated WebSockets (ws/audio-transcription/, ws/rag-chat/)
- **`shared_contracts_drift`:** Zero OpenAPI/AsyncAPI/Protobuf specs registered in WORLD-OF-METARANG/shared-contracts; UnityWebSocketClient.cs implements deprecated raw-PCM WS instead of LiveKit WebRTC
- **`governance_files_missing`:** `["metarang.dna.json", "AGENTS.md", "GEMINI.md"]`
- **`committed_artifacts_drift`:** 16 .pyc files, celerybeat-schedule (16KB), TTS/tts_serverlog (host path leak), 127 staticfiles/ files, concrete LIVEKIT_API_SECRET in .env.example:5

### 4. Security, Cryptography, Supply-Chain & CI Gate Audit

A total of **6** verified security, contract, and CI governance findings (**6** Critical/High) were confirmed against `origin/main` (`d65cf3925e49a8708623a0b87eb704a528ff9e1d`):

| Finding ID | Severity | Exact Location | Verified Forensic Evidence |
| :--- | :---: | :--- | :--- |
| `SEC-NPC-01` | **CRITICAL** | `LLM/views.py:134-168, LLM/rag_system.py:77, STT/views.py:105-119, VC/utils.py:23,57, VC/wavlm/WavLM.py:229` | Unauthenticated Remote Code Execution (RCE) via unsafe deserialization: `@csrf_exempt` `rag_chat_api` passes caller-controlled `vector_store_path` (no root containment) to `FAISS.load_local(..., allow_dangerous_deserialization=True)` (chainable with unauthenticated file uploads); `STT/views.py:105-119` passes arbitrary `model` paths to `whisper.load_model()`; `VC/` calls `torch.load` without `weights_only=True` and `eval(cfg.conv_feature_layers)` on EOL `pytorch:1.13.1`, while `requirements.txt:172` pins `torch==2.4.0` (CVE-2025-32434). |
| `SEC-NPC-02` | **CRITICAL** | `LLM/views.py:56,62,488-538, LLM/rag_system.py:53-54, STT/views.py:356-393` | Unauthenticated arbitrary directory deletion (`shutil.rmtree(vs_path)`) via `POST /api/vector-store/rebuild/` with untrusted `vector_store_path`/`dataset_path`, plus `user_id` path traversal across legacy `LLM/views.py` and `LLM/rss_ingestor.py:65` and `WhisperTrainingView` (`STT/views.py:356-393`). |
| `SEC-NPC-03` | **CRITICAL** | `MetaRangNPC/settings.py:23-26,64,152-155, AgentAPI/views.py:42-43,150-151, MetaRangNPC/asgi.py:21` | Zero authentication, authorization, CSRF, or rate limiting: `AgentSessionCreateView`/`DeleteView` hardcode `AllowAny` (unbounded LiveKit room/GPU minting + IDOR delete), 10 `LLM/views.py` APIs are `@csrf_exempt`, `DEBUG=True` and `CORS_ALLOW_ALL_ORIGINS=True` by default, bare WebSocket `URLRouter` lacks `AllowedHostsOriginValidator` (CSWSH), internal services & Redis lack auth/mTLS, and `.env.example:5` ships a concrete 64-hex `LIVEKIT_API_SECRET`. |
| `SEC-NPC-04` | **HIGH** | `LLM/views.py:295-408, LLM/rag_system.py:210,234,314-412, LLM/templates/rag_chat.html:959` | Unrestricted SSRF via `feedparser`/`trafilatura` (no private-IP/metadata/internal-Docker block), indirect prompt injection & persistent multi-turn memory poisoning via raw RSS chunks interpolated into `PromptTemplate`, and OWASP LLM05 Stored/DOM XSS via unsanitized `marked.parse()` assigned to `.innerHTML` (`rag_chat.html:959`, `voice_samples.html:366,412`). |
| `SEC-NPC-05` | **HIGH** | `LLM/models.py:13, STT/views.py:168-178,427-530, VC/utils.py:241` | Unrestricted upload extensions served under `/media/`, fixed `temp_optimized.wav` concurrent race condition, `Content-Disposition` header injection & ZIP path traversal + unbounded `num_samples` memory DoS in `create_sample_dataset`, `subprocess.getoutput` in `VC/utils.py:241`, and broken `process_uploaded_files` / unimported `traceback` (`LLM/views.py:454,480`). |
| `SEC-NPC-06` | **HIGH** | `.github/workflows/metarang-core.yml:16-20,37, .github/add-to-project.yml:15-17, git tree` | `ai-spec-gate` omits `security-gate` from `needs: [governance]`; orphaned `.github/add-to-project.yml` uses unpinned `actions/add-to-project@v1.0.2` targeting legacy `iranpsc`; 16 `.pyc` binaries, `celerybeat-schedule`, `TTS/tts_serverlog` (leaking host paths), and 127 `staticfiles/` files are committed to git; `metarang.dna.json`, `AGENTS.md`, and `GEMINI.md` are missing. |

### 5. Hyperscale Readiness (100M+ Ecosystem), Test Coverage Gaps & Technical Debt

| Finding ID | Severity | Exact Location | Verified Scalability / Debt Evidence |
| :--- | :---: | :--- | :--- |
| `PERF-NPC-01` | **HIGH** | `TTS/tts_server.py:63,170, VC/vc_server.py:103,267, STT/consumers.py:32,53-77` | Unbounded stdlib `ThreadingHTTPServer` threads serialized behind global `SYNTH_LOCK`/`INFER_LOCK` (no bounded queue or `429` shedding), plus legacy `AudioTranscriptionConsumer` loads a full Whisper model into VRAM per WebSocket connection (GPU OOM at ~5-10 clients). |
| `PERF-NPC-02` | **HIGH** | `MetaRangNPC/settings.py:88, LLM/rag_system.py:82-103,353, services/llm_server.py:106` | Single-host SQLite & local-disk FAISS/memories/media preclude horizontal scaling; `RAGSession` reloads and unpickles FAISS from disk on every turn; `services/llm_server.py:106` runs `rglob('index.faiss')` per request; `append_documents` lacks `FileLock`. |
| `DEBT-NPC-01` | **MEDIUM** | `realtime_agent/audio.py:26-113, worker.py:423-425, UnityWebSocketClient.cs, tests/` | Energy-only VAD drops barge-in audio and uses un-filtered `np.interp` resampling; `UnityWebSocketClient.cs` calls Unity APIs off main thread and uses removed `WWW`; 202-package bloated `requirements.txt` + 3-way OTel drift; `LLM/tests.py` and `STT/tests.py` are empty stubs. |

#### Mandatory Local Verification Commands
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
PYTHONDONTWRITEBYTECODE=1 python3 manage.py test AgentAPI --settings=tests.django_settings
```

### 6. Prioritized Engineering Evolution Roadmap (`WORLD-OF-METARANG/task-hub`)

| Task UID | Priority | Initiative | Acceptance Criteria & Scope |
| :--- | :---: | :--- | :--- |
| `MR-NPC-01` | **P0** | Decommission/Harden Legacy `LLM/` & `STT/` RCE, `rmtree`, SSRF & XSS | Eliminate arbitrary `vector_store_path`/`dataset_path`/`model` inputs, enforce root-containment + SHA-256 user isolation, block private/metadata IPs in RSS/URL fetchers, validate audio MIME/extensions, fix `temp_optimized.wav`/ZIP/header injection, and sanitize HTML with DOMPurify. |
| `MR-NPC-02` | **P0** | Enforce `sso-core` Auth, Rate Limiting, Origin Validation & Secrets Hygiene | Replace `AllowAny` on `AgentAPI` with JWT auth + ownership checks + DRF throttling, default `DEBUG=False`/`CORS_ALLOW_ALL_ORIGINS=False`, add `AllowedHostsOriginValidator` to ASGI, restrict `/api/v1/metrics/` & `/api/docs/` in Nginx, enable Redis ACLs + internal mTLS, allowlist Ollama models, and scrub `.env.example`. |
| `MR-NPC-03` | **P1** | Upgrade PyTorch (`>=2.6.0`), Fix `torch.load`/`eval` & Purge Committed Artifacts | Resolve CVE-2025-32434 across all requirements, retire EOL `pytorch:1.13.1` in `VC/`, pass `weights_only=True`, replace `eval()` in `WavLM.py:229`, remove `subprocess.getoutput`, split web vs GPU requirements, align OTel versions, and `git rm` all 16 `.pyc` files, `celerybeat-schedule`, `TTS/tts_serverlog`, and `staticfiles/`. |
| `MR-NPC-04` | **P1** | Prompt-Injection Guardrails & Multi-Turn Memory Isolation | Separate system/user/context messages via `ChatOllama`, bound & sanitize ingested RSS chunks, validate outputs before TTS/UI delivery, and add TTL/sanitized session memory. |
| `MR-NPC-05` | **P1** | CI Compliance, Governance Files, Shared Contracts & Test Suite >=80% | Fix `metarang-core.yml:37` (`needs: [governance, security-gate]`), remove/pin `.github/add-to-project.yml`, add `metarang.dna.json`/`AGENTS.md`/`GEMINI.md`, export OpenAPI+AsyncAPI to `shared-contracts`, replace `UnityWebSocketClient.cs` with LiveKit SDK client, and expand unit/security tests. |
| `MR-NPC-06` | **P2** | Hyperscale Stateless Persistence, GPU Backpressure & Barge-In Audio | Migrate SQLite->PostgreSQL, media->S3/MinIO, FAISS->Qdrant/pgvector, move TTS/VC to bounded-queue FastAPI with `429` shedding, enable CUDA FP16 Whisper, Silero VAD + barge-in, and polyphase resampling. |

---

<div dir="rtl" lang="fa-IR">

## بخش دوم — پرونده کالبدشکافی فنی و معماری سازمانی (نسخه کامل فارسی)

### ۱. هویت اجرایی و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)

مخزن **`WORLD-OF-METARANG/ai-npc-engine`** (`REPO-039` با مجوز `AGPL-3.0-only`) بک‌اند مکالمه صوتی بلادرنگ آواتارهای هوش مصنوعی (`Whisper STT -> Ollama/FAISS RAG -> Coqui VITS TTS -> تبدیل صدای FreeVC/WavLM`) برای دنیای سه‌بعدی **متاورس رنگ (متارنگ)** است. این مخزن یک صفحه کنترل مدرن LiveKit WebRTC (`AgentAPI/` + `realtime_agent/worker.py` با رویدادهای `metarang.events.v1` و میکروسرویس‌های FastAPI) را در کنار اپلیکیشن‌های موروثی Django HTTP/WebSocket (`LLM/`, `STT/`, `TTS/`, `VC/`, `UnityWebSocketClient.cs`) در `۲۹۸` فایل (`۱۶` فایل باینری `.pyc` کامیت‌شده، `۱۰٬۷۷۷` خط کد و `۱۸` تست خودکار) ترکیب می‌کند.

- **شناسه مخزن و شاخه علمی:** `REPO-039` · `ai-mcp-graph` · سطح بحرانیت `Tier-2-Core-Domain` · امتیاز آمادگی **`77%`**
- **هش کامیت پایه (`origin/main`):** `d65cf3925e49a8708623a0b87eb704a528ff9e1d`
- **ابعاد کدبیس:** `298` فایل ثبت‌شده (`16` فایل `.pyc` کامیت‌شده)، `10777` خط کد منبع و ورک‌فلو (`11402` خط کل کد)، `163` نماد نمایه‌شده و `18` آزمون خودکار در `13` فایل تست.

### ۲. کالبدشکافی ماژول‌ها، قراردادها و شعاع انفجار

همتایان قفل اتمی این مخزن شامل `world-3d-client`, `world-3d-server`, `sso-core`, `shared-contracts`, `ai-mcp-server` هستند. تمامی قراردادهای RPC، اسکیماهای D1/JSON-LD/LiveKit و فایل‌های ورک‌فلو با اسنپ‌شات `code-graph/snapshots/repos/ai-npc-engine.symbols.json` و `technical-analysis.json` (`schema_version: 2.3.0`) تطبیق داده شده‌اند.

### ۳. یافته‌های ممیزی امنیت، رمزنگاری و زنجیره تأمین

- **`SEC-NPC-01` (CRITICAL) — `LLM/views.py:134-168, LLM/rag_system.py:77, STT/views.py:105-119, VC/utils.py:23,57, VC/wavlm/WavLM.py:229`:** Unauthenticated Remote Code Execution (RCE) via unsafe deserialization: `@csrf_exempt` `rag_chat_api` passes caller-controlled `vector_store_path` (no root containment) to `FAISS.load_local(..., allow_dangerous_deserialization=True)` (chainable with unauthenticated file uploads); `STT/views.py:105-119` passes arbitrary `model` paths to `whisper.load_model()`; `VC/` calls `torch.load` without `weights_only=True` and `eval(cfg.conv_feature_layers)` on EOL `pytorch:1.13.1`, while `requirements.txt:172` pins `torch==2.4.0` (CVE-2025-32434).
- **`SEC-NPC-02` (CRITICAL) — `LLM/views.py:56,62,488-538, LLM/rag_system.py:53-54, STT/views.py:356-393`:** Unauthenticated arbitrary directory deletion (`shutil.rmtree(vs_path)`) via `POST /api/vector-store/rebuild/` with untrusted `vector_store_path`/`dataset_path`, plus `user_id` path traversal across legacy `LLM/views.py` and `LLM/rss_ingestor.py:65` and `WhisperTrainingView` (`STT/views.py:356-393`).
- **`SEC-NPC-03` (CRITICAL) — `MetaRangNPC/settings.py:23-26,64,152-155, AgentAPI/views.py:42-43,150-151, MetaRangNPC/asgi.py:21`:** Zero authentication, authorization, CSRF, or rate limiting: `AgentSessionCreateView`/`DeleteView` hardcode `AllowAny` (unbounded LiveKit room/GPU minting + IDOR delete), 10 `LLM/views.py` APIs are `@csrf_exempt`, `DEBUG=True` and `CORS_ALLOW_ALL_ORIGINS=True` by default, bare WebSocket `URLRouter` lacks `AllowedHostsOriginValidator` (CSWSH), internal services & Redis lack auth/mTLS, and `.env.example:5` ships a concrete 64-hex `LIVEKIT_API_SECRET`.
- **`SEC-NPC-04` (HIGH) — `LLM/views.py:295-408, LLM/rag_system.py:210,234,314-412, LLM/templates/rag_chat.html:959`:** Unrestricted SSRF via `feedparser`/`trafilatura` (no private-IP/metadata/internal-Docker block), indirect prompt injection & persistent multi-turn memory poisoning via raw RSS chunks interpolated into `PromptTemplate`, and OWASP LLM05 Stored/DOM XSS via unsanitized `marked.parse()` assigned to `.innerHTML` (`rag_chat.html:959`, `voice_samples.html:366,412`).
- **`SEC-NPC-05` (HIGH) — `LLM/models.py:13, STT/views.py:168-178,427-530, VC/utils.py:241`:** Unrestricted upload extensions served under `/media/`, fixed `temp_optimized.wav` concurrent race condition, `Content-Disposition` header injection & ZIP path traversal + unbounded `num_samples` memory DoS in `create_sample_dataset`, `subprocess.getoutput` in `VC/utils.py:241`, and broken `process_uploaded_files` / unimported `traceback` (`LLM/views.py:454,480`).
- **`SEC-NPC-06` (HIGH) — `.github/workflows/metarang-core.yml:16-20,37, .github/add-to-project.yml:15-17, git tree`:** `ai-spec-gate` omits `security-gate` from `needs: [governance]`; orphaned `.github/add-to-project.yml` uses unpinned `actions/add-to-project@v1.0.2` targeting legacy `iranpsc`; 16 `.pyc` binaries, `celerybeat-schedule`, `TTS/tts_serverlog` (leaking host paths), and 127 `staticfiles/` files are committed to git; `metarang.dna.json`, `AGENTS.md`, and `GEMINI.md` are missing.

### ۴. ارزیابی کارایی فرامقیاس، شکاف پوشش تست و بدهی فنی

برای دستیابی به مقیاس **بیش از ۱۰۰ میلیون شهروند هم‌زمان** در متاورس رنگ (متارنگ)، رفع گلوگاه‌های ذخیره‌سازی محلی/محدودیت نرخ غیرتوزیع‌شده، تکمیل تست‌های منفی امنیتی و قراردادهای بین‌مخزنی و اصلاح تخطی‌های صف‌بندی متوالی هوش مصنوعی در `ci-actions@v2` الزامی است.

### ۵. نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `WORLD-OF-METARANG/task-hub`

- **اولویت P0 (`MR-NPC-01` — Decommission/Harden Legacy `LLM/` & `STT/` RCE, `rmtree`, SSRF & XSS):** Eliminate arbitrary `vector_store_path`/`dataset_path`/`model` inputs, enforce root-containment + SHA-256 user isolation, block private/metadata IPs in RSS/URL fetchers, validate audio MIME/extensions, fix `temp_optimized.wav`/ZIP/header injection, and sanitize HTML with DOMPurify.
- **اولویت P0 (`MR-NPC-02` — Enforce `sso-core` Auth, Rate Limiting, Origin Validation & Secrets Hygiene):** Replace `AllowAny` on `AgentAPI` with JWT auth + ownership checks + DRF throttling, default `DEBUG=False`/`CORS_ALLOW_ALL_ORIGINS=False`, add `AllowedHostsOriginValidator` to ASGI, restrict `/api/v1/metrics/` & `/api/docs/` in Nginx, enable Redis ACLs + internal mTLS, allowlist Ollama models, and scrub `.env.example`.
- **اولویت P1 (`MR-NPC-03` — Upgrade PyTorch (`>=2.6.0`), Fix `torch.load`/`eval` & Purge Committed Artifacts):** Resolve CVE-2025-32434 across all requirements, retire EOL `pytorch:1.13.1` in `VC/`, pass `weights_only=True`, replace `eval()` in `WavLM.py:229`, remove `subprocess.getoutput`, split web vs GPU requirements, align OTel versions, and `git rm` all 16 `.pyc` files, `celerybeat-schedule`, `TTS/tts_serverlog`, and `staticfiles/`.
- **اولویت P1 (`MR-NPC-04` — Prompt-Injection Guardrails & Multi-Turn Memory Isolation):** Separate system/user/context messages via `ChatOllama`, bound & sanitize ingested RSS chunks, validate outputs before TTS/UI delivery, and add TTL/sanitized session memory.
- **اولویت P1 (`MR-NPC-05` — CI Compliance, Governance Files, Shared Contracts & Test Suite >=80%):** Fix `metarang-core.yml:37` (`needs: [governance, security-gate]`), remove/pin `.github/add-to-project.yml`, add `metarang.dna.json`/`AGENTS.md`/`GEMINI.md`, export OpenAPI+AsyncAPI to `shared-contracts`, replace `UnityWebSocketClient.cs` with LiveKit SDK client, and expand unit/security tests.
- **اولویت P2 (`MR-NPC-06` — Hyperscale Stateless Persistence, GPU Backpressure & Barge-In Audio):** Migrate SQLite->PostgreSQL, media->S3/MinIO, FAISS->Qdrant/pgvector, move TTS/VC to bounded-queue FastAPI with `429` shedding, enable CUDA FP16 Whisper, Silero VAD + barge-in, and polyphase resampling.

</div>
