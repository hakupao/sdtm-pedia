# Worklog — 14 四平台包按当前 KB 重生 (v1.6 候选)

> 入口: `.work/14_platforms_kb_refresh/{PLAN,RETROSPECTIVE,TEST_PLAN}.md`; 状态见 `_progress.json`。

## 2026-12-18 — v1.6 候选包完成 (待协调方实测)

- 来源: 协调方派单 (13 阶段后续项「按当前 KB 重生四平台包」)。分支 `hakupao/regen-platform-bundles-kb`, 只做了本地提交。
- 方法:
  - 在仓库外沙箱跑 `archive/ai_platforms/*` 的原脚本。补丁只打在沙箱副本上, 共 5 类, 见 `work/patch_scripts.py`。
  - 先用 v1.4 KB 复现 v1.4 产物: ChatGPT 9/9 逐字节一致, 其余平台差异都能解释。
- 结果 (`releases/v1.6/`):
  - Claude: 19 个文件, 约 134 万 tokens。
  - ChatGPT: 9 个文件, 9.5 MB。
  - Gemini: 5 个文件 (含 SKILL.md)。
  - Notebook: 42 个来源。
  - 四个平台都没超上限; Claude 的 Context 能否装下待网页实测。
- 核对:
  - 原样合并的 809 段与 KB 全部一致。
  - 抓到 5 处静默丢失并修复: 中英骨架、Notes 列、H3 Example、CT 计数等。
  - 规则 A 抽检 24 条: 23 条 CONFIRMED; GE6 (手写 Gemini 04) PARTLY。04 修了 3 处, 其余早期错误交主人。
- 网站: 平台页的版本和数字改为 v1.6, 下载链接仍为 v1.5。build 49 页, vitest 65/65, e2e 31/31; check_links 的 live docs 为 42 (等于基线)。
- 提交:
  - `90823b70` 四包重生
  - `65a0a770` 文档
  - `77e4db99` 网站
  - `c7d80ced` Gemini 04 三处修正 + CHANGELOG / 已知局限
  - `3d4d949d` 抽检、实测清单、RETRO、索引
  - 随后一次小提交: 修正 TEST_PLAN Q4、体积单位、Rule B 追记, 并新增 REPORT.md
- 需主人决定: 见 `RETROSPECTIVE.md` §4。

## 2026-12-18 — 第二轮: 协调方 5 条裁定 (bot 受托代裁)

- 来源: 派单 task_d8bc415761d9。仍只做本地提交。裁定写进 PLAN §6、REPORT §6。
- Gemini 04 全文修订: 7 轮共 216 处替换, 另把 §8 按 KB 重新生成。独立复核第 1-4 轮 FAIL (按规则 B 归档), 第 5 轮 PASS,
  第 6 轮 5 处、第 7 轮 10 处全部 CORRECT。见 `evidence/step_10_summary.md`。
- 四份指令对 KB 全文复核, 改 19 处 (`evidence/step_10_instructions_edits.md`); 复核 r7 FAIL (归档 attempt_7), r8 / r9 PASS。
- ChatGPT validator V5: 超出 2026-04 估算记 WARN, 超过平台上限 (单文件 2M tokens) 才 FAIL; 包内容不变。
- 三份指令的 Method A–D 对照改为复述 PC §6.3.5.9.3 示例标题, 不再引用已删的表。
- Playwright chromium 1217 + headless shell + ffmpeg 1011 装入共享缓存 (官方安装器解压卡死, 改用 ditto 手动解压), 标准配置 e2e 通过。
- 在已提交的干净工作区重建四个 ZIP 和 BUILD_MANIFEST; build / vitest / e2e 重跑, 结果见 `evidence/step_13_tests.md`。

## 2026-12-18 — 第三轮: 平台实测 + Claude 09 修复 (bot 受托代裁)

- 来源: 派单 task_517251dea17e。仍只做本地提交。
- 协调方实测四平台 16/16 (`evidence/step_09_live.md`, 原样提交); Claude 容量 80%; Gemini「替换技能」报错, 删除后重建可绕过。
- 缺陷: Claude 09 无 PC Method A–D 小标题。抽取脚本只认 `###`, 且小标题与表之间的 `- Rows …` 列表会清掉待输出槽位。
  `patch_scripts.py` 补丁 7 修复; 09 只增 14 个 `#####` 小标题 (+224 tokens), 全量核对不变。
- 规则 A 抽检 N=9, 独立 verifier PASS (`evidence/step_14_audit.md`)。ZIP / BUILD_MANIFEST 在 `a7b7ddeb` 上重建 (`0a00568b`)。
- build 49 页、vitest 65/65、e2e 31/31、两个 validator rc=0。
- 待主人: v1.6 发布; 可选修 RS / RELREC / TE 的 h2/h3 标题丢失 (REPORT §5)。


## 2026-12-18 — 发布 v1.6 + 站点上线 (阶段收口)

- 主人授权「修好后直接发布」(派单 task_9e139cee652d): 合入 main、push、v1.6 tag、Release、站点下载切 v1.6。
- 发布前小修 (bot 受托代裁) `ad405612`: Claude 指令 L28/L99/L117 与 ChatGPT L80 改为「Examples 1-3 有 Method A-D, Example 4 只有 A 和 D」(按 KB `domains/PC/examples.md`);
  CHANGELOG / KNOWN_LIMITATIONS / KB_VERSIONS (`65bd3113`) / README 去掉「候选」。未做独立复核 (派单禁子代理), 证据为 KB 小标题 grep。
- 站点 `f6f79753`: downloads.json 切 v1.6, 平台页提示与 archive note 去掉候选, e2e 断言 v1.6 链接。build 49 页、vitest 65/65、e2e 31/31、live docs 42。
- `cd48c78e` BUILD_MANIFEST (干净提交 `65bd3113` 上重建); ZIP 解压与 `git archive` 逐一 `diff -r` 一致。
- push main (745264be..cd48c78e, 快进); 标签 `v1.6` → `cd48c78e`; Release https://github.com/hakupao/sdtm-pedia/releases/tag/v1.6 (4 个 ZIP, 未设 Latest, Latest 仍为 kb-2026.11.28)。
- 线上: Cloudflare Pages check-run success; 三语平台页各 4 个 v1.6 链接; 4 个下载 HTTP 200 且 sha256 = BUILD_MANIFEST。截图与命令见 `.work/14_platforms_kb_refresh/evidence/step_15_release.md`。
- 遗留 (可选): Claude 09/10 h2/h3 分组标题 (RS/RELREC/TE); bucket 42 说明; Claude 09 修复与 Example 4 措辞未上平台复测。
