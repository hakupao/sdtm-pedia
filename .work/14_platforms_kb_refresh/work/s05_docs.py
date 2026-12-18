#!/usr/bin/env python3
"""S5 releases/v1.6 文档改版本与数字. 断言原文存在 (次数) 再替换, 漏改即报错. 仓库根执行; 只跑一次 (在 v1.5 复制件上).
数字来源: evidence/step_04_limits.md (MB 为 MiB, 与 v1.5 口径一致; Claude tokens 按 v1.5 口径 128 万 × 1,339,610/1,295,510 ≈ 132 万).
"""
import json
from pathlib import Path

R = Path("releases/v1.6")
KB_ZH = "已包含 v1.4 之后的全部知识库修订（至 `kb-2026.11.28`，共 194 个文件）"
KB_EN = "and include every knowledge base revision since v1.4 (through `kb-2026.11.28`, 194 files)"
KB_JA = "v1.4 以降のナレッジベース改訂（`kb-2026.11.28` まで、計 194 ファイル）をすべて反映しています"


def edit(rel, pairs):
    p = R / rel
    s = p.read_text(encoding="utf-8")
    for old, new, *n in pairs:
        want = n[0] if n else 1
        got = s.count(old)
        assert got == want, f"{rel}: expected {want}x {old[:70]!r}, found {got}"
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print(f"edited {rel} ({len(pairs)})")


def kbline(rel, prefix, new):
    """替换以 prefix 开头的整行 (教程顶部的知识库版本说明)."""
    p = R / rel
    lines = p.read_text(encoding="utf-8").split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, f"{rel}: {prefix!r} found {len(idx)}x"
    lines[idx[0]] = new
    p.write_text("\n".join(lines), encoding="utf-8")


# ---- 教程: 知识库版本说明 ----
NOUN = {"claude": ("知识文件", "knowledge files", "ナレッジファイル"),
        "chatgpt": ("知识文件", "knowledge files", "ナレッジファイル"),
        "notebooklm": ("来源文件", "source files", "ソースファイル")}
for plat, (zh, en, ja) in NOUN.items():
    d = f"self_deploy/{plat}"
    kbline(f"{d}/tutorial.zh.md", "> **知识库版本**",
           f"> **知识库版本**：本包的{zh}按 2026-11-28 版知识库（`kb-2026.11.28`）重新生成，{KB_ZH}。")
    kbline(f"{d}/tutorial.en.md", "> **Knowledge base version**",
           f"> **Knowledge base version**: the {en} in this bundle were regenerated from the knowledge base as of 2026-11-28 (`kb-2026.11.28`) {KB_EN}.")
    kbline(f"{d}/tutorial.ja.md", "> **ナレッジベースのバージョン**",
           f"> **ナレッジベースのバージョン**：本パッケージの{ja}は 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）から再生成したもので、{KB_JA}。")
d = "self_deploy/gemini"
kbline(f"{d}/tutorial.zh.md", "> **知识库版本**",
       f"> **知识库版本**：本包的参考文件 `01`–`03` 按 2026-11-28 版知识库（`kb-2026.11.28`）重新生成，{KB_ZH}。"
       "业务场景文件 `04_business_scenarios_and_cross_domain.md` 为人工编写，沿用 v1.5 版本。")
kbline(f"{d}/tutorial.en.md", "> **Knowledge base version**",
       f"> **Knowledge base version**: reference files `01`–`03` in this bundle were regenerated from the knowledge base as of 2026-11-28 (`kb-2026.11.28`) {KB_EN}. "
       "The business scenario file `04_business_scenarios_and_cross_domain.md` is hand-written and carried over from v1.5.")
kbline(f"{d}/tutorial.ja.md", "> **ナレッジベースのバージョン**",
       f"> **ナレッジベースのバージョン**：本パッケージの参照ファイル `01`～`03` は 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）から再生成したもので、{KB_JA}。"
       "業務シナリオファイル `04_business_scenarios_and_cross_domain.md` は手作業で作成したもので、v1.5 のものを引き続き使用しています。")

# ---- 教程: 大小 / tokens ----
edit("self_deploy/claude/tutorial.zh.md", [("约 128 万 tokens（估算）", "约 132 万 tokens（估算）", 2), ("合计约 4.6 MB", "合计约 4.7 MB")])
edit("self_deploy/claude/tutorial.en.md", [("about 1.28 million tokens (estimated)", "about 1.32 million tokens (estimated)", 2), ("about 4.6 MB in total", "about 4.7 MB in total")])
edit("self_deploy/claude/tutorial.ja.md", [("約 128 万トークン（推計）", "約 132 万トークン（推計）", 2), ("合計約 4.6 MB", "合計約 4.7 MB")])
edit("self_deploy/chatgpt/tutorial.zh.md", [("合计约 9.3 MB", "合计约 9.5 MB")])
edit("self_deploy/chatgpt/tutorial.en.md", [("about 9.3 MB in total", "about 9.5 MB in total")])
edit("self_deploy/chatgpt/tutorial.ja.md", [("合計約 9.3 MB", "合計約 9.5 MB")])
edit("self_deploy/gemini/tutorial.zh.md", [("合计约 2.2 MB", "合计约 2.4 MB"), ("| 约 2.2 MB |", "| 约 2.4 MB |")])
edit("self_deploy/gemini/tutorial.en.md", [("about 2.2 MB in total", "about 2.4 MB in total"), ("| About 2.2 MB |", "| About 2.4 MB |")])
edit("self_deploy/gemini/tutorial.ja.md", [("合計約 2.2 MB", "合計約 2.4 MB"), ("| 約 2.2 MB |", "| 約 2.4 MB |")])
edit("self_deploy/notebooklm/tutorial.zh.md", [
    ("合计约 9.4 MB", "合计约 9.6 MB"),
    ("从 v1.4 的 notebook 升级时来源文件无需替换（与 v1.4 逐字节一致）；",
     "从 v1.5 或更早版本的 notebook 升级时，42 个来源中有 33 个内容已更新，建议删除全部旧来源后重新上传；"),
])
edit("self_deploy/notebooklm/tutorial.en.md", [
    ("about 9.4 MB in total", "about 9.6 MB in total"),
    ("When upgrading a v1.4 notebook, no source needs replacing (the files are byte-identical to v1.4); ",
     "When upgrading a notebook built from v1.5 or earlier, 33 of the 42 sources have changed, so delete all old sources and upload the files again; "),
])
edit("self_deploy/notebooklm/tutorial.ja.md", [
    ("合計約 9.4 MB", "合計約 9.6 MB"),
    ("v1.4 の notebook から更新する場合、ソースの差し替えは不要です（v1.4 とバイト単位で同一）。",
     "v1.5 以前の notebook から更新する場合、42 ソースのうち 33 ソースの内容が変わっているため、旧ソースをすべて削除してから再度アップロードしてください。"),
])

# ---- 指令 (Claude / Gemini): 失效的文件说明与出处 ----
edit("self_deploy/claude/system_prompt.md", [
    ("This Project contains **19 compressed files** (~190K tokens) covering",
     "This Project contains **19 files** (~1.34M tokens; several are condensed) covering"),
    ("SDTMIG chapters: **ch04 complete** (reasoning foundation) + ch01/02/03/08/10 condensed",
     "SDTMIG chapters ch01-04, ch08, ch10: complete text (ch04 is the reasoning foundation)"),
    ("incl. PP §6.3.5.9.3 RELREC Method Quick Reference)",
     "incl. the PC section §6.3.5.9.3 Relating PP Records to PC Records, Examples 1-4 with Methods A-D)"),
    ("`09_examples_data_high.md` (PP §6.3.5.9.3 RELREC Quick Reference + Methods A/B/C/D Worked Examples)",
     "`09_examples_data_high.md` (PC §6.3.5.9.3 Examples 1-4, Methods A/B/C/D)"),
    ("Source: KB at `09_examples_data_high.md` → PP §6.3.5.9.3 Quick Reference + Methods A/B/C/D Worked Examples (also in `domains/PP/examples.md` for cross-reference).",
     "Source: KB at `09_examples_data_high.md` → PC section, Examples 1-4 (§6.3.5.9.3), Methods A/B/C/D (KB file `domains/PC/examples.md`)."),
    ("v1.4 A3.1 pipeline fix added capture of `## §N.N.N` cross-domain sections — PP §6.3.5.9.3 RELREC Method Quick Reference now reachable in 09 (PP and PC linkage).",
     "The PC/PP linkage examples of §6.3.5.9.3 (Methods A-D) are in the PC section of 09."),
])
g = {}
for f in ("01_navigation_and_quick_reference.md", "02_domains_spec_and_assumptions.md", "03_domains_examples.md"):
    line = next(l for l in (R / "self_deploy/gemini/sdtm-pedia" / f).read_text().splitlines() if l.startswith("> Total tokens"))
    g[f[:2]] = int(line.split(":")[1].replace(",", ""))
total = g["01"] + g["02"] + g["03"] + 30488
edit("self_deploy/gemini/sdtm-pedia/SKILL.md", [
    ("total ~616K tokens.", f"total ~{round(total / 1000)}K tokens."),
    ("| `01_navigation_and_quick_reference.md` | 124,515 |", f"| `01_navigation_and_quick_reference.md` | {g['01']:,} |"),
    ("| `02_domains_spec_and_assumptions.md` | 240,453 |", f"| `02_domains_spec_and_assumptions.md` | {g['02']:,} |"),
    ("| `03_domains_examples.md` | 220,657 |", f"| `03_domains_examples.md` | {g['03']:,} |"),
    ("(in KB at `domains/PP/examples.md`)", "(in KB at `domains/PC/examples.md`, Examples 1-4)"),
])

# ---- 顶层文档 ----
for lang in ("zh", "en", "ja"):
    edit(f"README.{lang}.md", [("# SDTM Pedia v1.5", "# SDTM Pedia v1.6")])
edit("README.zh.md", [
    ("v1.5 因此改用上述替代方式。", "因此自 v1.5 起改用上述替代方式。"),
    ("知识库版本：四个平台的包均沿用 v1.4 发布包中的文件（2026-05-22 版知识库；Gemini 参考文件为 2026-05-20 版），尚未包含 2026-11-28 的 194 个文件修订。",
     "知识库版本：四个平台的包均按 2026-11-28 版知识库（`kb-2026.11.28`）重新生成，已包含 v1.4 之后修订的 194 个文件；Gemini 的业务场景文件为人工编写，沿用 v1.5。"),
])
edit("README.en.md", [
    ("so v1.5 uses the replacements above.", "so the replacements above are used from v1.5 onward."),
    ("Knowledge base version: the bundles for all four platforms reuse the files shipped in v1.4 (knowledge base as of 2026-05-22; the Gemini reference files reflect 2026-05-20) and do not yet include the 194 files revised on 2026-11-28.",
     "Knowledge base version: the bundles for all four platforms were regenerated from the knowledge base as of 2026-11-28 (`kb-2026.11.28`) and include the 194 files revised since v1.4; the Gemini business scenario file is hand-written and carried over from v1.5."),
])
edit("README.ja.md", [
    ("v1.5 では上記の代替手段を使用します。", "v1.5 以降は上記の代替手段を使用します。"),
    ("ナレッジベースのバージョン：4 プラットフォーム向けパッケージはいずれも v1.4 リリースのファイル（2026-05-22 時点のナレッジベース。Gemini の参照ファイルは 2026-05-20 時点）を引き続き使用しており、2026-11-28 に改訂された 194 ファイルはまだ反映されていません。",
     "ナレッジベースのバージョン：4 プラットフォーム向けパッケージはいずれも 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）から再生成しており、v1.4 以降に改訂された 194 ファイルを反映しています。Gemini の業務シナリオファイルは手作業で作成したもので、v1.5 のものを引き続き使用しています。"),
])
for lang in ("zh", "en", "ja"):
    edit(f"PLATFORM_COMPARISON.{lang}.md", [("| 2026-05-22 |", "| 2026-11-28 |", 3), ("| 2026-05-20 |", "| 2026-11-28 |")])
edit("PLATFORM_COMPARISON.zh.md", [
    ("四个包均为 2026-05 版，尚未包含 2026-11-28 知识库补修的 194 个文件。",
     "四个包均按 2026-11-28 版知识库（`kb-2026.11.28`）重新生成；Gemini 的业务场景文件为人工编写，沿用 v1.5。"),
    ("v1.5 的新部署方式未重新运行测试集，仅于 2026-12-10 做过「基础验证」冒烟检查。",
     "v1.5 起采用的部署方式未重新运行测试集，仅于 2026-12-10 用 v1.5 包做过「基础验证」冒烟检查；v1.6 包尚未在各平台实测。"),
])
edit("PLATFORM_COMPARISON.en.md", [
    ("All four bundles are at the 2026-05 versions and do not yet include the 194 files revised in the 2026-11-28 knowledge base repair.",
     "All four bundles were regenerated from the knowledge base as of 2026-11-28 (`kb-2026.11.28`); the Gemini business scenario file is hand-written and carried over from v1.5."),
    ("The v1.5 deployment methods have not been re-run on the test set; they had only a Basic Verification smoke test on 2026-12-10.",
     "The deployment methods used since v1.5 have not been re-run on the test set; the v1.5 bundles had only a Basic Verification smoke test on 2026-12-10, and the v1.6 bundles have not yet been tested on the platforms."),
])
edit("PLATFORM_COMPARISON.ja.md", [
    ("4 パッケージはいずれも 2026-05 版で、2026-11-28 のナレッジベース補修で改訂された 194 ファイルはまだ反映されていません。",
     "4 パッケージはいずれも 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）から再生成しています。Gemini の業務シナリオファイルは手作業で作成したもので、v1.5 のものを引き続き使用しています。"),
    ("v1.5 の新しいデプロイ方法ではテストセットを再実行しておらず、2026-12-10 に「基本確認」の簡易確認を行ったのみです。",
     "v1.5 以降のデプロイ方法ではテストセットを再実行しておらず、2026-12-10 に v1.5 パッケージで「基本確認」の簡易確認を行ったのみです。v1.6 パッケージは各プラットフォームでの確認をまだ行っていません。"),
])

KL = {
    "zh": ("## v1.5 平台变更说明 (2026-12-10)", """## v1.6 知识库更新 (2026-12-18，候选版)

- **知识库已更新**：四个平台的包均按 2026-11-28 版知识库（`kb-2026.11.28`）重新生成，已包含 v1.4 之后修订的 194 个文件。文件数与 v1.5 相同（Claude 19、ChatGPT 9、Gemini 5、Gemini Notebook 42）。
- **Gemini 业务场景文件**：`04_business_scenarios_and_cross_domain.md` 为人工编写，不能由知识库自动生成，沿用 v1.5。经核对，未发现因本次补修而失效的内容；但其中有 7 处早已存在的变量属性错误（4 个变量的 Core 写为 Perm，知识库为 Exp；3 个变量名在知识库中不存在），尚未修正。
- **PP/PC 关联方法对照表**：补修时删除了知识库自行添加的「Method label mapping」表（PDF 中没有该表），四个包中也随之不再包含。Method A–D 的完整示例仍在 PC 示例（§6.3.5.9.3）中，ChatGPT、Claude 和 Gemini 的指令中仍保留该对照。
- **未实测**：v1.6 包尚未在各平台部署验证。Claude 包合计约 134 万 tokens，比 v1.5 增加约 3.4%，需在 Claude Projects 中确认能否全部装入。

"""),
    "en": ("## v1.5 Platform Changes (2026-12-10)", """## v1.6 Knowledge Base Update (2026-12-18, candidate)

- **Knowledge base updated**: the bundles for all four platforms were regenerated from the knowledge base as of 2026-11-28 (`kb-2026.11.28`) and include the 194 files revised since v1.4. File counts are unchanged from v1.5 (Claude 19, ChatGPT 9, Gemini 5, Gemini Notebook 42).
- **Gemini business scenario file**: `04_business_scenarios_and_cross_domain.md` is hand-written, cannot be generated from the knowledge base, and is carried over from v1.5. A check found no content invalidated by the repair, but it still contains 7 older errors in variable attributes (Core given as Perm for 4 variables that are Exp in the knowledge base; 3 variable names that do not exist in the knowledge base).
- **PP/PC method mapping table**: the repair removed the "Method label mapping" table that the knowledge base had added itself (the PDF has no such table), so it is no longer in any bundle. The full Method A–D examples remain in the PC examples (§6.3.5.9.3), and the ChatGPT, Claude and Gemini instructions still contain the mapping.
- **Not yet tested**: the v1.6 bundles have not been deployed and checked on the platforms. The Claude bundle is about 1.34 million tokens, about 3.4% more than v1.5; whether it fits in Claude Projects still needs to be confirmed.

"""),
    "ja": ("## v1.5 プラットフォーム変更の説明 (2026-12-10)", """## v1.6 ナレッジベース更新 (2026-12-18、候補版)

- **ナレッジベースの更新**：4 プラットフォーム向けパッケージはいずれも 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）から再生成しており、v1.4 以降に改訂された 194 ファイルを反映しています。ファイル数は v1.5 と同じです（Claude 19、ChatGPT 9、Gemini 5、Gemini Notebook 42）。
- **Gemini の業務シナリオファイル**：`04_business_scenarios_and_cross_domain.md` は手作業で作成したものでナレッジベースから自動生成できないため、v1.5 のものを引き続き使用しています。確認の結果、今回の補修によって無効になった内容は見つかりませんでしたが、以前からの変数属性の誤りが 7 か所残っています（4 変数の Core を Perm と記載、ナレッジベースでは Exp。3 つの変数名はナレッジベースに存在しない）。
- **PP/PC 関連付け方法の対応表**：補修の際、ナレッジベースが独自に追加していた「Method label mapping」表（PDF には存在しない）を削除したため、各パッケージにも含まれなくなりました。Method A～D の完全な例は PC の例（§6.3.5.9.3）に残っており、ChatGPT、Claude、Gemini の指示文にも対応表が残っています。
- **未確認**：v1.6 パッケージは各プラットフォームでのデプロイ確認をまだ行っていません。Claude パッケージは合計約 134 万トークンで、v1.5 より約 3.4% 増えているため、Claude Projects にすべて収まるかを確認する必要があります。

"""),
}
for lang, (anchor, block) in KL.items():
    edit(f"KNOWN_LIMITATIONS.{lang}.md", [("release: v1.5\n", "release: v1.6\n"), (anchor, block + anchor)])

# ---- KB_VERSIONS.json ----
kb = {
    "note": "Knowledge base version per bundle (v1.6 candidate). All four bundles were regenerated from kb-2026.11.28 and include the 194 files revised since v1.4.",
    "claude": {"deployment": "Claude Projects (classic)", "kb": "kb-2026.11.28 (2026-11-28)"},
    "chatgpt": {"deployment": "ChatGPT Projects", "kb": "kb-2026.11.28 (2026-11-28)"},
    "gemini": {"deployment": "Gemini Skills (sdtm-pedia)",
               "kb": "kb-2026.11.28 (2026-11-28) for reference files 01-03; 04_business_scenarios_and_cross_domain.md is hand-written and carried over from v1.5"},
    "notebooklm": {"deployment": "Gemini Notebook (formerly NotebookLM)", "kb": "kb-2026.11.28 (2026-11-28)"},
    "unpublished": json.loads((R / "self_deploy/KB_VERSIONS.json").read_text())["unpublished"],
}
(R / "self_deploy/KB_VERSIONS.json").write_text(json.dumps(kb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote KB_VERSIONS.json")
