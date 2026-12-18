#!/usr/bin/env python3
"""S4 平台上限检查: v1.5 vs v1.6 各平台上传文件数 / 大小 / tokens (cl100k_base) / 词数.
用法: $PY limits.py   (仓库根执行; 需 tiktoken)
"""
from pathlib import Path
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
PLAT = {  # 平台: (上传目录, 需排除的文件, 上限说明)
    "claude":     ("claude/uploads", set(), "30 MB/文件; 须装进 Project Context (付费档 RAG)"),
    "chatgpt":    ("chatgpt/uploads", set(), "Go/Plus 25 文件 (Pro/Business 40); 2M tokens/文本文件"),
    "gemini":     ("gemini/sdtm-pedia", set(), "skill ≤100 文件, 合计 ≤100 MB, SKILL.md ≤10 MB"),
    "notebooklm": ("notebooklm/uploads", {"MANIFEST.md"}, "免费 50 来源; 500K 词或 200 MB/来源"),
}
print("| 平台 | 版本 | 上传文件数 | 合计 MB | 最大单文件 MB | 合计 tokens | 最大单文件 tokens | 最大单文件词数 | 上限 |")
print("|---|---|---|---|---|---|---|---|---|")
for plat, (sub, excl, lim) in PLAT.items():
    for ver in ("v1.5", "v1.6"):
        fs = [f for f in sorted(Path(f"releases/{ver}/self_deploy/{sub}").glob("*.md")) if f.name not in excl]
        sizes = [f.stat().st_size for f in fs]
        texts = [f.read_text(encoding="utf-8") for f in fs]
        toks = [len(enc.encode(t, disallowed_special=())) for t in texts]
        words = [len(t.split()) for t in texts]
        print(f"| {plat} | {ver} | {len(fs)} | {sum(sizes)/1e6:.2f} | {max(sizes)/1e6:.2f} | {sum(toks):,} | {max(toks):,} | {max(words):,} | {lim if ver=='v1.6' else ''} |")
