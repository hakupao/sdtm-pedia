# -*- coding: utf-8 -*-
"""S10 收尾 2 的文档同步: 修订计数 206 → 216; "复核到没有错误为止" 改为如实的口径; 补指令一致性修订说明 (一次性; 断言原文)."""
R = 'releases/v1.6/'
SCOPE_EN = "(Core, names, domain names, counts, source pointers and rule statements)"
SCOPE_ZH = "（Core、名称、域名、计数、来源指针和规则性陈述）"
SCOPE_JA = "（Core、名称、ドメイン名、件数、参照先、規則の記述）"
INSTR_EN = (" The instructions were also aligned with the knowledge base: the Gemini skill's AE Expected list (16 variables) "
            "and ARMCD / ARM Core (Expected), its RELREC scope line, and the AEDECOD Role example in the ChatGPT and Claude "
            "instructions (Synonym Qualifier).")
INSTR_ZH = "指令也与知识库对齐：Gemini skill 的 AE Expected 列表（16 个）、ARMCD / ARM 的 Core（Expected）、RELREC 适用范围一行，以及 ChatGPT 和 Claude 指令中 AEDECOD 的 Role 示例（Synonym Qualifier）。"
INSTR_JA = "指示文もナレッジベースに合わせました：Gemini skill の AE Expected 一覧（16 変数）、ARMCD / ARM の Core（Expected）、RELREC の適用範囲の 1 行、ChatGPT と Claude の指示文にある AEDECOD の Role の例（Synonym Qualifier）。"

P = {
    'CHANGELOG.md': [("206 further statements", "216 further statements"),
                     ("until no errors or omissions remained.",
                      f"until a final round found no errors or omissions in the checked categories {SCOPE_EN}."),
                     ("and two corrected section pointers.", "and two corrected section pointers." + INSTR_EN)],
    'CHANGELOG.zh.md': [("另修正 206 处表述", "另修正 216 处表述"),
                        ("直到没有错误和遗漏。", f"直到最后一轮在所查类别{SCOPE_ZH}中没有发现错误和遗漏。"),
                        ("和 2 处章节指针。", "和 2 处章节指针。" + INSTR_ZH)],
    'CHANGELOG.ja.md': [("ほかに 206 か所の記述", "ほかに 216 か所の記述"),
                        ("誤りと漏れがなくなるまで繰り返しています。", f"最終回では、確認した区分{SCOPE_JA}で誤りと漏れは見つかりませんでした。"),
                        ("2 か所の参照先を更新しました。", "2 か所の参照先を更新しました。" + INSTR_JA)],
    'KNOWN_LIMITATIONS.en.md': [("206 statements corrected", "216 statements corrected"),
                                ("checked by an independent reviewer until no errors remained.",
                                 f"checked by an independent reviewer; the final round found no errors in the checked categories {SCOPE_EN}.")],
    'KNOWN_LIMITATIONS.zh.md': [("修正 206 处表述", "修正 216 处表述"),
                                ("并由独立审阅者复核到没有错误为止。", f"并由独立审阅者复核，最后一轮在所查类别{SCOPE_ZH}中未发现错误。")],
    'KNOWN_LIMITATIONS.ja.md': [("206 か所の記述を", "216 か所の記述を"),
                                ("独立したレビュー担当者が誤りがなくなるまで確認しました。",
                                 f"独立したレビュー担当者が確認し、最終回では確認した区分{SCOPE_JA}で誤りは見つかりませんでした。")],
}
P['CHANGELOG.en.md'] = P['CHANGELOG.md']
for f, pairs in P.items():
    s = open(R + f, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, a[:40])
        s = s.replace(a, b)
    open(R + f, 'w', encoding='utf-8').write(s)
print('ok')
