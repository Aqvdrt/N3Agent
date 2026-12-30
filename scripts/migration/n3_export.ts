/**
 * N3 旧项目数据只读导出脚本（TypeScript，Node 内置模块实现，无第三方依赖）。
 *
 * 作用：从旧项目 SQLite（只读打开）导出中间格式，供 N3Agent 侧导入脚本消费。
 * 输出（--out 目录）：
 *   memory.json       memory_nodes 全量（含 archived，字段 parsed）
 *   relations.json    memory_relations 全量
 *   journal.json      conversation_journals 全量（key_decisions / insights 已解析）
 *   events.json       events 全量（仅归档，不导入）
 *   markdown/         旧项目 data 目录下全部 *.md 的镜像副本
 *   markdown-manifest.json  markdown_files 表记录 + 磁盘是否存在
 *   manifest.json     导出统计（条数 / 文件数 / 时间）
 *
 * 用法：
 *   node scripts/migration/n3_export.ts [--db <sqlite路径>] [--data <旧项目data目录>] [--out <输出目录>] [--user <userId>]
 */
import { DatabaseSync } from "node:sqlite";
import { cpSync, existsSync, mkdirSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

/** 当前脚本所在仓库根目录 */
const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..", "..");

/** 解析命令行参数为 key -> value 映射，缺省值用于本地相邻旧仓库 */
function parseArgs(argv: string[]): Record<string, string> {
  const args: Record<string, string> = {};
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (!token.startsWith("--")) continue;
    const key = token.slice(2);
    const value = argv[i + 1];
    if (value === undefined || value.startsWith("--")) {
      args[key] = "true";
      continue;
    }
    args[key] = value;
    i += 1;
  }
  return args;
}

const args = parseArgs(process.argv.slice(2));
const dbPath = resolve(args.db ?? join(repoRoot, "..", "n3-ai-assistant", "backend", "storage", "database.sqlite"));
const dataDir = resolve(args.data ?? join(repoRoot, "..", "n3-ai-assistant", "backend", "data"));
const outDir = resolve(args.out ?? join(repoRoot, "migration-data", "n3-export"));
const userFilter = args.user ?? "";

if (!existsSync(dbPath)) {
  console.error(`[n3-export] 数据库不存在: ${dbPath}`);
  process.exit(1);
}

/** 宽松解析 JSON 字符串，失败时原样返回，避免单条脏数据中断导出 */
function parseJson(raw: unknown, fallback: unknown): unknown {
  if (typeof raw !== "string" || raw.trim() === "") return fallback;
  try {
    return JSON.parse(raw);
  } catch {
    return raw;
  }
}

/** 递归列出目录下所有 .md 文件（相对路径） */
function listMarkdownFiles(root: string, prefix = ""): string[] {
  const result: string[] = [];
  if (!existsSync(root)) return result;
  for (const name of readdirSync(root)) {
    const rel = prefix ? `${prefix}/${name}` : name;
    const full = join(root, name);
    if (statSync(full).isDirectory()) {
      result.push(...listMarkdownFiles(full, rel));
    } else if (name.toLowerCase().endsWith(".md")) {
      result.push(rel);
    }
  }
  return result;
}

mkdirSync(outDir, { recursive: true });

// 只读打开旧项目数据库：任何写操作都会被 SQLite 拒绝
const db = new DatabaseSync(dbPath, { readOnly: true });

/** 查询指定表并应用可选 user 过滤（表必须存在 user_id 列） */
function selectAll(table: string): Record<string, unknown>[] {
  const sql = userFilter
    ? `SELECT * FROM ${table} WHERE user_id = ?`
    : `SELECT * FROM ${table}`;
  const stmt = db.prepare(sql);
  return (userFilter ? stmt.all(userFilter) : stmt.all()) as Record<string, unknown>[];
}

const memoryNodes = selectAll("memory_nodes").map((row) => ({
  ...row,
  properties: parseJson(row.properties, {}),
  links: parseJson(row.links, []),
  composed_of: parseJson(row.composed_of, []),
}));
const relations = selectAll("memory_relations");
const journals = selectAll("conversation_journals").map((row) => ({
  ...row,
  key_decisions: parseJson(row.key_decisions, []),
  insights: parseJson(row.insights, []),
  // embedding 字段不导出：旧向量与 CowAgent 索引模型无关，且体积大
  embedding: undefined,
}));
const events = selectAll("events").map((row) => ({
  ...row,
  payload: parseJson(row.payload, null),
}));
db.close();

writeFileSync(join(outDir, "memory.json"), JSON.stringify({ exportedAt: new Date().toISOString(), sourceDb: dbPath, count: memoryNodes.length, nodes: memoryNodes }, null, 2));
writeFileSync(join(outDir, "relations.json"), JSON.stringify({ exportedAt: new Date().toISOString(), count: relations.length, relations }, null, 2));
writeFileSync(join(outDir, "journal.json"), JSON.stringify({ exportedAt: new Date().toISOString(), count: journals.length, journals }, null, 2));
writeFileSync(join(outDir, "events.json"), JSON.stringify({ exportedAt: new Date().toISOString(), count: events.length, events }, null, 2));

// markdown 镜像导出：只存在磁盘上的才复制；表中缺失的记录在 manifest 里标注 exists=false
const mdRoot = join(outDir, "markdown");
mkdirSync(mdRoot, { recursive: true });
const mdFiles = listMarkdownFiles(dataDir);
for (const rel of mdFiles) {
  const target = join(mdRoot, rel);
  mkdirSync(dirname(target), { recursive: true });
  cpSync(join(dataDir, rel), target);
}

// 旧库 markdown_files 表单独读取（不区分 user_id，没有该列）
const mdManifestRows = (() => {
  const probe = new DatabaseSync(dbPath, { readOnly: true });
  try {
    const rows = probe.prepare("SELECT * FROM markdown_files").all() as Record<string, unknown>[];
    return rows.map((row) => ({ ...row, tags: parseJson(row.tags, []), exists: existsSync(join(dataDir, String(row.path))) }));
  } finally {
    probe.close();
  }
})();
writeFileSync(join(outDir, "markdown-manifest.json"), JSON.stringify({ exportedAt: new Date().toISOString(), count: mdManifestRows.length, files: mdManifestRows }, null, 2));

// 统计按类型分组，便于人工核对
const byType: Record<string, number> = {};
for (const node of memoryNodes) {
  const key = String(node.type);
  byType[key] = (byType[key] ?? 0) + 1;
}
const manifest = {
  exportedAt: new Date().toISOString(),
  sourceDb: dbPath,
  sourceData: dataDir,
  userFilter: userFilter || "(all)",
  counts: {
    memoryNodes: memoryNodes.length,
    memoryNodesByType: byType,
    archivedNodes: memoryNodes.filter((n) => Number(n.archived) === 1).length,
    relations: relations.length,
    journals: journals.length,
    events: events.length,
    markdownFiles: mdFiles.length,
    markdownTableRows: mdManifestRows.length,
    markdownTableMissing: mdManifestRows.filter((row) => !row.exists).length,
  },
};
writeFileSync(join(outDir, "manifest.json"), JSON.stringify(manifest, null, 2));

console.log(`[n3-export] 导出完成 -> ${outDir}`);
console.log(JSON.stringify(manifest.counts, null, 2));
