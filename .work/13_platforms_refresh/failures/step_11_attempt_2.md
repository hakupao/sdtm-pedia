# S11 attempt 2 — 3 例失败 (测试选择器过宽)
- 产物: 28 passed / 3 failed (`/{zh,en,ja}/platforms/ shows the five v1.5 deployment options`)
- 原因: `#platforms a[href="/<lang>/deploy/claude/"]` 期望 1, 实得 2 —— 区块底部「查看部署教程」CTA 也链到 /deploy/claude/
- 技术判定: FAIL; 业务判定: PASS (页面正确, 测试写错)
- 处理: 选择器收窄为 `#platforms .plat a[...]`; attempt 3 31/31 PASS
