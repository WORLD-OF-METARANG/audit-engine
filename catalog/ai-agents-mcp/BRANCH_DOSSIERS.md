# Technical Dossier Catalog — `ai-agents-mcp` (4 Repositories)

## `REPO-009` · `WORLD-OF-METARANG/code-graph`
- **Plane / Tier / Readiness:** `Edge-Worker` · `Tier-1-Mission-Critical` · **`81%`**
- **Directories:** `.github/, .metarang/, docs/, gateway/, indexer/`
- **Entrypoints & Contracts:** `gateway/wrangler.toml, gateway/src/index.ts, indexer/cmd/codegraph-indexer/main.go`
- **Env Keys:** `none`

## `REPO-011` · `WORLD-OF-METARANG/metarang-media`
- **Plane / Tier / Readiness:** `AI-Governance-Specs` · `Tier-2-Core-Domain` · **`86%`**
- **Directories:** `.github/, archives/, config/, docs/, scripts/, tests/`
- **Entrypoints & Contracts:** `declarative`
- **Env Keys:** `none`

## `REPO-038` · `WORLD-OF-METARANG/ai-mcp-server`
- **Plane / Tier / Readiness:** `Edge-Worker` · `Tier-1-Mission-Critical` · **`93%`**
- **Directories:** `.github/, docs/, scripts/, src/, tests/`
- **Entrypoints & Contracts:** `wrangler.toml, src/index.ts, src/prompts/index.ts, src/resources/index.ts, src/tools/index.ts`
- **Env Keys:** `ORGANIZATION, SERVICE_VERSION, TIME_TUNNEL_ISSUER, METARANG_WEB_URL, METARANG_API_URL, FAQHUB_URL, MAP_URL, MODEL3D_URL, PUBLIC_CACHE_TTL_SECONDS, PUBLIC_RATE_LIMIT_PER_MIN, DEV_RATE_LIMIT_PER_MIN`

## `REPO-039` · `WORLD-OF-METARANG/ai-npc-engine`
- **Plane / Tier / Readiness:** `Backend-Go-Laravel` · `Tier-2-Core-Domain` · **`77%`**
- **Directories:** `.github/, AgentAPI/, deploy/, docker/, docs/, LLM/, MetaRangNPC/, pipeline_core/, realtime_agent/, requirements/`
- **Entrypoints & Contracts:** `Dockerfile`
- **Env Keys:** `LIVEKIT_API_KEY, LIVEKIT_API_SECRET, LIVEKIT_AGENT_NAME, LIVEKIT_PUBLIC_URL, LIVEKIT_TOKEN_TTL_SECONDS, DJANGO_DEBUG, DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS, DJANGO_CSRF_TRUSTED_ORIGINS, CORS_ALLOW_ALL_ORIGINS, CORS_ALLOWED_ORIGINS, DJANGO_PORT`
