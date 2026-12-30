#!/usr/bin/env python3
"""N3 旧项目导出中间格式 → N3Agent 工作区导入适配脚本。

输入：n3_export.ts 产出的 export 目录（memory.json / relations.json / journal.json / markdown/）。
输出（N3Agent 工作区，默认 ~/n3-agent）：
  MEMORY.md                      identity / preference / fact 节点 + 非实体记忆间关联
  knowledge/entities/<类型>/<名>.md   entity_* 节点（含 properties 摘要与 [[双链]]）
  memory/YYYY-MM-DD.md           conversation_journals 按日期归并的叙事日志
  knowledge/sources/n3-memory/   旧项目用户画像等 memory 类 Markdown
  knowledge/index.md / log.md    追加迁移索引与日志

幂等：所有写入均放在 <!-- n3-migration:start --> / <!-- n3-migration:end --> 标记块内，
重复执行只替换该块，不影响 N3Agent 自己写入的内容。

用法：
  python3 scripts/migration/n3_import.py [--export <导出目录>] [--workspace ~/n3-agent] \
      [--user <userId>] [--legacy-journal-user default] [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

BLOCK_START = "<!-- n3-migration:start -->"
BLOCK_END = "<!-- n3-migration:end -->"
ENTITY_PREFIX = "entity_"
NORMAL_TYPES = ("identity", "preference", "fact")
SECTION_TITLES = {
    "identity": "身份与背景",
    "preference": "偏好与相处方式",
    "fact": "目标与记录",
}


def parse_args() -> argparse.Namespace:
    """解析命令行参数。"""
    repo_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description="N3 旧项目数据 → N3Agent 工作区导入")
    parser.add_argument("--export", default=str(repo_root / "migration-data" / "n3-export"), help="导出中间格式目录")
    parser.add_argument("--workspace", default="~/n3-agent", help="N3Agent 工作区目录")
    parser.add_argument("--user", default="", help="主用户 user_id（缺省自动取节点最多的用户）")
    parser.add_argument("--legacy-journal-user", default="default", help="需要合并 journal 的旧用户 id，传空字符串禁用")
    parser.add_argument("--dry-run", action="store_true", help="只计算与打印，不写文件")
    return parser.parse_args()


def replace_block(text: str, block: str) -> str:
    """把 text 中的迁移标记块替换为 block（不存在则追加到末尾）。"""
    if BLOCK_START in text and BLOCK_END in text:
        before = text.split(BLOCK_START, 1)[0]
        after = text.split(BLOCK_END, 1)[1]
        return before + block + after
    suffix = "" if (not text or text.endswith("\n")) else "\n"
    return f"{text}{suffix}\n{block}\n"


def load_json(path: Path) -> dict:
    """读取 JSON 文件。"""
    return json.loads(path.read_text(encoding="utf-8"))


def safe_filename(name: str) -> str:
    """生成可做文件名的安全名称（保留中文，去掉路径/双链敏感字符）。"""
    cleaned = re.sub(r'[\\/:*?"<>|\[\]#^`\r\n\t]+', "_", name).strip(" ._")
    return cleaned[:60] or "unnamed"


def to_local_time(iso_text: str, tz: ZoneInfo) -> datetime | None:
    """把 ISO UTC 时间转为目标时区。"""
    if not iso_text:
        return None
    try:
        return datetime.fromisoformat(iso_text.replace("Z", "+00:00")).astimezone(tz)
    except ValueError:
        return None


def detect_timezone(workspace: Path) -> ZoneInfo:
    """优先使用 N3Agent 配置的时区，缺失时回退本机时区。"""
    config_path = Path("~/.n3-agent/config.json").expanduser()
    if config_path.exists():
        try:
            tz_name = json.loads(config_path.read_text(encoding="utf-8")).get("timezone")
            if tz_name:
                return ZoneInfo(tz_name)
        except Exception:
            pass
    local_tz = datetime.now().astimezone().tzinfo
    return local_tz  # type: ignore[return-value]


def main() -> int:
    """导入主流程，返回退出码。"""
    args = parse_args()
    export_dir = Path(args.export).expanduser()
    workspace = Path(args.workspace).expanduser()
    if not (export_dir / "memory.json").exists():
        print(f"[n3-import] 导出目录缺少 memory.json: {export_dir}", file=sys.stderr)
        return 1

    nodes = load_json(export_dir / "memory.json")["nodes"]
    relations = load_json(export_dir / "relations.json")["relations"]
    journals = load_json(export_dir / "journal.json")["journals"]
    md_manifest = load_json(export_dir / "markdown-manifest.json")["files"]

    # 主用户识别：缺省取节点最多的 user_id；其他用户（测试账号）不迁移但在报告中列出
    users_with_nodes = sorted({str(n.get("user_id")) for n in nodes})
    if args.user:
        target_user = args.user
    else:
        counts = defaultdict(int)
        for n in nodes:
            counts[str(n.get("user_id"))] += 1
        target_user = max(counts, key=counts.get) if counts else ""
    other_users = [u for u in users_with_nodes if u != target_user]

    report: dict = {
        "targetUser": target_user,
        "otherUsersSkipped": other_users,
        "nodesTotal": len(nodes),
        "relationsTotal": len(relations),
        "journalsTotal": len(journals),
    }

    # 目标用户的节点：archived=1 视为用户显式废弃，不再写入活跃记忆（保留在导出目录）
    user_nodes = [n for n in nodes if str(n.get("user_id")) == target_user]
    active_nodes = [n for n in user_nodes if int(n.get("archived") or 0) == 0]
    archived_nodes = [n for n in user_nodes if int(n.get("archived") or 0) != 0]
    normal_nodes = [n for n in active_nodes if n.get("type") in NORMAL_TYPES]
    entity_nodes = [n for n in active_nodes if str(n.get("type", "")).startswith(ENTITY_PREFIX)]
    active_ids = {str(n["id"]) for n in active_nodes}

    report["nodesTargetUser"] = len(user_nodes)
    report["nodesActive"] = len(active_nodes)
    report["nodesArchivedSkipped"] = len(archived_nodes)
    report["normalNodes"] = len(normal_nodes)
    report["entityNodes"] = len(entity_nodes)

    # 实体页文件名：同类型重名时追加节点 id 前 8 位避免覆盖
    page_rel: dict[str, str] = {}
    entity_titles: dict[str, str] = {}
    used_paths: set[str] = set()
    for n in entity_nodes:
        name = str(n.get("name") or n.get("content") or n.get("id")).strip()
        etype = str(n.get("type"))[len(ENTITY_PREFIX):] or "other"
        rel = f"entities/{etype}/{safe_filename(name)}.md"
        if rel in used_paths:
            rel = f"entities/{etype}/{safe_filename(name)}_{str(n['id'])[:8]}.md"
        used_paths.add(rel)
        page_rel[str(n["id"])] = rel
        entity_titles[str(n["id"])] = name

    def link_target(node_id: str) -> str | None:
        """返回节点在知识库中的页面标识（实体页返回 [[名]]，普通记忆返回 None）。"""
        if node_id in page_rel:
            return entity_titles[node_id]
        return None

    # 实体关联关系渲染：from/to 任一端为实体页即挂到该实体页；两端都是普通记忆则写入 MEMORY.md 关联区
    entity_relations: dict[str, list[str]] = defaultdict(list)
    memory_relations: list[str] = []
    node_by_id = {str(n["id"]): n for n in nodes}
    rel_rendered = 0
    rel_skipped = 0
    for r in relations:
        from_id, to_id = str(r.get("from_node")), str(r.get("to_node"))
        rtype = str(r.get("type") or "related")
        if from_id not in active_ids or to_id not in active_ids:
            rel_skipped += 1
            continue
        from_entity = from_id in page_rel
        to_entity = to_id in page_rel
        if from_entity or to_entity:
            rel_rendered += 1

            def relation_line(peer_id: str) -> str:
                """实体页上的关联条目：实体用 [[双链]]，普通记忆直接列内容。"""
                if peer_id in page_rel:
                    return f"- {rtype}：[[{link_target(peer_id)}]]"
                return f"- {rtype}：{str(node_by_id[peer_id].get('content', '')).strip()}"

            if from_entity:
                entity_relations[from_id].append(relation_line(to_id))
            if to_entity:
                entity_relations[to_id].append(relation_line(from_id))
        else:
            rel_rendered += 1
            a = str(node_by_id[from_id].get("content", "")).strip()
            b = str(node_by_id[to_id].get("content", "")).strip()
            memory_relations.append(f"- 「{a}」 —{rtype}→ 「{b}」")
    report["relationsRendered"] = rel_rendered
    report["relationsSkippedDanglingOrArchived"] = rel_skipped

    # ---------- 1) MEMORY.md ----------
    memory_lines = ["## N3 迁移记忆", ""]
    for ntype in NORMAL_TYPES:
        items = [str(n.get("content", "")).strip() for n in normal_nodes if n.get("type") == ntype]
        items = [it for it in items if it]
        if not items:
            continue
        memory_lines += [f"### {SECTION_TITLES[ntype]}", ""]
        memory_lines += [f"- {it}" for it in items]
        memory_lines.append("")
    if memory_relations:
        memory_lines += ["### 记忆关联", ""] + memory_relations + [""]
    memory_block = BLOCK_START + "\n" + "\n".join(memory_lines).rstrip() + "\n" + BLOCK_END

    # ---------- 2) 实体知识页 ----------
    entity_pages: dict[str, str] = {}
    for n in entity_nodes:
        nid = str(n["id"])
        name = entity_titles[nid]
        lines = [f"# {name}", "", f"- 类型：{n.get('type')}"]
        if n.get("confidence") is not None:
            lines.append(f"- 置信度：{n.get('confidence')}")
        if n.get("updated_at") or n.get("created_at"):
            lines.append(f"- 时间：{(n.get('updated_at') or n.get('created_at'))[:10]}")
        props = n.get("properties") if isinstance(n.get("properties"), dict) else {}
        summary = props.get("summaryJson") if isinstance(props.get("summaryJson"), dict) else None
        if summary:
            lines += ["", "## 摘要", ""] + [f"- {k}：{v}" for k, v in summary.items()]
        elif str(n.get("content", "")).strip() not in ("", name):
            lines += ["", "## 内容", "", str(n.get("content")).strip()]
        aliases = props.get("aliases") if isinstance(props.get("aliases"), list) else []
        if aliases:
            lines += ["", "## 别名", "", "、".join(str(a) for a in aliases)]
        if entity_relations.get(nid):
            lines += ["", "## 关联", ""] + entity_relations[nid]
        entity_pages[page_rel[nid]] = "\n".join(lines).rstrip() + "\n"

    # ---------- 3) 每日记忆（journals） ----------
    tz = detect_timezone(workspace)
    legacy_user = args.legacy_journal_user.strip()
    journals_in_scope = [
        j for j in journals
        if str(j.get("user_id")) == target_user or (legacy_user and str(j.get("user_id")) == legacy_user)
    ]
    journals_in_scope.sort(key=lambda j: str(j.get("start_time") or ""))
    by_date: dict[str, list[dict]] = defaultdict(list)
    for j in journals_in_scope:
        dt = to_local_time(str(j.get("start_time") or ""), tz)
        if dt is None:
            continue
        by_date[dt.strftime("%Y-%m-%d")].append({**j, "_dt": dt})
    daily_blocks: dict[str, str] = {}
    for day, entries in by_date.items():
        lines = [f"## N3 历史日志（{day}）", ""]
        for j in entries:
            hhmm = j["_dt"].strftime("%H:%M")
            topic = str(j.get("topic") or "未命名话题")
            lines += [f"### {hhmm} {topic}", "", str(j.get("content", "")).strip(), ""]
            decisions = j.get("key_decisions") or []
            insights = j.get("insights") or []
            if decisions:
                lines.append("- 关键决定：" + "；".join(str(x) for x in decisions))
            if insights:
                lines.append("- 洞察：" + "；".join(str(x) for x in insights))
            if decisions or insights:
                lines.append("")
        daily_blocks[day] = BLOCK_START + "\n" + "\n".join(lines).rstrip() + "\n" + BLOCK_END
    report["journalsImported"] = sum(len(v) for v in by_date.values())
    report["journalDates"] = sorted(by_date.keys())

    # ---------- 4) 旧项目 memory 类 Markdown（仅目标用户且磁盘存在的） ----------
    md_docs: dict[str, str] = {}
    md_source_dir = export_dir / "markdown"
    md_prefix = f"users/{target_user}/"
    for row in md_manifest:
        if row.get("type") != "memory" or not row.get("exists"):
            continue
        path = str(row.get("path") or "")
        if not path.startswith(md_prefix):
            continue
        src = md_source_dir / path
        if not src.exists():
            continue
        md_docs[f"sources/n3-memory/{Path(path).name}"] = src.read_text(encoding="utf-8")
    report["markdownMemoryDocs"] = sorted(md_docs.keys())

    # ---------- 5) 汇总并落盘 ----------
    report["entityPages"] = len(entity_pages)
    report["dailyFiles"] = len(daily_blocks)
    if args.dry_run:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    workspace.mkdir(parents=True, exist_ok=True)

    memory_md = workspace / "MEMORY.md"
    existing = memory_md.read_text(encoding="utf-8") if memory_md.exists() else ""
    memory_md.write_text(replace_block(existing, memory_block), encoding="utf-8")

    knowledge_root = workspace / "knowledge"
    for rel, content in {**entity_pages, **md_docs}.items():
        target = knowledge_root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    memory_dir = workspace / "memory"
    memory_dir.mkdir(parents=True, exist_ok=True)
    for day, block in daily_blocks.items():
        path = memory_dir / f"{day}.md"
        existing = path.read_text(encoding="utf-8") if path.exists() else f"# {day}\n\n"
        path.write_text(replace_block(existing, block), encoding="utf-8")

    # knowledge/index.md：按目录分组列出迁移页（仅追加/替换迁移块）
    index_groups: dict[str, list[str]] = defaultdict(list)
    for rel in sorted({**entity_pages, **md_docs}):
        content = entity_pages.get(rel) or md_docs.get(rel) or ""
        first_heading = next((ln[2:].strip() for ln in content.splitlines() if ln.startswith("# ")), Path(rel).stem)
        if rel.startswith("entities/"):
            desc = "实体（N3 迁移）"
        else:
            desc = "旧项目用户画像（N3 迁移）"
        group = rel.rsplit("/", 1)[0]
        index_groups[group].append(f"- [{first_heading}]({rel}) — {desc}")
    if index_groups:
        idx_lines = []
        for group in sorted(index_groups):
            idx_lines += [f"## {group}", ""] + index_groups[group] + [""]
        idx_block = BLOCK_START + "\n" + "\n".join(idx_lines).rstrip() + "\n" + BLOCK_END
        index_md = knowledge_root / "index.md"
        existing = index_md.read_text(encoding="utf-8") if index_md.exists() else "# 知识库索引\n\n"
        index_md.write_text(replace_block(existing, idx_block), encoding="utf-8")

        log_md = knowledge_root / "log.md"
        existing = log_md.read_text(encoding="utf-8") if log_md.exists() else ""
        stamp = datetime.now(tz).strftime("%Y-%m-%d %H:%M")
        log_line = (
            f"- {stamp} — N3 旧项目迁移导入：实体页 {len(entity_pages)} 个、"
            f"用户画像文档 {len(md_docs)} 个、记忆节点 {len(active_nodes)} 条、"
            f"日志 {report['journalsImported']} 条；index.md 同步"
        )
        log_block = BLOCK_START + "\n" + log_line + "\n" + BLOCK_END
        log_md.write_text(replace_block(existing, log_block), encoding="utf-8")

    report_path = export_dir / "import-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[n3-import] 导入完成 -> {workspace}")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
