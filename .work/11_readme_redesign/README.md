# 11 README 改版（作品展示）

> 状态: **已上线** (2026-12-10 合入 main)；GitHub 设置（topics、社交预览图）已设 (2026-12-22 核对：15 个 topics 与下文建议清单一致，已用自定义社交预览图)。

## 做了什么（2026-12-10）

- README.md / README_CN.md 按 sdtm-rag 的统一规范（`docs/assets/brand/STYLE.md`）改版：
  横幅（亮/暗 × 中/英，`<picture>` 切换）→ flat-square 徽章 → 定位 → 解决的问题 → 亮点 → 在线体验（亮暗截图）→ 架构（mermaid）→ 快速开始 → 相关项目 → 文档 → 作者与许可证。
- 原 README 中的内部细节（两仓同步、使用方式、核验数据表、仓库结构、域清单、四平台部署、源文件、路线图）原文迁到
  `docs/REFERENCE.md` / `docs/REFERENCE_CN.md`，README 只留链接。
- 去掉外部图片服务（typing-svg、star-history、contrib.rocks），只保留 shields.io。
- 横幅与社交预览由 `docs/assets/brand/build_assets.py` 生成（版式、色板、辅助函数取自 sdtm-rag 同名脚本，右栏换成 AE 域规格卡，
  卡上变量 / Core / 码表取自 `knowledge_base/domains/AE/spec.md`）。

## 约束（改 README 时必须保留）

- sdtm-rag `tests/test_webchat_page_claims.py` 用正则 `badge/SDTM_IG-(v…)-`、`badge/SDTM-(v…)-` 读本仓 README.md 的版本徽章；
  并要求 `https://github.com/hakupao/sdtm-rag/issues`、`https://github.com/hakupao/sdtm-pedia/issues` 出现在本仓 README.md 中。
- KB 版本徽章 `badge/KB-kb--YYYY.MM.DD` 与亮点里的「当前 kb-…」是写死的：「KB 更新」打新 tag 时两份 README 一并改（不用动态 tag 徽章：与 sdtm-rag 写法保持一致，也不依赖 GitHub API）。
- `<picture>` 不要再包 `<a>`：GitHub 会把 img 移出 picture，暗色版失效。

## 数字核对命令

```bash
find knowledge_base -name '*.md' | wc -l                                   # 296 = 293 + 3 索引
ls knowledge_base/domains | wc -l                                          # 64 = 63 + DI（仅 assumptions.md，不计入 63）
grep -rh "^## .*(C[0-9]*)" knowledge_base/terminology | sort -u | wc -l    # 1005 码表
grep -rhE "^\| C[0-9]+ \|" knowledge_base/terminology | wc -l              # 37939 术语
sed -n 4p knowledge_base/VARIABLE_INDEX.md                                 # 1523 唯一变量 / 1917 条
grep -n "12,487" METHODOLOGY.md                                            # 审计数字（99.02% / 0 幻觉）
python3 tools/check_links.py | tail -1                                     # live docs 42（基线不升）
```

## 预览与截图

- 预览：`python3 .work/11_readme_redesign/render_preview.py . README.md ./_preview_en`（经 GitHub markdown API 渲染，
  再模拟 github.com 的 themed-picture 与 mermaid），在仓库根起本地 http 服务后用 Playwright 分别以亮/暗配色截图。
- 改版前后对照：`evidence/before-{en,zh}-{light,dark}.jpg`、`evidence/after-{en,zh}-{light,dark}.jpg`（首屏），
  `evidence/after-*-full.jpg`（整页）。
- README 用的站点截图：`docs/assets/screenshots/`（1280×800 / 1280×640，2026-12-10 线上站点实拍）。

## 需主人在 GitHub 设置中操作

**Social preview**（Settings → General → Social preview）：上传 `docs/assets/brand/social-preview.png`（1280×640）。

**About → Topics**（建议 15 个）：

```
cdisc  sdtm  sdtmig  clinical-trials  clinical-data  controlled-terminology  data-standards
knowledge-base  markdown  rag  llm  multilingual  pharmaceutical  regulatory-submission  astro
```

**About → Website**：`https://sdtm.bojiangz.com`；Description 可用
「A multilingual knowledge base and source-grounded Q&A for CDISC SDTM.」

## 复盘

**保留下来的做法**
- 数字在写 README 时当场跑命令核对，命令写进本文件；审阅代理独立重跑后全部一致。
- 横幅由脚本生成、版式直接复用 sdtm-rag 的脚本，两仓只差文案和右栏卡片，后续改动只需重跑。
- 预览走 GitHub markdown API 实渲染，再按 github.com 行为补 themed-picture 与 mermaid，亮暗 × 中英四种组合逐一截图。

**必须补上的缺口**
- 第一版预览用了 `gfm` 模式（评论区换行规则），徽章被渲染成竖排，差点误判；仓库文件要用 `markdown` 模式。
- `<picture>` 外包 `<a>` 会被 GitHub 拆开，暗色版失效；只在本地 HTML 里看不出来，要看 API 输出。
- 动笔时 sdtm-rag 的 README 还没改完，先按 STYLE.md 写，之后又按它的最终版返工一轮。两仓并行时，应先等对方定稿版式，或约定由一方出模板。
- 未 push，github.com 上的真实渲染没有验证；合入后需在两种主题下再看一次。

**关键决策复盘**
- 不用动态 tag 徽章（与 sdtm-rag 写法一致，不依赖 GitHub API），改为在「KB 更新」路由里加一步手动同步。
- 内部细节按原文迁到 `docs/REFERENCE{,_CN}.md`，不删不改，README 只留链接。
- 「每条内容可追溯」改为「每个文件可追溯」，并写明 437 个原子未逐条裁定，避免夸大审计结论。
