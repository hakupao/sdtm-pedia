# S16 attempt 1 — Gemini 包的知识库日期写错
- 输入: 「四包沿用 v1.4 文件 = KB 2026-05-22」的说法 (取自 v1.4 发布日)
- 发现: 收尾前 advisor 提示 v1.4 BUILD_MANIFEST 中 Gemini `files_updated: 0`; 用 v1.4 唯一的 KB 改动 (PP/examples.md「Method label mapping (anti-drift anchor)」) grep 四个包:
  claude 1 / chatgpt 1 / notebooklm 1 / **gemini 0**; `diff -rq releases/v1.3/self_deploy/gemini/uploads releases/v1.4/...` 相同 → Gemini 文件生成于 v1.3 (2026-05-20)
- 技术判定: R1 / R2 均 PASS (只查了跨文件一致); 业务判定: FAIL (对 Gemini 不真)
- 处理: `work/s16_gemini_kb_date.py` —— Gemini 教程三语、CHANGELOG×4、KNOWN_LIMITATIONS×3、README×3、PLATFORM_COMPARISON×3、KB_VERSIONS.json、platforms.json、对比表、横幅改为 2026-05-20 并说明缺 v1.4 PP 补充;
  194 不变 (`git diff --name-only v1.3-company-release kb-2026.11.28 -- knowledge_base | wc -l` = 194)
