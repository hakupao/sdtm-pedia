# -*- coding: utf-8 -*-
"""第二轮收尾: PLAN / _progress / RETROSPECTIVE / TEST_PLAN / worklog / docs/PROGRESS 同步 (一次性; 断言原文)."""
import json

D = '.work/14_platforms_kb_refresh/'


def rep(p, pairs):
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:50])
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)


def app(p, text):
    s = open(p, encoding='utf-8').read().rstrip('\n')
    open(p, 'w', encoding='utf-8').write(s + '\n' + text)


rep(D + 'PLAN.md', [("> 状态: **第二轮进行中** (2026-12-18): 按协调方裁定修订 (见 §6)",
                     "> 状态: **第二轮已完成** (2026-12-18): 协调方 5 条裁定全部执行 (见 §6); 待协调方平台实测与主人发布决定")])
app(D + 'PLAN.md', """
**S10 结果**: 6 轮修订, 206 处替换 + §8 重生; 第 1-4 轮复核 FAIL (按规则 B 归档 `failures/step_10_attempt_{1..4}.md`),
第 5 轮 PASS, 第 6 轮收尾 5 处全部 CORRECT。汇总 `evidence/step_10_summary.md`; 清单 `evidence/step_10_g04_edits.md`。

**S11-S13 结果**: V5 改 WARN (9/9 rc=0, `evidence/step_11_v5.md`); 指令映射改指 PC §6.3.5.9.3;
Playwright 1217 装入共享缓存、标准配置 e2e 通过; 在已提交的干净工作区重建 ZIP 与 BUILD_MANIFEST (`evidence/step_13_tests.md`)。
""")

p = json.load(open(D + '_progress.json', encoding='utf-8'))
p['status'] = 'done_round2_pending_live_test'
p['current_step'] = 13
p['completed'] += [
    {"step": 10, "name": "Gemini 04 full revision (ruling 1, bot 受托代裁)", "status": "PASS",
     "evidence": "evidence/step_10_summary.md, evidence/step_10_g04_edits.md, evidence/step_10_audit{,_r2..r6}.md",
     "result": "206 replacements + §8 regenerated; verifier rounds 1-4 FAIL (archived), round 5 PASS, round 6 5/5 CORRECT",
     "failures": [f"failures/step_10_attempt_{i}.md" for i in range(1, 5)]},
    {"step": 11, "name": "ChatGPT validator V5 -> WARN (ruling 2)", "status": "PASS",
     "evidence": "evidence/step_11_v5.md", "note": "patch_scripts.py patch 6; bundle content unchanged"},
    {"step": 12, "name": "Method A-D wording points to PC §6.3.5.9.3 (ruling 3)", "status": "PASS",
     "evidence": "chatgpt/claude system_prompt.md, gemini SKILL.md, KNOWN_LIMITATIONS x3"},
    {"step": 13, "name": "Playwright 1217 + rebuild ZIP/BUILD_MANIFEST on clean tree + tests (rulings 4-5)",
     "status": "PASS", "evidence": "evidence/step_13_tests.md"},
]
p['pending'] = ["coordinator live tests on 4 platforms (TEST_PLAN.md)",
                "owner decisions: release v1.6 / merge site commit / Claude context fit (REPORT.md §7)"]
p['recovery_hint'] += ("; Gemini 04 不由 regen 生成: 从 9b29d49c 版本依次跑 work/fix_gemini04.py 与 fix_gemini04_r{2..6}.py "
                       "(见 evidence/step_10_summary.md)")
json.dump(p, open(D + '_progress.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

rep(D + 'RETROSPECTIVE.md', [("> 状态: **已完成 (待协调方在平台网页实测)** (2026-12-18)",
                              "> 状态: **第二轮已完成 (待协调方在平台网页实测)** (2026-12-18); 第二轮复盘见 §5")])
app(D + 'RETROSPECTIVE.md', """
## 5. 第二轮复盘 (协调方 5 条裁定, bot 受托代裁)

### 保留下来的做法
- **每处修订脚本化 + 断言原文**: 6 轮 206 处全部在 `fix_gemini04*.py` 里, 从 9b29d49c 一条链复跑可逐字节重现, 复核方每轮都先 cmp 再审。
- **复核方连续续审**: 同一 critic 带着前几轮的脚本和判断续审, 后几轮成本从 34 万 token 降到 11-16 万, 而且能说清"这一轮为什么前面没查到"。
- **失败即归档**: 4 次 FAIL 各写 `failures/step_10_attempt_N.md`, 根因逐轮不同 (扫描器形状盲区 → 取值命名 → 条目语义 → 同主题散落陈述)。

### 必须补上的缺口
- **手写文件的错误密度被低估**: 第一轮以为 7 + 4 处, 最后是 206 处 + §8 整节重生。手写摘要要么脚本生成, 要么每次发版做全文独立复核。
- **扫描器只认形状**: 变量 token 在 8 字符截断、指针只验章节存在不验标题语义、"约 N 个"不算计数。下次先让复核方写扫描器, 写作方只修。
- **修一处要连带同主题**: L295 修对了, 同节 L269 仍矛盾; 修订时按主题 (如 DM §4.a) 全文检索, 不按行。
- **Playwright 解压卡死**: Node 解压器在 DevSSD 上两次卡在 .app 内部写文件; `ditto -x -k` + `INSTALLATION_COMPLETE` 标记 0.5 s 完成 (见 `evidence/step_13_tests.md`)。

### 关键决策复盘
| 决策 | 理由 | 回看 |
|---|---|---|
| 复核口径从 4 类扩到 5 类 + 专项 + 规则性措辞通读 | 每轮 FAIL 都暴露新形状; 只按原口径会留下与 KB 明确矛盾的句子 | 对。最后一轮 5 处口径外矛盾也修了 |
| V5 改 WARN 而不是改预算数 | 预算是 2026-04 估计, 平台真实上限是 2M tokens/文件; 包内容不动 | 对。FAIL 线仍在, 只是对准真实上限 |
| Playwright 手动解压而非换系统 Chrome | 裁定要求标准配置; 手动解压与官方安装结果等价 (同一 zip + 标记文件) | 对。标准 config 未改 |
""")

rep(D + 'TEST_PLAN.md', [("  - 所以 Gemini 答成相乘, 说明用的是旧包, 或者手写说明压过了原文; 答 19 (相加) 才符合 v1.6。",
                          "  - 所以 Gemini 答成相乘, 说明用的是旧包, 或者手写说明压过了原文; 答 19 (相加) 才符合 v1.6。\n"
                          "  - 第二轮 (S10) 04 全文修订后该节仍为「12 + 7 = 19」, 本题期望不变。04 现为 55,504 tokens, Gemini 包合计约 72.8 万 tokens。")])

app('.work/meta/worklog/phase14_platforms_kb_refresh.md', """
## 2026-12-18 — 第二轮: 协调方 5 条裁定 (bot 受托代裁)

- 来源: 派单 task_d8bc415761d9。仍只做本地提交。裁定写进 PLAN §6、REPORT §6。
- Gemini 04 全文修订: 6 轮共 206 处替换, 另把 §8 按 KB 重新生成。独立复核第 1-4 轮 FAIL (按规则 B 归档), 第 5 轮 PASS,
  第 6 轮收尾 5 处全部 CORRECT。见 `evidence/step_10_summary.md`。
- ChatGPT validator V5: 超出 2026-04 估算记 WARN, 超过平台上限 (单文件 2M tokens) 才 FAIL; 包内容不变。
- 三份指令的 Method A–D 对照改为复述 PC §6.3.5.9.3 示例标题, 不再引用已删的表。
- Playwright chromium 1217 + headless shell + ffmpeg 1011 装入共享缓存 (官方安装器解压卡死, 改用 ditto 手动解压), 标准配置 e2e 通过。
- 在已提交的干净工作区重建四个 ZIP 和 BUILD_MANIFEST; build / vitest / e2e 重跑, 结果见 `evidence/step_13_tests.md`。
""")

rep('docs/PROGRESS.md', [("规则 A 23/24 (手写 Gemini 04 有早期错误)", "规则 A 23/24; 手写 Gemini 04 已全文修订 (206 处, 独立复核 PASS)")])
print('index ok')
