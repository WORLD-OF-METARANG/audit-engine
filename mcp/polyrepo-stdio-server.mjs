#!/usr/bin/env node
/**
 * WORLD-OF-METARANG — Local & CI Polyrepo Intelligence MCP Server (JSON-RPC 2.0 over STDIO)
 * Feeds verified Ground-Truth Evidence Packs from audit-engine, code-graph, repo-topology,
 * shared-contracts, blockchain-abi, shared-sdk, core-algorithms, i18n-engine, and task-hub to Gemini CLI.
 */
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ORG_BASE = process.env.METARANG_ORG_BASE || path.resolve(__dirname, "..", "..");
const CACHE_FP = path.join(ORG_BASE, ".metarang-intel-cache", "org-40-evidence-packs.json");
const AUDIT_CATALOG_FP = path.join(ORG_BASE, "audit-engine", "catalog", "index-40-repos.json");
const LOCALES_FP = path.join(ORG_BASE, "i18n-engine", "registry", "locales.json");

function loadCatalog() {
  if (fs.existsSync(CACHE_FP)) return JSON.parse(fs.readFileSync(CACHE_FP, "utf8"));
  if (fs.existsSync(AUDIT_CATALOG_FP)) return JSON.parse(fs.readFileSync(AUDIT_CATALOG_FP, "utf8"));
  return { repositories: {} };
}

const CANONICAL_GLOSSARY = {
  "WORLD-OF-METARANG": { fa: "متاورس رنگ (متارنگ)", ar: "عالم متارنغ (ميتافيرس الألوان)", ru: "Метавселенная Метаранг", zh: "Metarang 国际开源元宇宙", tr: "Metarang Açık Kaynak Metaverse", ja: "Metarang オープンソースメタバース" },
  "Time-Tunnel SSO": { fa: "احراز هویت یکپارچه تونل زمان (SSO)", ar: "بوابة الدخول الموحد نفق الزمن (SSO)", ru: "Единый вход «Туннель времени» (SSO)", zh: "时间隧道统一身份认证 (Time-Tunnel SSO)", tr: "Zaman Tüneli Tekli Oturum Açma (SSO)", ja: "タイムトンネル統合認証 (Time-Tunnel SSO)" },
  "XP Equity Ledger": { fa: "دفترکل منصفانه امتیاز XP و رزومه بین‌المللی", ar: "سجل نقاط الخبرة XP والسيرة الدولية", ru: "Реестр опыта XP и международного резюме", zh: "XP 贡献积分账本与国际工程履历", tr: "XP Katkı Defteri ve Uluslararası Özgeçmiş", ja: "XP貢献台帳および国際エンジニア実績" },
  "Zero-Override CI Gates": { fa: "دروازه‌های چهارگانه بدون استثنای ci-actions@v2", ar: "بوابات الجودة والأمان الأربع ci-actions@v2", ru: "Четыре обязательных шлюза ci-actions@v2", zh: "ci-actions@v2 四重零妥协质量门禁", tr: "ci-actions@v2 Dörtlü Zorunlu Kalite Kapısı", ja: "ci-actions@v2 4段階ゼロオーバーライド品質ゲート" }
};

export const TOOLS = [
  {
    name: "get_repo_evidence_pack",
    description: "Returns the complete ground-truth architectural, AST, scripts, contracts, env keys, and audit readiness evidence pack for one WORLD-OF-METARANG repository.",
    inputSchema: { type: "object", properties: { repo_slug: { type: "string" } }, required: ["repo_slug"] }
  },
  {
    name: "list_org_40_taxonomy",
    description: "Lists all 40 WORLD-OF-METARANG repositories classified across the 8 science branches and 4 metadata dimensions.",
    inputSchema: { type: "object", properties: {} }
  },
  {
    name: "get_i18n_glossary",
    description: "Returns the active 7+N official locales from i18n-engine/registry/locales.json and the canonical multilingual terminology glossary.",
    inputSchema: { type: "object", properties: {} }
  },
  {
    name: "read_repo_source_file",
    description: "Safely reads up to 16KB of a non-secret source, manifest, or README file inside F:/WORLD-OF-METARANG/<repo_slug>/<relative_path>.",
    inputSchema: {
      type: "object",
      properties: { repo_slug: { type: "string" }, relative_path: { type: "string" } },
      required: ["repo_slug", "relative_path"]
    }
  }
];

export function handleToolCall(name, args = {}) {
  const cat = loadCatalog();
  const repos = cat.repositories || {};
  if (name === "get_repo_evidence_pack") {
    const hit = repos[args.repo_slug];
    return hit ? JSON.stringify(hit, null, 2) : JSON.stringify({ error: "REPO_NOT_FOUND", repo_slug: args.repo_slug });
  }
  if (name === "list_org_40_taxonomy") {
    const summary = Object.values(repos).map((r) => ({
      repo_id: r.repo_id,
      repo_slug: r.repo_slug,
      ...r.taxonomy
    }));
    return JSON.stringify({ total: summary.length, repositories: summary }, null, 2);
  }
  if (name === "get_i18n_glossary") {
    const locales = fs.existsSync(LOCALES_FP) ? JSON.parse(fs.readFileSync(LOCALES_FP, "utf8")).locales : [];
    return JSON.stringify({ locales, canonical_glossary: CANONICAL_GLOSSARY }, null, 2);
  }
  if (name === "read_repo_source_file") {
    const slug = String(args.repo_slug || "").replace(/[^A-Za-z0-9._-]/g, "");
    const rel = String(args.relative_path || "");
    if (!slug || rel.includes("..") || /\.env($|\.(?!example|sample))/i.test(rel) || /\.(pem|key)$/i.test(rel)) {
      return JSON.stringify({ error: "FORBIDDEN_PATH" });
    }
    const target = path.resolve(ORG_BASE, slug, rel);
    const rootAllowed = path.resolve(ORG_BASE, slug);
    if (!target.startsWith(rootAllowed) || !fs.existsSync(target) || !fs.statSync(target).isFile()) {
      return JSON.stringify({ error: "FILE_NOT_FOUND", relative_path: rel });
    }
    return fs.readFileSync(target, "utf8").slice(0, 16384);
  }
  throw new Error(`Unknown tool: ${name}`);
}

export function handleJsonRpcMessage(msg) {
  if (!msg || typeof msg !== "object") return null;
  if (msg.method === "initialize") {
    return {
      jsonrpc: "2.0",
      id: msg.id,
      result: {
        protocolVersion: "2024-11-05",
        capabilities: { tools: {} },
        serverInfo: { name: "metarang-polyrepo-mcp", version: "2.1.0" }
      }
    };
  }
  if (msg.method === "notifications/initialized") return null;
  if (msg.method === "tools/list") {
    return { jsonrpc: "2.0", id: msg.id, result: { tools: TOOLS } };
  }
  if (msg.method === "tools/call") {
    try {
      const text = handleToolCall(msg.params?.name, msg.params?.arguments || {});
      return { jsonrpc: "2.0", id: msg.id, result: { content: [{ type: "text", text }] } };
    } catch (e) {
      return { jsonrpc: "2.0", id: msg.id, result: { isError: true, content: [{ type: "text", text: String(e) }] } };
    }
  }
  if (msg.id !== undefined) {
    return { jsonrpc: "2.0", id: msg.id, error: { code: -32601, message: "Method not found" } };
  }
  return null;
}

if (process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url))) {
  const rl = readline.createInterface({ input: process.stdin, terminal: false });
  rl.on("line", (line) => {
    const trimmed = line.trim();
    if (!trimmed) return;
    try {
      const resp = handleJsonRpcMessage(JSON.parse(trimmed));
      if (resp) process.stdout.write(JSON.stringify(resp) + "\n");
    } catch {}
  });
}
