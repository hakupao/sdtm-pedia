# S15 发布 v1.6 (主人授权「修好后直接发布」, 2026-12-18)

> 派单 task_9e139cee652d。授权范围: 合入 main、push、v1.6 tag、GitHub Release、站点下载切 v1.6 并上线。

## 1. 发布前小修 (bot 受托代裁) — `ad405612`

KB `knowledge_base/domains/PC/examples.md` 小标题 (`grep -n -E '^#+ ' knowledge_base/domains/PC/examples.md`):
Example 1/2/3 各有 Method A/B/C/D (L68-351); Example 4 只有 Method A (L398) 和 Method D (L436)。

| 文件 | 原文 | 新文 |
|---|---|---|
| claude/system_prompt.md L28 | Examples 1-4 with Methods A-D | Examples 1-4: Methods A-D in Examples 1-3, Methods A and D in Example 4 |
| claude/system_prompt.md L99 | Examples 1-4, Methods A/B/C/D | Examples 1-4: Methods A/B/C/D in Examples 1-3, A and D in Example 4 |
| claude/system_prompt.md L117 | Examples 1-4 (§6.3.5.9.3), Methods A/B/C/D | Examples 1-4 (§6.3.5.9.3): Methods A/B/C/D in Examples 1-3, Methods A and D in Example 4 |
| chatgpt/system_prompt.md L80 | (Examples 1-4, Methods A-D) | (Examples 1-4: Methods A-D in Examples 1-3, Methods A and D in Example 4) |

- Gemini SKILL.md L224/L233、Claude L108 只说「Examples 1-4 的 Method A–D 标题」(合指), 不逐例断言, 未改。NotebookLM 指令与各教程无此说法。
- 指令字符数: Claude 10,305 → 10,431; ChatGPT 6,254 → 6,300。
- 同一提交: CHANGELOG 四份 (en/zh/ja/默认) 版本行改为正式版并加一条说明; KNOWN_LIMITATIONS 三语标题去掉「候选」; README{,_CN}.md 指向 `releases/v1.6/`。
  `65bd3113`: KB_VERSIONS.json 去掉 candidate。
- 复核: 本派单禁止子代理, 未做规则 D 独立复核; 证据为上面的 KB 小标题 grep 与逐处原文 → 新文。

## 2. 站点 — `f6f79753`

`downloads.json` tag v1.6 / previousTag v1.5 / 4 个文件名; files 与 sizeMB 取自实际 ZIP (23/13/8/47 个文件, 0.8/1.5/0.6/1.6 MiB);
平台页提示、docs.archive.note、metrics 去掉「候选」; e2e 断言 4 个 v1.6 下载链接。

| 项 | 命令 | 结果 |
|---|---|---|
| 构建 | `cd web && npm ci && npm run build` | rc=0, 49 页 |
| 单元 | `cd web && npx vitest run` | 65/65 |
| e2e | `cd web && CI=1 npx playwright test --reporter=line` | 31/31 |
| 链接 | `python3 tools/check_links.py \| grep 'live docs'` | live docs 42 (= 基线) |

## 3. ZIP 与 BUILD_MANIFEST — `cd48c78e` (= tag v1.6)

`bash tools/build_release.sh v1.6 --skip-jp` 在干净提交 `65bd3113` 上运行; ZIP 先复制到临时目录, 上传的就是这四个。

| ZIP | 字节 | sha256 |
|---|---|---|
| claude_bundle_v1.6.zip | 831,046 | `9e479d4f617578ec872afa53a6d1eaa33c35b988c441a8bded3eeaf88bac2b2e` |
| chatgpt_bundle_v1.6.zip | 1,590,941 | `f65386146d64075de006369cc13189dffeda994d7382d7d3669bee5d44ff84a9` |
| gemini_bundle_v1.6.zip | 578,724 | `cb05f9d4f6b38ef84f1262af90c77b202443a6e0b1251baecf0df1a6e5789c11` |
| notebooklm_bundle_v1.6.zip | 1,679,869 | `aacbf2a3a82e17ff9734f24c03eb92e7609ddb7473f79a9f2952c092d6e2546c` |

逐字节核对: `git archive cd48c78e releases/v1.6/self_deploy | tar -x`, 每个 ZIP 解压后 `diff -r` 对应平台目录 → 四个都一致 (23/13/8/47 个文件); ZIP 内无 BUILD_MANIFEST。
gemini / notebooklm 两个 ZIP 哈希与第三轮相同 (内容与 mtime 未变)。

## 4. push / tag / Release

- `git push origin HEAD:main`: 745264be..cd48c78e (GitHub 与第二个 push URL 都成功); 线性快进, 推前 `HEAD..origin/main` 为空。
- `git tag -a v1.6` 指向 `cd48c78e`, 已 push。
- `gh release create v1.6 --verify-tag --latest=false`, 标题「v1.6 — Knowledge base refresh: four deployment bundles on kb-2026.11.28」, 4 个资产;
  https://github.com/hakupao/sdtm-pedia/releases/tag/v1.6 。`gh release list`: Latest 仍为 kb-2026.11.28 (与 v1.5 相同做法)。
- 说明正文按 v1.5 结构 (资产表 / 相对 v1.5 的变化 / 范围与局限 / 验证 / compare 链接), 写明 Claude 09 修复与 Example 4 措辞修正在 16/16 实测之后、未上平台复测。

## 5. 线上核对 (2026-12-18 12:5x JST)

- Cloudflare Pages check-run (`gh api repos/hakupao/sdtm-pedia/commits/cd48c78e/check-runs`): completed / success。
- `curl -s https://sdtm.bojiangz.com/{en,zh,ja}/platforms/ | grep -o 'releases/download/v1\.[0-9]/[^"]*' | sort -u` → 每种语言 4 条, 都是 v1.6; 页面无 candidate / 候选 / 候補。
- 从 zh 平台页取 4 个完整链接逐个 `curl -sL` 下载: 全部 HTTP 200, sha256 与上表 (BUILD_MANIFEST) 一致。
- 截图: `evidence/step_15_live_zh_platforms.png` (整页), `evidence/step_15_live_zh_downloads.png` (下载区, 4 个 v1.6 文件名与大小)。

## 6. 发布后补正 (main 上的文档提交, 不动 tag / ZIP)

无过滤复扫 `grep -rn -E 'candidate|候选|候補|尚未|未実施' releases/v1.6 --include=*.md --include=*.json` (排除 uploads / skill KB / Gemini 01-04):
- 命中逐条判定: CHANGELOG 中 v1.5 历史段的版本行、「第一版候选丢了小标题」、KNOWN_LIMITATIONS 的 v1.5 段、指令中的 "candidates" (列候选项) — 均为历史或正常用词, 保留。
- 需改 1 处: PLATFORM_COMPARISON 三语写「v1.6 包尚未在各平台实测」→ 改为 2026-12-18 四平台各 4 题 16/16。顶层文档, 不在 ZIP 内; tag v1.6 中的该文件仍为旧句。
- 同时: docs/REFERENCE{,_CN}.md 由 v1.5 改指 v1.6; CLAUDE.md 冻结线一节、AGENT_GUIDE、PLAN 标题与分支行更新。
- 进入 ZIP 的平台目录 (self_deploy/<平台>/) 无「候选」类残留。

## 7. Pages 监听路径 (watch paths) 不含 releases/v1.6

- `f56689b6` (只改 releases/v1.6 与文档) push 后没有 Cloudflare Pages check-run, 线上平台对比页仍是旧句。站点从 v1.6 起读 `releases/v1.6/`, 但 Pages 的 Build watch paths 只在 `web/**` 等路径变化时构建 (设置见 `docs/superpowers/plans/2026-04-27-sdtm-release-website.md` L2853)。
- 处理: `32a3a9a9` 改 web/ 两处注释 (v1.5 → v1.6 现行) 触发构建; check-run success; `curl -s https://sdtm.bojiangz.com/zh/guide/platform-comparison/` 已显示「v1.6 包于 2026-12-18 在四个平台各测 4 题（16/16 全对）」, 三语平台页仍各 4 个 v1.6 链接。
- 待主人: 在 Cloudflare Pages 设置里把 `releases/v1.6/**` 加进 Build watch paths (本会话 Cloudflare 未授权, 改不了)。
- 整页截图已核: 平台卡片均显示「知识库 2026-11-28 版 (kb-2026.11.28)」, 提示条写 v1.6 (2026-12-18 发布), 下载区 4 个 v1.6 文件。
