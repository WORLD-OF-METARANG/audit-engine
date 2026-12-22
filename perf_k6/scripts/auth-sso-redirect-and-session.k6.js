/**
 * WORLD-OF-METARANG — Stage Auth, SSO Redirect & Session k6 Audit Suite (AUD-05 / GOV-STAGE-11)
 *
 * Verifies Dokploy staging runtime auth & session contracts before main promotion:
 *   1. Same-origin deep-link OAuth redirect_to / back_url acceptance (no AUTH-REDIRECT-EXACT 403s)
 *   2. Untrusted cross-origin redirect_to rejection (no open redirect)
 *   3. Auth/session cookie root `Path=/` enforcement (AUTH-COOKIE-PATH)
 *   4. Case-insensitive Citizen-ID (`hm-2000001` vs `HM-2000001`) parity (AUTH-CITIZEN-ID-CASE)
 *   5. Zero unexpected HTTP 403 and zero HTTP 5xx responses
 *
 * Emits `<!-- METARANG-STAGE-K6-EVIDENCE {...} -->` consumed by `AUD-05`.
 */

import http from "k6/http";
import { check, sleep } from "k6";
import { Counter, Rate } from "k6/metrics";

const cfg = JSON.parse(open("../configs/stage-auth-thresholds.json"));

export const unexpected403 = new Counter("unexpected_403");
export const unexpected5xx = new Counter("unexpected_5xx");
export const redirectAllowlistOk = new Rate("redirect_allowlist_ok");
export const cookiePathRootOk = new Rate("cookie_path_root_ok");
export const citizenIdCaseOk = new Rate("citizen_id_case_ok");

export const options = {
  scenarios: cfg.scenarios,
  thresholds: cfg.thresholds,
};

const STAGE_BASE_URL = (__ENV.STAGE_BASE_URL || "https://stage-api.metarang.com").replace(/\/+$/, "");
const FRONTEND_ORIGIN = (__ENV.STAGE_FRONTEND_ORIGIN || "https://stage.metarang.com").replace(/\/+$/, "");
const AUTH_BEARER_TOKEN = __ENV.STAGE_AUTH_BEARER_TOKEN || "";
const TARGET_REPO = __ENV.TARGET_REPO || "unknown";
const STAGING_SHA = __ENV.STAGING_SHA || "unknown";
const STAGE_CI_PASSED = String(__ENV.STAGE_CI_PASSED || "false").toLowerCase() === "true";
const WORKFLOW_RUN_ID = __ENV.WORKFLOW_RUN_ID ? (Number(__ENV.WORKFLOW_RUN_ID) || String(__ENV.WORKFLOW_RUN_ID)) : null;
const WORKFLOW_REPOSITORY = __ENV.WORKFLOW_REPOSITORY || "WORLD-OF-METARANG/audit-engine";
const OUTPUT_DIR = (__ENV.K6_OUTPUT_DIR || ".").replace(/\/+$/, "");

function recordUnexpectedStatus(res, allowedStatuses) {
  if (res.status >= 500) {
    unexpected5xx.add(1);
  }
  if (res.status === 403 && !allowedStatuses.includes(403)) {
    unexpected403.add(1);
  }
}

export default function () {
  // 1. Same-origin deep-link redirect_to & back_url MUST NOT trigger 403 / AUTH-REDIRECT-EXACT
  const deepLink = encodeURIComponent(`${FRONTEND_ORIGIN}/fa/citizen/hm-2000001?tab=profile`);
  const redirectRes = http.get(
    `${STAGE_BASE_URL}/api/auth/redirect?redirect_to=${deepLink}&back_url=${deepLink}`,
    { redirects: 0, tags: { probe: "same_origin_redirect" } }
  );
  recordUnexpectedStatus(redirectRes, [200, 301, 302, 303, 307, 308]);
  const sameOriginPass = check(redirectRes, {
    "same-origin deep-link redirect avoids 403/5xx": (r) => r.status !== 403 && r.status < 500,
  });

  // 2. Untrusted cross-origin redirect_to MUST be rejected (never redirect to evil origin)
  const evilLink = encodeURIComponent("https://evil.example.invalid/phish");
  const evilRes = http.get(
    `${STAGE_BASE_URL}/api/auth/redirect?redirect_to=${evilLink}`,
    { redirects: 0, tags: { probe: "evil_origin_redirect" } }
  );
  recordUnexpectedStatus(evilRes, [400, 401, 403, 422]);
  const loc = String(evilRes.headers["Location"] || evilRes.headers["location"] || "");
  const evilBlocked = check(evilRes, {
    "evil cross-origin redirect blocked": (r) => r.status >= 400 && r.status < 500 && !loc.includes("evil.example.invalid"),
  });
  redirectAllowlistOk.add(sameOriginPass && evilBlocked);

  // 3. Session & Auth Cookie Path check
  const authHeaders = AUTH_BEARER_TOKEN
    ? { Authorization: `Bearer ${AUTH_BEARER_TOKEN}`, Accept: "application/json" }
    : { Accept: "application/json" };
  const sessionRes = http.get(`${STAGE_BASE_URL}/api/auth/me`, {
    headers: authHeaders,
    redirects: 0,
    tags: { probe: "session_me" },
  });
  recordUnexpectedStatus(sessionRes, AUTH_BEARER_TOKEN ? [200] : [200, 401]);
  const setCookieHeader = String(sessionRes.headers["Set-Cookie"] || sessionRes.headers["set-cookie"] || "");
  const cookieOk = !setCookieHeader || /path\s*=\s*\//i.test(setCookieHeader);
  cookiePathRootOk.add(cookieOk);

  // 4. Case-insensitive Citizen-ID parity check (hm-2000001 vs HM-2000001)
  const lowerRes = http.get(`${STAGE_BASE_URL}/api/citizens/hm-2000001`, {
    headers: authHeaders,
    tags: { probe: "citizen_id_lower" },
  });
  const upperRes = http.get(`${STAGE_BASE_URL}/api/citizens/HM-2000001`, {
    headers: authHeaders,
    tags: { probe: "citizen_id_upper" },
  });
  recordUnexpectedStatus(lowerRes, [200, 401, 404]);
  recordUnexpectedStatus(upperRes, [200, 401, 404]);
  const caseParity = lowerRes.status === upperRes.status && lowerRes.status < 500 && upperRes.status < 500;
  citizenIdCaseOk.add(caseParity);

  sleep(0.2);
}

export function handleSummary(data) {
  const metrics = data.metrics || {};
  const count403 = Number(metrics.unexpected_403?.values?.count || 0);
  const count5xx = Number(metrics.unexpected_5xx?.values?.count || 0);
  const p95Ms = Number((metrics.http_req_duration?.values?.["p(95)"] || 0).toFixed(2));

  let allThresholdsPassed = true;
  for (const metric of Object.values(metrics)) {
    if (metric && metric.thresholds) {
      for (const th of Object.values(metric.thresholds)) {
        if (th && th.ok === false) {
          allThresholdsPassed = false;
        }
      }
    }
  }
  if (count403 > 0 || count5xx > 0) {
    allThresholdsPassed = false;
  }

  const evidence = {
    schema_version: "1.1.0",
    suite: cfg.suite,
    repo: TARGET_REPO,
    repository: WORKFLOW_REPOSITORY,
    workflow_run_id: WORKFLOW_RUN_ID,
    staging_sha: STAGING_SHA,
    stage_ci_passed: STAGE_CI_PASSED,
    thresholds_passed: allThresholdsPassed,
    unexpected_403: count403,
    unexpected_5xx: count5xx,
    p95_ms: p95Ms,
    timestamp_utc: new Date().toISOString(),
  };

  const markerLine = `<!-- METARANG-STAGE-K6-EVIDENCE ${JSON.stringify(evidence)} -->`;
  const jsonPath = `${OUTPUT_DIR}/k6-stage-evidence.json`;
  const mdPath = `${OUTPUT_DIR}/k6-stage-evidence.md`;
  return {
    [jsonPath]: JSON.stringify(evidence, null, 2) + "\n",
    [mdPath]: `${markerLine}\n\n### Grafana k6 Stage Auth Audit (\`AUD-05\`)\n- **Repo:** \`${TARGET_REPO}\` (\`${STAGING_SHA}\`) · **Workflow:** \`${WORKFLOW_REPOSITORY}\` (Run \`${WORKFLOW_RUN_ID}\`)\n- **Stage CI Passed:** \`${STAGE_CI_PASSED}\` · **Thresholds Passed:** \`${allThresholdsPassed}\` · **Unexpected 403:** \`${count403}\` · **Unexpected 5xx:** \`${count5xx}\` · **p95:** \`${p95Ms}ms\`\n`,
    stdout: `${markerLine}\n`,
  };
}
