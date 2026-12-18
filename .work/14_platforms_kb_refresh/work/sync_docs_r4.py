# -*- coding: utf-8 -*-
R='releases/v1.6/'
EN=("the AEDECOD Role example in the ChatGPT and Claude instructions (Synonym Qualifier).",
 "the AEDECOD Role example in the ChatGPT and Claude instructions (Synonym Qualifier). The Gemini skill also gives the BSTEST codelist (C124299) and the 40-character label limit of XPT v5. The NotebookLM instructions now say that bucket 42 lists 176 of the 186 Req variable names, that STUDYID is in all 63 domains, that Day 1 is the date of RFSTDTC, that the LBNRIND codelist is C78736, and that VISITNUM is Expected in most domains. The Claude instructions now name the two example codelists correctly (C65047 Laboratory Test Code, C67154 Laboratory Test Name) instead of calling them MedDRA.")
ZH=("以及 ChatGPT 和 Claude 指令中 AEDECOD 的 Role 示例（Synonym Qualifier）。",
 "以及 ChatGPT 和 Claude 指令中 AEDECOD 的 Role 示例（Synonym Qualifier）。Gemini skill 还补正了 BSTEST 的 codelist（C124299）和 XPT v5 的 label 上限（40 字符）。NotebookLM 指令改为：bucket 42 只列出 186 个 Req 变量名中的 176 个；STUDYID 在全部 63 个域中；Day 1 是 RFSTDTC 当天；LBNRIND 的 codelist 是 C78736；VISITNUM 在多数域中为 Expected。Claude 指令中两个示例 codelist 的名称已改正（C65047 Laboratory Test Code、C67154 Laboratory Test Name），不再称其为 MedDRA。")
JA=("ChatGPT と Claude の指示文にある AEDECOD の Role の例（Synonym Qualifier）。",
 "ChatGPT と Claude の指示文にある AEDECOD の Role の例（Synonym Qualifier）。Gemini skill では BSTEST の codelist（C124299）と XPT v5 の label 上限（40 文字）も修正しました。NotebookLM の指示文は、bucket 42 には Req 変数名 186 個のうち 176 個しか載っていないこと、STUDYID は 63 ドメインすべてにあること、Day 1 は RFSTDTC の日であること、LBNRIND の codelist は C78736 であること、VISITNUM は多くのドメインで Expected であることを記すよう改めました。Claude の指示文では、例に挙げた 2 つの codelist の名前を正しく記しました（C65047 Laboratory Test Code、C67154 Laboratory Test Name。MedDRA ではありません）。")
for f,(a,b) in [('CHANGELOG.md',EN),('CHANGELOG.en.md',EN),('CHANGELOG.zh.md',ZH),('CHANGELOG.ja.md',JA)]:
    s=open(R+f,encoding='utf-8').read(); assert s.count(a)==1,f
    open(R+f,'w',encoding='utf-8').write(s.replace(a,b))
print('ok')
