# README 视觉规范 (sdtm-rag 与 sdtm-pedia 共用)

生成脚本: `docs/assets/brand/build_assets.py` (只用标准库; 改文案或配色后重跑, 产物一并提交)。

## 横幅 (hero banner)

- 尺寸 1280×360, 圆角 20, 1px 描边 (`line`), 右上角径向光晕 (`glow`)。
- 左栏 x=64: 48px 渐变方块 logo (`#4f46e5 → #06b6d4`, 白色粗体首字母) + 仓库名 30px/800; 眉题 15px/700 大写字距 1.4 (`accent`); 两行标语 38px/700, 第二行关键词用 `accent → accent2` 渐变; 底部 4 个胶囊标签 15px/600、高 38 (`chip` 底、`chip_ink` 字)。字号按 GitHub 正文栏约 830px 宽 (缩放约 0.65) 定, 不要再调小。
- 右栏 x=828, 宽 400 (左栏文字须在 x≈800 前结束, 给 Windows 字体留余量): 与本仓相关的示意卡片 (本仓为带出处的问答卡; pedia 可换成目录树或域卡片), 同样的圆角、描边和阴影。
- 亮/暗两版 + 中/英两版, README 用 `<picture>` + `prefers-color-scheme` 切换。
- 字体只用系统无衬线栈 (`-apple-system, Segoe UI, PingFang SC, Microsoft YaHei, Noto Sans SC …`), 不嵌外部字体、不用外部图床。

## 色板 (与 `webchat/style.css` 方案 A 一致)

| token | 亮 | 暗 |
|---|---|---|
| bg | `#ffffff` | `#0b1120` |
| glow | `#eef2ff` | `#1e2350` |
| ink / ink2 / ink3 | `#0f172a` / `#475569` / `#5b6b82` | `#e5e7eb` / `#a3b0c2` / `#8a97ab` |
| line | `#e2e8f0` | `#24304a` |
| accent / accent2 | `#4f46e5` / `#0891b2` | `#818cf8` / `#22d3ee` |
| chip / chip_ink | `#eef2ff` / `#4338ca` | `#1e2350` / `#c7d2fe` |

## 徽章

shields.io `style=flat-square`, 居中放在横幅下一行。颜色: 在线站点 `4f46e5`, 另一站点 / 关联仓库 `0891b2`, 版本与技术栈 `0f172a`, 许可证 `475569`。只放可核实的事实。

## 章节顺序

定位 (横幅 + 一段话) → 解决的问题 → 亮点 (带数字和出处) → 在线体验 (亮暗截图) → 架构 (mermaid, 不写死颜色) → 快速开始 → 相关项目 → 文档 → 作者与许可证。内部流程细节放 `docs/`, README 只链接。

## 社交预览

1280×640 PNG (`social-preview.png`), 亮色版, 内容离边缘 ≥ 80px。在 GitHub 仓库 Settings → General → Social preview 上传。

## sdtm-pedia 复用时要换的内容

把 `build_assets.py` 复制到 pedia 仓 `docs/assets/brand/`, 版式、色板、字体栈、阴影、圆角不动, 只换下面几处:

1. 仓库名: 横幅与社交预览里的 `"sdtm-rag"` 改为 `"sdtm-pedia"` (logo 首字母保持 `S`); `aria-label` 同步。
2. `COPY`: 两行标语不变 (两仓共用口径); `eyebrow` 改为知识库自己的定位 (例如 `CDISC SDTM · KNOWLEDGE BASE` / `CDISC SDTM · 结构化知识库`); 4 个 `chips` 改为知识库的事实 (例如 63 domains / 37,939 terms / verified against source / 中文 · English · 日本語), 数字须当场核对。
3. 右栏 `_card()`: 换成知识库示意 (目录树 `knowledge_base/domains/AE/{spec,assumptions,examples}.md` 或域卡片); 窗口栏地址改为 `sdtm.bojiangz.com`。尺寸、位置、圆角、描边、阴影保持 x=828、宽 400。
4. 社交预览底部一行改为 `sdtm.bojiangz.com · github.com/hakupao/sdtm-pedia`。
5. 徽章: 在线站点徽章换顺序 (知识库站 `4f46e5` 在前, 问答站 `0891b2` 在后), 其余按上文配色; 保留 `badge/SDTM_IG-v3.4-` 与 `badge/SDTM-v2.0-` 两个路径 (sdtm-rag 的测试用正则读取它们), 只追加 `?style=flat-square` 等查询参数。
6. 章节顺序同上; 「相关项目」表两仓互指, issues 分流的那句话两边一致。
