# -*- coding: utf-8 -*-
"""收尾: 修正过期指针 (PROGRESS / _progress / RETRO §4), REPORT §5 补遗留项, §7 标注每行的运行提交, 记录指令文件大小. 断言原文恰好 1 次."""
D = '.work/14_platforms_kb_refresh/'
E = {
 'docs/PROGRESS.md': [
  ("主人决定 v1.6 是否发布及 Gemini 04 专项修订 (`.work/14_platforms_kb_refresh/RETROSPECTIVE.md` §4)",
   "主人决定 v1.6 是否发布 (`.work/14_platforms_kb_refresh/REPORT.md` §5)"),
 ],
 D+'_progress.json': [
  ('"owner decisions: release v1.6 / merge site commit / Claude context fit (REPORT.md §7)"',
   '"owner decisions: release v1.6 / merge site commit / Claude context fit (REPORT.md §5)"'),
 ],
 D+'RETROSPECTIVE.md': [
  ("6. 本机 Playwright 浏览器: 是否装 chromium 1217。\n",
   "6. 本机 Playwright 浏览器: 是否装 chromium 1217。\n\n> 第二轮已由协调方裁定 (bot 受托代裁): 上面第 2、4、5、6 条已完成, 见 §5 和 `REPORT.md` §6; 仍待主人的是第 1、3 条 (`REPORT.md` §5)。\n"),
 ],
 D+'REPORT.md': [
  ("2. Claude Context 实测是否超限; 超限时是否删 13a/13c。\n",
   "2. Claude Context 实测是否超限; 超限时是否删 13a/13c。\n3. (遗留, 可选) NotebookLM 上传文件 42 (`42_req_variables_audit.md`, 2026-04 审计) 仍写「176 个 Req 变量 / ∅ gap」; KB 共 186 个 Req 变量名, 另 10 个只在 TA/TE/TV/SV/SM/OI/RELREC 中为 Req。指令已写明这一点并以 spec 为准, 上传文件本身未改。是否在 KNOWN_LIMITATIONS 三语补一句, 由主人决定 (改了要重建 ZIP)。\n"),
  ("| ChatGPT validator | `validate_chatgpt_stage.py --stage all` (沙箱) | rc=0, 9/9 (V5 为 WARN) |",
   "| ChatGPT validator | `validate_chatgpt_stage.py --stage all` (沙箱) | rc=0, 9/9 (V5 为 WARN); `21192d16` 之后上传文件未变, 只改了指令与 04, 收尾时重跑仍 rc=0 |\n| 指令文件大小 | `python3 -c \"print(len(open(f).read()))\"` | ChatGPT 6,254 字符、NotebookLM 8,355 字符、Claude 10,305 字符、Gemini SKILL.md 299 行 / 5,965 tokens; 第七轮前后各增 12 / 257 / 86 / 191 字符。常见上限 (ChatGPT 8,000 字符、NotebookLM 10,000 字符、SKILL.md 建议 < 500 行) 未在本仓核实, 以实测为准 |"),
 ],
}
for f, reps in E.items():
    s = open(f, encoding='utf-8').read()
    for a, b in reps:
        assert s.count(a) == 1, (f, a[:60])
        s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
print('ok')
