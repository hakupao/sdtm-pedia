# 知识库站改版 · 第 3 轮汇报：平台量化比较 (2026-12-10)

> 状态：本地提交，未 push / 部署。`knowledge_base/`、`releases/`、`archive/` 未改动。

## 1. 历史上的量化数据

| 提交 | 内容 | 去向 |
|---|---|---|
| 3cd16a8 | `platforms.json` 每平台 `score` 17 / 16.5 / 16 / 15 + CountUp 动画 | 3a80b70（2026-05-12）删除，理由：公开页不应像内部 QA 报告 |
| 37cef22 / ce4e32d | `compare-dimensions.json` 9 维：容量 1.29M tok / 20 file / 1M tok / 50 source、评测 17/17…、反虚构 强/中/中/极强 | 同上，改为定性文字 |
| fddb369 / a974834 | 比较页筛选 / 卡片重设计 | 保留 |

## 2. 核对结果与处理

| 旧数据 | 核对 | 处理 |
|---|---|---|
| 17 / 16.5 / 16 / 15（/17） | 与 SMOKE_V4 一致；但 Gemini 16 是**修订指令后复测**，首轮 12；且复测指令专门写进了首轮答错的 3 道错误前提题的规则 | 保留并披露首轮 12/17、复测非独立；Gemini 错误前提格不标最高 |
| 分项（核心 10 / 错误前提 3 / 扩展 4） | 按逐题矩阵重算 | 新增，单测保证分项和 = 总分 |
| 分数时效 | 均为 2026-04 指令；v1.4（2026-05）重写指令后未做全量测试 | 新增「v1.4 改版后复查（4 题）」：Claude / ChatGPT / NotebookLM 4/4，Gemini 3/4（其后调整指令，未复测） |
| 1.29M tok | 是 v2.6 的使用量，不是上限，且两处来源数值不一（1,286,161 / 1,336,360） | 删除，改用 v1.4 发布包实测：19 / 9 / 4 个文件、42 个来源；4.6 / 9.3 / 2.2 / 9.4 MB（BUILD_MANIFEST 近似值） |
| 20 file / 1M tok / 50 source/notebook | 平台方规则，仅第三方页面可查，NotebookLM 来源上限已随套餐变化 | 删除「文件数上限」一行，不展示平台方数字 |
| 联网：ChatGPT / Gemini「默认开」 | v1.0 原文 §5：三者均默认关闭、可手动开启 | 更正 |
| 「100% 反虚构」 | 无此口径 | 不恢复 |
| 最弱场景：ChatGPT「长尾术语」 | v1.0 原文为「长表格中段可能遗漏」 | 更正；Claude、Gemini 同步按原文措辞 |
| 来源边界：Gemini「适中」 | v1.0 §6 为「偏强（修订指令后）」 | 更正 |

## 3. 数字 → 来源（在仓库根目录执行）

| 数字 | 命令 |
|---|---|
| 首轮总分、逐题结果 | `sed -n 1053,1092p archive/ai_platforms/SMOKE_V4.md` |
| Gemini 复测 16/17、分项 9.5 / 3 / 3.5 | `sed -n 9,20p archive/ai_platforms/retrospectives/R2_RETROSPECTIVE.md` |
| 复测指令针对错误前提题 | `sed -n 145,192p archive/ai_platforms/gemini_gems/dev/archive/drafts/v6_draft/system_prompt_v6.md` |
| 测试时可联网 | `sed -n 109,112p archive/ai_platforms/SMOKE_V4.md; sed -n 874p archive/ai_platforms/SMOKE_V4.md; sed -n 1142,1146p archive/ai_platforms/SMOKE_V4.md` |
| v1.4 复查 | `sed -n 10,18p .work/07_release_v1_4/b1_sanity/b1_UI_aggregate.md` |
| Gemini 停测、复查后重建未复查 | `python3 -c "import json;d=json.load(open('releases/v1.4/BUILD_MANIFEST.json'));print(d['platforms']['gemini']['sanity_status']);print(d['verification']['phase_q_s2_post_rebuild_recheck'])"` |
| 文件数 / 体积 | `for p in claude chatgpt gemini notebooklm; do ls releases/v1.4/self_deploy/$p/uploads \| grep -v MANIFEST \| wc -l; done; python3 -c "import json;d=json.load(open('releases/v1.4/BUILD_MANIFEST.json'));print({k:v['size_approx'] for k,v in d['platforms'].items()})"` |
| v1.0 联网 / 反虚构 / 最弱场景原文 | `git show 3a80b70^:release/v1.0/PLATFORM_COMPARISON.zh.md` |

## 4. 改动

- 数据：`web/src/data/platform-metrics.ts`（数字 + 来源注释）；文案：`web/src/i18n/metrics.ts`（中日英）。
- 新组件 `PlatformMetrics.astro`：得分条（最高分标 ★）、分项表（行标题 `th scope=row`，★ 附屏幕阅读器文字，全员持平不标）、5 条说明。用于 `/[lang]/platforms/` 与 `/[lang]/compare/`。
- 平台卡片：测试集得分（含进度条、复测标记）+ 部署资料。
- `compare-dimensions.json`：得分、复查、部署资料改为数字；删「文件数上限」；更正联网、最弱场景、来源边界；比较预览 4 行改为 最强场景 / 得分 / 部署资料 / 来源边界。
- `.p-table-wrap` 加 `position: relative`（表内隐藏文字曾撑出手机页面宽度，e2e 抓到）。
- 问答站地址：全仓旧公司域名 → `sdtm.bojiang.org`，全仓 git grep 查无旧域名（提交 70ab3ee）。

## 5. 验证（`cd web`）

- `npm run build`：49 页（不变）。
- `npx vitest run`：14 个文件 64 条通过（新增 `platform-metrics.test.ts`：分项和、比较表字符串与数据源一致、三语说明条数一致）。
- `npx tsc --noEmit -p .`：无错误。
- e2e：28 条通过（新增：平台页卡片 / 得分条 / 分项表；比较页说明与 9 行表；360px 宽两页无横向溢出）。命令同第 2 轮（继承 `playwright.config.ts` 加 `use.channel='chrome'` 的临时配置），运行前先 `lsof -ti:4321 | xargs kill`。

## 6. 截图

`PW_CHANNEL=chrome node qa/redesign-2026-12/round3/shots.mjs qa/redesign-2026-12/round3`（需 preview 在 4321）。
文件名 `{zh,en,ja}_{platforms,compare}_{desktop,mobile}_{light,dark}_{cards,metrics,full}.jpg`，共 60 张，无横向溢出。
整页图（`_full`）中吸顶导航会压在页面中段，是整页截图方式所致，视口图正常。

## 7. 独立审阅（规则 D）

1. `oh-my-claudecode:critic`（opus）：ITERATE。数字三语全部核对一致；要求披露 Gemini 复测指令针对错误前提题（H1）、NotebookLM 失分原因、测试时可联网、Gemini v1.4 复查 3/4、比较表按 v1.0 原文更正、ja 用「デプロイ」及若干无障碍项。已全部修改（8cbdc3d）。
2. `oh-my-claudecode:verifier`（opus）：PASS WITH NITS（建议 APPROVE），0 阻断项。按其意见又修了：说明第 2 条措辞（错误前提一行四家持平，均不标最高）、比较表与预览表的行标题改为 `th scope=row` 并给 ★ 加屏幕阅读器文字、体积注明为约数、本报告来源命令补行号、手机上分项表行标题列变窄、重复 CSS 合并。
