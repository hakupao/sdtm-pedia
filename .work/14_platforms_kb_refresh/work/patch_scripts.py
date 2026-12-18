#!/usr/bin/env python3
"""沙箱内脚本副本的补丁 (archive/ 原件不动). 每处先断言原文存在再替换, 漏改即报错.

1. Claude compress_assumptions: DOMAINS 加 DI (复现 v1.4 在 06 上手工补的 DI 段, 位置在 DS 后).
2. VARIABLE_INDEX 骨架 2026-08-04 由中文改英文 (8fd647ba): "## 一、/二、/三、" → "## 1./2./3.",
   表头 "变量名" → "Variable", "所有域" → "All domains", "除 X 外所有域" → "All domains except X".
   读 VARIABLE_INDEX 的 4 个脚本改为中英文两种骨架都认 (旧 KB 上产物不变, 可用 v1.4 基线回归).
3. Claude merge_specs: Notes 精简阈值 66,000 → 70,000 tokens (见下方注释).
4. Claude catalog_examples / extract_examples_data: 无 "## Example" 时认 "###/#### Example" (见下方注释).
5. Claude compress_var_index: CT 小节标题条数改为按实际行数 (原写死 135).
6. ChatGPT validate_chatgpt_stage V5: FAIL 线改为平台实际上限 (单文件 2M tokens); 超 2026-04 内部估算只记 WARN, 不影响 rc
   (2026-12-18 bot 受托代裁, 见 PLAN §6).
7. Claude extract_examples_data: 保留非 Example 的 "#### " 小标题 (PC §6.3.5.9.3 的 Method A-D). 原脚本只认 "^###\s+",
   "#### " 落入"其余丢弃"分支; 小标题与其 relrec 表之间隔着 "- Rows ..." 列表, 所以单设一个不被正文清掉的待输出槽位,
   在下一个文件名或表格前输出为 "##### " (嵌在 "#### Example N" 之下), 遇到其他标题即清空 (2026-12-18 实测缺陷, 见 evidence/step_09_live.md).
用法: python3 patch_scripts.py <sandbox-dir>
"""
import sys
from pathlib import Path

SB = Path(sys.argv[1]) / "ai_platforms"
# 补丁 4 注入的函数: 无 "## Example N" 时, "###/#### Example N" 升为 "## Example N";
# 若位于 "## §X.Y ..." 小节内, 标题后缀 "(§X.Y ...)" 保留小节语境 (否则 extract 会把小节标题当空壳丢掉).
FALLBACK_FN = """
def _h3_example_fallback(text):
    if re.search(r"^## Example\\s+\\d", text, re.M):
        return text
    out, section = [], None
    for ln in text.split("\\n"):
        if ln.startswith("## "):
            section = ln[3:].strip() if ln[3:].lstrip().startswith("\u00a7") else None
        m = re.match(r"^#{3,4} (Example\\s+\\d+.*)$", ln)
        if m:
            ln = "## " + m.group(1).rstrip() + (f" ({section})" if section else "")
        out.append(ln)
    return "\\n".join(out)

"""
# 补丁 7 在文件名/表格分支里输出待定 h4 (升一级为 h5).
H4_EMIT = '\n            if pending_h4 is not None:\n                if out and out[-1].strip() != "":\n                    out.append("")\n                out.append("#" + pending_h4)\n                out.append("")\n                pending_h4 = None\n'

PATCHES = {
    "claude_projects/scripts/compress_assumptions.py": [
        ('"DD", "DM", "DS", "DV",', '"DD", "DM", "DS", "DI", "DV",'),
    ],
    # 3. merge_specs: 新 KB 的 Notes 精简版 66,079 tokens, 超 v1 时期 (总预算 195K) 定的 66,000 阈值 79 个,
    #    会自动退到 L4 (整列删掉 Notes, 与 v1.4 格式不同). v2 总量已 1.29M, 阈值放到 70,000, 保持 v1.4 的 L5 格式.
    "claude_projects/scripts/merge_specs.py": [
        ("SMART_NOTES_FALLBACK_TOKENS = 66000", "SMART_NOTES_FALLBACK_TOKENS = 70000"),
    ],
    # 4. 示例标题回退: 两个脚本只认 "## Example N". MB 在 Tier B 去重后只剩 §6.3.5.7.3 下的 "### Example N"
    #    (v1.4 时还有重复的 "## Example 1-3"), 07 会变成 "(no ## Example headings found)", 09 丢掉例子标题.
    #    补丁: 文件里没有任何 "## Example N" 时, 把 "###/#### Example N" 当作例子标题. 同时补上 PC / RELREC / RS
    #    (v1.4 起就只有 ### 级标题, 07 一直是空条目).
    "claude_projects/scripts/catalog_examples.py": [
        ("        content = src.read_text(encoding=\"utf-8\", errors=\"strict\")\n",
         "        content = _h3_example_fallback(src.read_text(encoding=\"utf-8\", errors=\"strict\"))\n"),
        ("\ndef _parse_examples(", FALLBACK_FN + "\ndef _parse_examples("),
    ],
    "claude_projects/dev/scripts/extract_examples_data.py": [
        ("        raw = src.read_text(encoding=\"utf-8\", errors=\"strict\")\n",
         "        raw = _h3_example_fallback(src.read_text(encoding=\"utf-8\", errors=\"strict\"))\n"),
        ("\ndef extract_domain(", FALLBACK_FN + "\ndef extract_domain("),
        # 7. 非 Example 的 h4 小标题 (PC Method A-D): 单独待输出槽位, 不被正文/列表清掉, 下一个文件名或表格前输出为 h5.
        ('SUB_HDR_RE = re.compile(r"^###\\s+")\n',
         'SUB_HDR_RE = re.compile(r"^###\\s+")\nH4_HDR_RE = re.compile(r"^####\\s+(?!Example\\b)")\n'),
        ("    pending_sub_header: str | None = None\n\n",
         "    pending_sub_header: str | None = None\n    pending_h4: str | None = None\n\n"),
        ("            pending_sub_header = None\n            i += 1\n            # Try to consume the first description for this example.\n",
         "            pending_sub_header = None\n            pending_h4 = None\n            i += 1\n            # Try to consume the first description for this example.\n"),
        ("            pending_sub_header = None\n            i += 1\n            # Try to consume the first description for this section.\n",
         "            pending_sub_header = None\n            pending_h4 = None\n            i += 1\n            # Try to consume the first description for this section.\n"),
        ("        if SUB_HDR_RE.match(ln):\n            pending_sub_header = ln.rstrip()\n",
         "        if H4_HDR_RE.match(ln):\n            pending_h4 = ln.rstrip()\n            pending_sub_header = None\n            i += 1\n            continue\n\n"
         "        if SUB_HDR_RE.match(ln):\n            pending_sub_header = ln.rstrip()\n            pending_h4 = None\n"),
        ("        if FILENAME_BOLD_RE.match(ln):\n            _emit_example_header_if_needed()\n",
         "        if FILENAME_BOLD_RE.match(ln):\n            _emit_example_header_if_needed()" + H4_EMIT),
        ("        if table:\n            _emit_example_header_if_needed()\n",
         "        if table:\n            _emit_example_header_if_needed()" + H4_EMIT),
    ],
    "claude_projects/scripts/compress_var_index.py": [
        ('stripped.startswith("## 一、")', 'stripped.startswith(("## 一、", "## 1. "))'),
        ('stripped.startswith("## 二、")', 'stripped.startswith(("## 二、", "## 2. "))'),
        ('stripped.startswith("## 三、")', 'stripped.startswith(("## 三、", "## 3. "))'),
        # 5. CT 小节标题里的条数写死为 135; 2026-08 KB 补回码表后为 147, 改成按实际行数.
        ('    out.append("## 3. CT cross-reference (135 CT codes)")\n    out.append("")\n    for r in rows:',
         '    out.append(f"## 3. CT cross-reference ({sum(1 for r in rows if len(r) >= 3)} CT codes)")\n    out.append("")\n    for r in rows:'),
        ('if doms.startswith("所有域") or doms == "所有域":',
         'if doms.startswith("所有域") or doms in ("所有域", "All domains"):'),
    ],
    "notebooklm/dev/scripts/extract_req_vars.py": [
        ('r"^## 一、通用变量.*?(?=^## 二、|^## 三、|\\Z)"',
         'r"^## (?:一、通用变量|1\\. Common Variables).*?(?=^## (?:二、|三、|2\\. |3\\. )|\\Z)"'),
        ('r"^## 二、领域专属变量.*?(?=^## 三、|\\Z)"',
         'r"^## (?:二、领域专属变量|2\\. Domain-Specific Variables).*?(?=^## (?:三、|3\\. )|\\Z)"'),
        ('if cells[0] == "变量名":', 'if cells[0] in ("变量名", "Variable"):'),
    ],
    "notebooklm/dev/scripts/cluster_req_variables.py": [
        ('r"^## 一、通用变量.*?(?=^## 二、|^## 三、|\\Z)"',
         'r"^## (?:一、通用变量|1\\. Common Variables).*?(?=^## (?:二、|三、|2\\. |3\\. )|\\Z)"'),
        ('r"^## 二、领域专属变量.*?(?=^## 三、|\\Z)"',
         'r"^## (?:二、领域专属变量|2\\. Domain-Specific Variables).*?(?=^## (?:三、|3\\. )|\\Z)"'),
        ('cells[0] == "变量名"', 'cells[0] in ("变量名", "Variable")'),
        ('if raw == "所有域":', 'if raw in ("所有域", "All domains"):'),
        ('excl = re.match(r"除\\s*(.+?)\\s*外所有域", raw)',
         'excl = re.match(r"除\\s*(.+?)\\s*外所有域", raw) or re.match(r"All domains except\\s+(.+)$", raw)'),
    ],
    # 6. V5 的 token_cap 是 2026-04 按旧 KB 估算的每文件预算 (+15% buffer), 不是平台限制. 新 KB 合法变长后
    #    01/03/05 超出估算. 改为: 超 ChatGPT Projects 单文件上限 2,000,000 tokens 才 FAIL; 只超估算记 WARN (rc 不变).
    "chatgpt_gpt/dev/scripts/validate_chatgpt_stage.py": [
        ('''    n = len(encoder.encode(text))
    if n > cap:
        return "FAIL", f"{n:,} > cap {cap:,}"
    return "PASS", f"{n:,} ≤ {cap:,}"''',
         '''    n = len(encoder.encode(text))
    platform_cap = 2_000_000  # ChatGPT Projects: 单个文本文件 2M tokens
    if n > platform_cap:
        return "FAIL", f"{n:,} > platform cap {platform_cap:,}"
    if n > cap:
        return "WARN", f"{n:,} > 2026-04 estimate {cap:,} (≤ platform cap {platform_cap:,})"
    return "PASS", f"{n:,} ≤ {cap:,}"'''),
        ('            v[0] in ("PASS", "N/A")\n', '            v[0] in ("PASS", "N/A", "WARN")\n'),
    ],
    "notebooklm/dev/scripts/merge_sources.py": [
        ('extract_section(text, r"^## 一、通用变量")',
         'extract_section(text, r"^## (?:一、通用变量|1\\. Common Variables)")'),
    ],
}
# 每个模式应替换的次数 (默认 1; cluster 表头判断出现 2 次)
COUNTS = {("notebooklm/dev/scripts/cluster_req_variables.py", 'cells[0] == "变量名"'): 2,
          ("notebooklm/dev/scripts/extract_req_vars.py", 'if cells[0] == "变量名":'): 2}

for rel, pairs in PATCHES.items():
    p = SB / rel
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        n = s.count(old)
        want = COUNTS.get((rel, old), 1)
        assert n == want, f"{rel}: expected {want}x {old!r}, found {n}"
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print(f"patched {rel} ({len(pairs)} rules)")
