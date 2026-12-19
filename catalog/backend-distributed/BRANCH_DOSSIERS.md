# Technical Dossier Catalog — `backend-distributed` (4 Repositories)

## `REPO-019` · `WORLD-OF-METARANG/core-microservices`
- **Plane / Tier / Readiness:** `Backend-Go-Laravel` · `Tier-0-Constitutional` · **`95%`**
- **Directories:** `.github/, .gopls/, docs/, k8s/, kong/, monitoring/, openapi/, scripts/, services/, shared/`
- **Entrypoints & Contracts:** `go.work, scripts/docker/migrate/Dockerfile, scripts/docker/openapi/Dockerfile, scripts/gen-openapi/main.go, services/auth-service/Dockerfile, services/auth-service/cmd/server/main.go, services/buildings-service/Dockerfile, services/buildings-service/cmd/server/main.go, services/calendar-service/Dockerfile, services/calendar-service/cmd/server/main.go`
- **Env Keys:** `none`

## `REPO-020` · `WORLD-OF-METARANG/sso-core`
- **Plane / Tier / Readiness:** `Backend-Go-Laravel` · `Tier-0-Constitutional` · **`83%`**
- **Directories:** `.github/, cmd/, deploy/, docs/, internal/, scripts/`
- **Entrypoints & Contracts:** `Dockerfile, cmd/api/main.go, cmd/import/main.go, cmd/manage/main.go, cmd/migrate/main.go, cmd/seed-local/main.go, cmd/testdb/main.go, cmd/worker/main.go, internal/infrastructure/mysql/schema.sql, internal/infrastructure/mysql/migrations/001_schema.sql`
- **Env Keys:** `APP_ENV, HTTP_ADDR, TRUSTED_PROXY_CIDRS, PUBLIC_URL, ALLOW_INSECURE_HTTP, MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT, MYSQL_DATABASE, MAIL_DIRECTORY, REDIS_ADDR`

## `REPO-022` · `WORLD-OF-METARANG/shop-3d-api`
- **Plane / Tier / Readiness:** `Backend-Go-Laravel` · `Tier-2-Core-Domain` · **`89%`**
- **Directories:** `.github/, app/, bootstrap/, config/, database/, docker/, lang/, public/, resources/, routes/`
- **Entrypoints & Contracts:** `artisan, composer.json, Dockerfile, openapi.yaml`
- **Env Keys:** `APP_NAME, APP_ENV, APP_KEY, APP_DEBUG, APP_URL, LOG_CHANNEL, LOG_DEPRECATIONS_CHANNEL, LOG_LEVEL, DB_CONNECTION, DB_HOST, DB_PORT, DB_DATABASE`

## `REPO-023` · `WORLD-OF-METARANG/faqhub-api`
- **Plane / Tier / Readiness:** `Backend-Go-Laravel` · `Tier-3-Experience-Edge` · **`89%`**
- **Directories:** `.github/, app/, bootstrap/, config/, database/, docker/, lang/, public/, resources/, routes/`
- **Entrypoints & Contracts:** `artisan, composer.json, Dockerfile`
- **Env Keys:** `APP_NAME, APP_ENV, APP_KEY, APP_DEBUG, APP_URL, FQHUB_FRONTEND_URL, APP_LOCALE, APP_FALLBACK_LOCALE, APP_FAKER_LOCALE, APP_MAINTENANCE_DRIVER, PHP_CLI_SERVER_WORKERS, BCRYPT_ROUNDS`
