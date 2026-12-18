#!/usr/bin/env python3
"""Claude 09/10: 逐域列出 KB examples.md 的小标题 (## 及以下), 判定在包内该域段落中的去向.
状态: KEPT = 标题原文在包内出现 (任意级别); FOLDED = 作为 "Example N (§...)" 的后缀保留;
      DROPPED_PROSE = 标题下 (到下一个同级或更高级标题前) 没有表格, 属按设计丢弃的叙述节;
      DROPPED_TABLE = 标题丢了, 但其下表格保留 (表格挂到前一个标题下);
      DROPPED_GROUP = 分组标题丢了, 其下各 "Example N" 标题保留 (分组语境丢失).
用法: python3 scan_claude_headings.py <uploads-dir> [kb-dir]   输出 TSV: file domain level line heading status
"""
import re, sys
from pathlib import Path
up = Path(sys.argv[1]); kb = Path(sys.argv[2] if len(sys.argv) > 2 else "knowledge_base")
TABLE_SEP = re.compile(r"^\s*\|[\s\-:|]+\|\s*$")
for fn in ("09_examples_data_high.md", "10_examples_data_others.md"):
    text = (up / fn).read_text(encoding="utf-8")
    segs = re.split(r"^<!-- source: knowledge_base/domains/(\w+)/examples.md -->$", text, flags=re.M)
    for dom, body in zip(segs[1::2], segs[2::2]):
        out_heads = [l.lstrip("#").strip() for l in body.splitlines() if l.startswith("#")]
        lines = (kb / "domains" / dom / "examples.md").read_text(encoding="utf-8").splitlines()
        for i, l in enumerate(lines):
            m = re.match(r"^(#{2,6})\s+(.*\S)", l)
            if not m:
                continue
            lvl, h = len(m.group(1)), m.group(2)
            if h in out_heads:
                st = "KEPT"
            elif any(o.startswith(h + " (§") for o in out_heads):
                st = "KEPT"  # 补丁 4 回退: "### Example N" 升级并加小节后缀
            elif any(o.endswith(f"({h})") for o in out_heads):
                st = "FOLDED"
            else:
                j = i + 1
                has_table = group = False
                while j < len(lines):
                    mm = re.match(r"^(#{1,6})\s", lines[j])
                    if mm and len(mm.group(1)) <= lvl:
                        break
                    if mm and re.match(r"^#{2,6}\s+Example\b", lines[j]):
                        group = True  # 子 Example 自带标题, 表格归它
                        break
                    if TABLE_SEP.match(lines[j]):
                        has_table = True
                        break
                    j += 1
                st = "DROPPED_TABLE" if has_table else "DROPPED_GROUP" if group else "DROPPED_PROSE"
            print(f"{fn[:2]}\t{dom}\th{lvl}\t{i+1}\t{h}\t{st}")
