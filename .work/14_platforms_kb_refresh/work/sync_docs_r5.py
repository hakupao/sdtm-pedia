#!/usr/bin/env python3
"""第三轮 (2026-12-18 平台实测后): Claude 09 保留 PC Method A-D 小标题; 实测结论写进 CHANGELOG / KNOWN_LIMITATIONS 三语.
每处先断言原文恰出现 1 次再替换. 用法 (仓库根): python3 sync_docs_r5.py
"""
from pathlib import Path
R = Path("releases/v1.6")
CL_EN = [
    ("and the MB and PC (§6.3.5.9.3, Methods A–D) examples now carry their example headings.",
     "and the MB and PC (§6.3.5.9.3) examples now carry their example headings. The PC Method A–D subheadings above each RELREC table are also kept "
     "(the first v1.6 candidate dropped them; found in platform testing and fixed in the extraction script)."),
    ("- The v1.6 bundles have not yet been deployed and tested on the platforms.",
     "- Platform test (2026-12-18): four test questions on each of the four platforms, 16/16 correct. The Claude bundle uses 80% of the Claude Projects capacity (v1.5: 77%). "
     "The Claude Method A–D subheading fix (+224 tokens, file 09 only) was made after this test."),
]
CHANGES = {
    "CHANGELOG.en.md": CL_EN,
    "CHANGELOG.md": CL_EN,
    "CHANGELOG.zh.md": [
        ("MB 和 PC（§6.3.5.9.3，Method A–D）的示例也带上了示例标题。",
         "MB 和 PC（§6.3.5.9.3）的示例也带上了示例标题。PC 各 RELREC 表上方的 Method A–D 小标题也已保留（v1.6 第一版候选丢了这些小标题，平台实测时发现，已在抽取脚本中修复）。"),
        ("- v1.6 包尚未在各平台部署实测。",
         "- 平台实测（2026-12-18）：四个平台各 4 题，16/16 全对。Claude 包占 Claude Projects 容量的 80%（v1.5 为 77%）。Claude 的 Method A–D 小标题修复（只改 09 号文件，+224 tokens）在这次实测之后。"),
    ],
    "CHANGELOG.ja.md": [
        ("MB と PC（§6.3.5.9.3、Method A～D）の例にも例の見出しが付きました。",
         "MB と PC（§6.3.5.9.3）の例にも例の見出しが付きました。PC の各 RELREC 表の上にある Method A～D の小見出しも残るようになりました（v1.6 の最初の候補ではこの小見出しが欠落しており、プラットフォームでの確認時に見つかったため、抽出スクリプトで修正しました）。"),
        ("- v1.6 パッケージは各プラットフォームでのデプロイ確認をまだ行っていません。",
         "- プラットフォームでの確認（2026-12-18）：4 つのプラットフォームでそれぞれ 4 問を確認し、16 問すべて正解でした。Claude パッケージは Claude Projects の容量の 80% を使用します（v1.5 は 77%）。Claude の Method A～D 小見出しの修正（ファイル 09 のみ、+224 トークン）はこの確認の後に行いました。"),
    ],
    "KNOWN_LIMITATIONS.en.md": [
        ("- **Not yet tested**: the v1.6 bundles have not been deployed and checked on the platforms. The Claude bundle is about 1.34 million tokens, about 3.4% more than v1.5; whether it fits in Claude Projects still needs to be confirmed.",
         "- **Platform test (2026-12-18)**: the v1.6 bundles answered four test questions correctly on each of the four platforms (16/16). The Claude bundle (about 1.34 million tokens, 3.4% more than v1.5) uses 80% of the Claude Projects capacity. "
         "In Gemini, \"Replace skill\" failed twice with an upload error; deleting the old skill and creating it again worked. The skill list updates slowly after creating a skill: wait and refresh instead of creating it a second time."),
    ],
    "KNOWN_LIMITATIONS.zh.md": [
        ("- **未实测**：v1.6 包尚未在各平台部署验证。Claude 包合计约 134 万 tokens，比 v1.5 增加约 3.4%，需在 Claude Projects 中确认能否全部装入。",
         "- **平台实测（2026-12-18）**：v1.6 包在四个平台各答 4 题，16/16 全对。Claude 包（约 134 万 tokens，比 v1.5 多约 3.4%）占 Claude Projects 容量的 80%。"
         "Gemini 中「替换技能」连续两次报上传错误，改为删除旧技能后重新创建即可；创建后技能列表更新较慢，应等待并刷新，不要重复创建。"),
    ],
    "KNOWN_LIMITATIONS.ja.md": [
        ("- **未確認**：v1.6 パッケージは各プラットフォームでのデプロイ確認をまだ行っていません。Claude パッケージは合計約 134 万トークンで、v1.5 より約 3.4% 増えているため、Claude Projects にすべて収まるかを確認する必要があります。",
         "- **プラットフォームでの確認（2026-12-18）**：v1.6 パッケージは 4 つのプラットフォームでそれぞれ 4 問の確認問題に正しく回答しました（16/16）。Claude パッケージ（約 134 万トークン、v1.5 より約 3.4% 増）は Claude Projects の容量の 80% を使用します。"
         "Gemini では「スキルを置き換え」が 2 回続けてアップロードエラーになりました。古いスキルを削除して作成し直すと成功します。作成後はスキル一覧の更新が遅いため、もう一度作成せずに、待ってから再読み込みしてください。"),
    ],
}
for fn, pairs in CHANGES.items():
    p = R / fn
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert s.count(old) == 1, (fn, old[:60], s.count(old))
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")
    print("updated", fn, len(pairs))
