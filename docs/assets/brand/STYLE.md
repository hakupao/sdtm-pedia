# README 视觉规范

两仓共用一套规范，以 [sdtm-rag](https://github.com/hakupao/sdtm-rag) 仓库的 `docs/assets/brand/STYLE.md` 为准（色板、徽章配色、章节顺序）；
具体字号与坐标以生成脚本为准。本仓与 sdtm-rag 的差异只有两处：

- 文案（仓库名、眉题、标语与四个胶囊标签）。
- 横幅右栏卡片：本仓为知识库站上的 AE 域卡片（`spec.md` 标签页与四个变量），卡上的 Label / Core / 码表取自
  `knowledge_base/domains/AE/spec.md`；sdtm-rag 为带出处的问答卡片。

生成：`python3 docs/assets/brand/build_assets.py`（只用标准库；PNG 用本机 Chrome 无头截图）。改文案或配色后重跑，产物一并提交。

社交预览：`social-preview.png`（1280×640）在 GitHub 仓库 Settings → General → Social preview 上传。
