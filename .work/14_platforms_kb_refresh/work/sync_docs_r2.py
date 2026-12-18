# -*- coding: utf-8 -*-
"""第二轮 (S10-S12) 文档同步: CHANGELOG 四份、KNOWN_LIMITATIONS / PLATFORM_COMPARISON 三语. 每处断言原文恰好出现 1 次.
用法 (仓库根): python3 .work/14_platforms_kb_refresh/work/sync_docs_r2.py
一次性脚本: 运行后又用 sed 把 200 / 54,812 改为第六轮后的 206 / 55,504 (见 worklog); 已执行, 不可重跑."""
R = 'releases/v1.6/'


def rep(f, pairs):
    s = open(R + f, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, a[:60])
        s = s.replace(a, b)
    open(R + f, 'w', encoding='utf-8').write(s)


def line16(f):
    return open(R + f, encoding='utf-8').read().split('\n')[15]


EDITS = '`.work/14_platforms_kb_refresh/evidence/step_10_g04_edits.md`'
AUDITS = '`.work/14_platforms_kb_refresh/evidence/step_10_audit*.md`'

en = [
    ("file 04 is hand-written, 3 lines corrected", "file 04 is hand-written, fully revised against the knowledge base"),
    ("so it is no longer in the bundles; the instructions keep the mapping.",
     "so it is no longer in the bundles. The ChatGPT, Claude and Gemini instructions keep a four-line Method A–D summary, "
     "which now restates the method headings of the PC worked examples (§6.3.5.9.3) instead of citing the removed table.\n"
     "- Gemini file 04 (hand-written business scenarios) was revised in full against the knowledge base: the domain "
     "quick-reference table (§8) was regenerated from the domain specifications (64 rows), and 200 further statements were "
     "corrected, including Core designations, variable and dataset names that do not exist or break naming rules, domain "
     "names, counts, RELREC and SUPP-- rules, source pointers and codelist names. Every correction is listed with its "
     f"knowledge base source in {EDITS}. The Gemini skill instructions now give the file's current size (54,812 tokens) "
     "and two corrected section pointers."),
    ("In the hand-written Gemini file 04, three statements in the PC–PP RELREC section were corrected (a source pointer, "
     "the Method D row count, and the methods that use PPGRPID); other known errors in that file that date from earlier "
     "releases are not fixed in this version. See `.work/14_platforms_kb_refresh/evidence/step_06_audit.md`.",
     "See `.work/14_platforms_kb_refresh/evidence/step_06_audit.md`.\n"
     "- Gemini file 04: each round of corrections was checked line by line by an independent reviewer against the "
     "knowledge base, together with a fresh scan of the whole file for the same kinds of error, until no errors or "
     f"omissions remained. See {AUDITS}.\n"
     "- Tooling only (no bundle change): the 2026-04 per-file token budgets in the ChatGPT validator are now warnings; "
     "only the platform limit (2 million tokens per text file) fails the check."),
]
for f in ['CHANGELOG.md', 'CHANGELOG.en.md']:
    rep(f, en)

rep('CHANGELOG.zh.md', [
    ("文件 04 为人工编写，修正 3 处", "文件 04 为人工编写，已对照知识库全文修订"),
    ("各包中也不再包含该表；指令中仍保留该对照。",
     "各包中也不再包含该表。ChatGPT、Claude 和 Gemini 的指令保留了 Method A–D 的四行对照，现改为复述 PC 示例（§6.3.5.9.3）"
     "中各方法的标题，不再引用已删除的表。\n"
     "- Gemini 文件 04（人工编写的业务场景）对照知识库全文修订：§8 域速查表按各域 spec 重新生成（64 行），另修正 200 处表述，"
     "涉及 Core 属性、不存在或不合命名规则的变量名和数据集名、域名、计数、RELREC 和 SUPP-- 规则、来源指针、codelist 名称。"
     f"每处修正及其知识库出处见 {EDITS}。Gemini skill 指令同步更新了该文件的 token 数（54,812）和 2 处章节指针。"),
    ("人工编写的 Gemini 文件 04 的 PC–PP RELREC 一节修正了 3 处：来源指针、Method D 行数算法、使用 PPGRPID 的方法。"
     "该文件中以前版本遗留的其他已知错误，本版未修正。结果见 `.work/14_platforms_kb_refresh/evidence/step_06_audit.md`。",
     "结果见 `.work/14_platforms_kb_refresh/evidence/step_06_audit.md`。\n"
     f"- Gemini 文件 04：每一轮修正都由独立审阅者对照知识库逐条复核，并对全文重新扫描同类错误，直到没有错误和遗漏。见 {AUDITS}。\n"
     "- 仅工具（包内容不变）：ChatGPT 校验脚本中 2026-04 设的单文件 token 预算改为警告，只有超过平台上限"
     "（单个文本文件 200 万 tokens）才判不通过。"),
])

rep('CHANGELOG.ja.md', [
    ("ファイル 04 は手作業で作成、3 か所を修正", "ファイル 04 は手作業で作成、ナレッジベースと照合して全面改訂"),
    ("各パッケージにも含まれなくなりました。指示文には対応表が残っています。",
     "各パッケージにも含まれなくなりました。ChatGPT、Claude、Gemini の指示文には Method A～D の 4 行の対応が残っていますが、"
     "PC の例（§6.3.5.9.3）にある各方法の見出しを言い換えたものに改め、削除された表は参照しなくなりました。\n"
     "- Gemini のファイル 04（手作業で作成した業務シナリオ）をナレッジベースと照合して全面改訂しました。§8 のドメイン早見表は"
     "各ドメインの spec から作り直し（64 行）、ほかに 200 か所の記述を修正しました（Core 区分、存在しない変数名・データセット名や"
     "命名規則に反する名前、ドメイン名、件数、RELREC と SUPP-- の規則、参照先、コードリスト名）。修正箇所とナレッジベース上の"
     f"出典は {EDITS} を参照してください。Gemini skill の指示文では、このファイルのトークン数（54,812）と 2 か所の参照先を更新しました。"),
    ("手作業で作成した Gemini のファイル 04 では、PC–PP の RELREC の節で 3 か所（参照先、Method D の行数の数え方、"
     "PPGRPID を使う方法）を修正しました。このファイルに以前のバージョンから残っているその他の既知の誤りは、本バージョンでは"
     "修正していません。結果は `.work/14_platforms_kb_refresh/evidence/step_06_audit.md` を参照してください。",
     "結果は `.work/14_platforms_kb_refresh/evidence/step_06_audit.md` を参照してください。\n"
     "- Gemini のファイル 04：修正の各回を独立したレビュー担当者がナレッジベースと 1 件ずつ照合し、同種の誤りがないかファイル"
     f"全体も改めて確認しました。誤りと漏れがなくなるまで繰り返しています。{AUDITS} を参照してください。\n"
     "- ツールのみ（パッケージの内容は変更なし）：ChatGPT の検証スクリプトで 2026-04 に設定したファイルごとのトークン予算は"
     "警告扱いとし、プラットフォームの上限（テキストファイル 1 つあたり 200 万トークン）を超えた場合だけ不合格とします。"),
])

rep('KNOWN_LIMITATIONS.en.md', [
    (line16('KNOWN_LIMITATIONS.en.md'),
     "- **Gemini business scenario file**: `04_business_scenarios_and_cross_domain.md` is hand-written and cannot be "
     "generated from the knowledge base. For v1.6 it was revised in full against the knowledge base (domain table "
     f"regenerated, 200 statements corrected; list in {EDITS}) and checked by an independent reviewer until no errors "
     "remained. It is still a summary written for answering business questions: where it differs from the knowledge "
     "base files (01–03), those files are authoritative."),
    ("(§6.3.5.9.3), The ChatGPT", "(§6.3.5.9.3). The ChatGPT"),
])
rep('KNOWN_LIMITATIONS.zh.md', [
    (line16('KNOWN_LIMITATIONS.zh.md'),
     "- **Gemini 业务场景文件**：`04_business_scenarios_and_cross_domain.md` 为人工编写，不能由知识库自动生成。v1.6 已对照"
     f"知识库全文修订（重新生成域速查表，修正 200 处表述，清单见 {EDITS}），并由独立审阅者复核到没有错误为止。它仍是为回答"
     "业务问题写的摘要：与知识库文件（01–03）不一致时，以知识库文件为准。"),
])
rep('KNOWN_LIMITATIONS.ja.md', [
    (line16('KNOWN_LIMITATIONS.ja.md'),
     "- **Gemini の業務シナリオファイル**：`04_business_scenarios_and_cross_domain.md` は手作業で作成したもので、ナレッジ"
     "ベースから自動生成できません。v1.6 ではナレッジベースと照合して全面改訂し（ドメイン早見表を作り直し、200 か所の記述を"
     f"修正。一覧は {EDITS}）、独立したレビュー担当者が誤りがなくなるまで確認しました。業務上の質問に答えるための要約である"
     "点は変わらないため、ナレッジベースのファイル（01～03）と食い違う場合はそちらを正とします。"),
])

rep('PLATFORM_COMPARISON.en.md', [
    ("the Gemini business scenario file is hand-written and carried over from v1.5 with three corrections (see Known Limitations).",
     "the hand-written Gemini business scenario file was revised in full against the knowledge base (see Known Limitations)."),
])
rep('PLATFORM_COMPARISON.zh.md', [
    ("Gemini 的业务场景文件为人工编写，沿用 v1.5 并修正 3 处（见已知局限）。",
     "Gemini 的业务场景文件为人工编写，已对照知识库全文修订（见已知局限）。"),
])
rep('PLATFORM_COMPARISON.ja.md', [
    ("Gemini の業務シナリオファイルは手作業で作成したもので、v1.5 のものに 3 か所の修正を加えて使用しています（既知の制限を参照）。",
     "手作業で作成した Gemini の業務シナリオファイルは、ナレッジベースと照合して全面改訂しました（既知の制限を参照）。"),
])
print('docs ok')
