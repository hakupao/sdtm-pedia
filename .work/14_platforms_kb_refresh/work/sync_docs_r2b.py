# -*- coding: utf-8 -*-
"""第二轮补: README 三语 / Gemini 教程三语 / KB_VERSIONS.json 中 "04 沿用 v1.5" 的过时说法 (一次性; 断言原文)."""
R = 'releases/v1.6/'
P = [
    ('README.en.md', "the Gemini business scenario file is hand-written and carried over from v1.5.",
     "the Gemini business scenario file is hand-written and was revised in full against the knowledge base."),
    ('README.ja.md', "Gemini の業務シナリオファイルは手作業で作成したもので、v1.5 のものを引き続き使用しています。",
     "Gemini の業務シナリオファイルは手作業で作成したもので、ナレッジベースと照合して全面改訂しました。"),
    ('README.zh.md', "Gemini 的业务场景文件为人工编写，沿用 v1.5。",
     "Gemini 的业务场景文件为人工编写，已对照知识库全文修订。"),
    ('self_deploy/gemini/tutorial.en.md', "`04_business_scenarios_and_cross_domain.md` is hand-written and carried over from v1.5.",
     "`04_business_scenarios_and_cross_domain.md` is hand-written and was revised in full against the knowledge base for v1.6."),
    ('self_deploy/gemini/tutorial.ja.md', "`04_business_scenarios_and_cross_domain.md` は手作業で作成したもので、v1.5 のものを引き続き使用しています。",
     "`04_business_scenarios_and_cross_domain.md` は手作業で作成したもので、v1.6 でナレッジベースと照合して全面改訂しました。"),
    ('self_deploy/gemini/tutorial.zh.md', "`04_business_scenarios_and_cross_domain.md` 为人工编写，沿用 v1.5 版本。",
     "`04_business_scenarios_and_cross_domain.md` 为人工编写，v1.6 已对照知识库全文修订。"),
    ('self_deploy/KB_VERSIONS.json', "04_business_scenarios_and_cross_domain.md is hand-written and carried over from v1.5",
     "04_business_scenarios_and_cross_domain.md is hand-written, revised in full against kb-2026.11.28"),
]
for f, a, b in P:
    s = open(R + f, encoding='utf-8').read()
    assert s.count(a) == 1, (f, a[:40])
    open(R + f, 'w', encoding='utf-8').write(s.replace(a, b))
print('ok')
