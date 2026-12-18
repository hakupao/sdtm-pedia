#!/usr/bin/env python3
"""S7 站点内容切到 releases/v1.6 (下载链接 downloads.json 保持 v1.5, 不动). 断言后替换; 仓库根执行; 只跑一次.
合入时机: 应与 v1.6 发布一起 (见 PLAN §5); 单独合入时, 平台页提示已写明「下载仍为 v1.5 (2026-05 版知识库)」.
"""
import json
from pathlib import Path

W = Path("web/src")


def edit(rel, pairs):
    p = W / rel
    s = p.read_text(encoding="utf-8")
    for old, new, *n in pairs:
        want = n[0] if n else 1
        got = s.count(old)
        assert got == want, f"{rel}: expected {want}x {old[:70]!r}, found {got}"
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print(f"edited {rel} ({len(pairs)})")


edit("content.config.ts", [("path.resolve('../releases/v1.5')", "path.resolve('../releases/v1.6')"),
                           ("// releases/v1.5/self_deploy/", "// releases/v1.6/self_deploy/")])
edit("layouts/DocsLayout.astro", [("render the v1.5 bundle docs", "render the v1.6 bundle docs")])

UI = {
    "zh": [("本页为多平台部署包 v1.5 的随包文档（2026-12-10 更新）", "本页为多平台部署包 v1.6 候选版的随包文档（2026-12-18 更新）"),
           ("四种方式的部署资料仍为 2026-05 版（Gemini 为 05-20，其余为 05-22），尚未包含 2026-11-28 的知识库补修。",
            "v1.6 候选版的部署资料已按 2026-11-28 版知识库（kb-2026.11.28）重新生成；下方下载链接目前仍为 v1.5 发布包（2026-05 版知识库），v1.6 发布后更新。")],
    "en": [("documentation shipped with the v1.5 platform deployment bundles (updated 2026-12-10)",
            "documentation shipped with the v1.6 candidate platform deployment bundles (updated 2026-12-18)"),
           ("The material for all four options is still from May 2026 (Gemini 05-20, the others 05-22), without the 2026-11-28 knowledge base repair.",
            "The v1.6 candidate material was regenerated from the knowledge base as of 2026-11-28 (kb-2026.11.28); the download links below still point to the v1.5 release (knowledge base of May 2026) and will be updated when v1.6 is released.")],
    "ja": [("このページは v1.5 マルチプラットフォーム配布パッケージに同梱の文書（2026-12-10 更新）",
            "このページは v1.6 候補版マルチプラットフォーム配布パッケージに同梱の文書（2026-12-18 更新）"),
           ("4 つの方法の資料は 2026 年 5 月版（Gemini は 05-20、その他は 05-22）のままで、2026-11-28 のナレッジベース補修は反映されていません。",
            "v1.6 候補版の資料は 2026-11-28 時点のナレッジベース（kb-2026.11.28）から再生成しています。下のダウンロードリンクは現在も v1.5 リリース（2026 年 5 月版のナレッジベース）を指しており、v1.6 の公開時に更新します。")],
}
for lang, pairs in UI.items():
    edit(f"i18n/ui.{lang}.json", pairs)
    json.loads((W / f"i18n/ui.{lang}.json").read_text())  # still valid JSON

edit("i18n/landing.ts", [("共四种方式（v1.5）", "共四种方式（v1.6）"), ("four options across Claude, ChatGPT and Gemini (v1.5)", "four options across Claude, ChatGPT and Gemini (v1.6)"),
                         ("の 4 つの方法（v1.5）", "の 4 つの方法（v1.6）")])

KB = {"zh": ("知识库 2026-11-28 版（kb-2026.11.28）"), "en": "Knowledge base 2026-11-28 (kb-2026.11.28)", "ja": "ナレッジベース 2026-11-28 版（kb-2026.11.28）"}
edit("data/platforms.json", [
    ('"zh": "知识库 2026-05-22 版（未含 11-28 补修）"', f'"zh": "{KB["zh"]}"', 3),
    ('"en": "Knowledge base 2026-05-22 (without the 11-28 repair)"', f'"en": "{KB["en"]}"', 3),
    ('"ja": "ナレッジベース 2026-05-22 版（11-28 の補修は未反映）"', f'"ja": "{KB["ja"]}"', 3),
    ('"zh": "知识库 2026-05-20 版（未含 11-28 补修）"', f'"zh": "{KB["zh"]}"'),
    ('"en": "Knowledge base 2026-05-20 (without the 11-28 repair)"', f'"en": "{KB["en"]}"'),
    ('"ja": "ナレッジベース 2026-05-20 版（11-28 の補修は未反映）"', f'"ja": "{KB["ja"]}"'),
])
edit("data/compare-dimensions.json", [
    ('"zh": "部署资料（v1.5）"', '"zh": "部署资料（v1.6）"'), ('"en": "Deployed material (v1.5)"', '"en": "Deployed material (v1.6)"'),
    ('"ja": "デプロイ資料（v1.5）"', '"ja": "デプロイ資料（v1.6）"'),
    ("19 个文件 · 4.6 MB", "19 个文件 · 4.7 MB"), ("19 files · 4.6 MB", "19 files · 4.7 MB"), ("19 ファイル · 4.6 MB", "19 ファイル · 4.7 MB"),
    ("9 个文件 · 9.3 MB", "9 个文件 · 9.5 MB"), ("9 files · 9.3 MB", "9 files · 9.5 MB"), ("9 ファイル · 9.3 MB", "9 ファイル · 9.5 MB"),
    ("SKILL.md · 2.2 MB", "SKILL.md · 2.4 MB", 3),
    ("42 个来源 · 9.4 MB", "42 个来源 · 9.6 MB"), ("42 sources · 9.4 MB", "42 sources · 9.6 MB"), ("42 ソース · 9.4 MB", "42 ソース · 9.6 MB"),
    ('"zh": "2026-05-22（未含 11-28 补修）"', '"zh": "2026-11-28（kb-2026.11.28）"', 3),
    ('"en": "2026-05-22 (without the 11-28 repair)"', '"en": "2026-11-28 (kb-2026.11.28)"', 3),
    ('"ja": "2026-05-22（11-28 の補修は未反映）"', '"ja": "2026-11-28（kb-2026.11.28）"', 3),
    ('"zh": "2026-05-20（未含 11-28 补修）"', '"zh": "2026-11-28（kb-2026.11.28）"'),
    ('"en": "2026-05-20 (without the 11-28 repair)"', '"en": "2026-11-28 (kb-2026.11.28)"'),
    ('"ja": "2026-05-20（11-28 の補修は未反映）"', '"ja": "2026-11-28（kb-2026.11.28）"'),
])
edit("data/platform-metrics.ts", [
    ("// Deployed bundle: releases/v1.4/self_deploy/<platform>/uploads/ (file count; NotebookLM excludes\n//   MANIFEST.md) and BUILD_MANIFEST.json platforms.*.size_approx.",
     "// Deployed bundle: releases/v1.6/self_deploy/<platform>/uploads/ (file count; NotebookLM excludes\n//   MANIFEST.md); sizes in MiB from .work/14_platforms_kb_refresh/evidence/step_04_limits.md."),
    ("files: number; // files (NotebookLM: sources) in the v1.4 upload set", "files: number; // files (NotebookLM: sources) in the v1.6 upload set"),
    ("files: 19, sizeMB: 4.6 }", "files: 19, sizeMB: 4.7 }"), ("files: 9, sizeMB: 9.3 }", "files: 9, sizeMB: 9.5 }"),
    ("files: 4, sizeMB: 2.2 }", "files: 4, sizeMB: 2.4 }"), ("files: 42, sizeMB: 9.4 }", "files: 42, sizeMB: 9.6 }"),
])
edit("i18n/metrics.ts", [
    ("bundle: '部署资料（v1.4）'", "bundle: '部署资料（v1.6）'"), ("bundle: 'Deployed material (v1.4)'", "bundle: 'Deployed material (v1.6)'"),
    ("bundle: 'デプロイ資料（v1.4）'", "bundle: 'デプロイ資料（v1.6）'"),
    ("v1.5 的新部署方式未重新运行测试集。", "v1.5 起采用的部署方式未重新运行测试集。"),
    ("The v1.5 deployment methods have not been re-run on the test set.", "The deployment methods used since v1.5 have not been re-run on the test set."),
    ("v1.5 の新しいデプロイ方法ではテストセットを再実行していません。", "v1.5 以降のデプロイ方法ではテストセットを再実行していません。"),
    ("部署资料取自 v1.4 发布包，体积为四舍五入后的约数；v1.5 中这四个平台的知识文件与 v1.4 逐字节一致。",
     "部署资料取自 v1.6 候选包（按 2026-11-28 版知识库重新生成），体积为四舍五入后的约数；上述测试均在 v1.4 资料上进行。"),
    ("Deployed material is taken from the v1.4 release bundles; sizes are rounded approximations. In v1.5 the knowledge files for these four platforms are byte-identical to v1.4.",
     "Deployed material is taken from the v1.6 candidate bundles (regenerated from the knowledge base as of 2026-11-28); sizes are rounded approximations. The tests above were run on the v1.4 material."),
    ("デプロイ資料は v1.4 リリースパッケージに基づき、サイズは四捨五入した概数です。v1.5 ではこの 4 プラットフォームのナレッジファイルは v1.4 とバイト単位で同一です。",
     "デプロイ資料は v1.6 候補版パッケージ（2026-11-28 時点のナレッジベースから再生成）に基づき、サイズは四捨五入した概数です。上記のテストはいずれも v1.4 の資料で実施しました。"),
])
