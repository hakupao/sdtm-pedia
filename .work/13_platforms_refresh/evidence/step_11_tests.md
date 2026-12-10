# S11 测试 (2026-12-10, R1 修复后)

| 检查 | 命令 | 结果 |
|---|---|---|
| vitest | `cd web && npx vitest run` | 14 files / 65 tests passed |
| build | `cd web && npm run build` | 52 页 (main 为 49; +3 = 三语 `/deploy/claude-skill/`); pagefind 48 页 |
| e2e | `cd web && CI=1 npx playwright test -c playwright.chrome.config.ts` | 31/31 passed |
| 链接 | `python3 tools/check_links.py` | live docs 42 (= docs/PATH_MAP.md 基线); 总数升高来自 releases/v1.5 的 KB 副本 (按约定不计) |
| skill 构建 | `python3 tools/build_claude_skill.py --release v1.5` | 297 文件, kb 内相对链接 0 断 |

e2e 说明: 共享缓存 `/Volumes/DevSSD/caches/ms-playwright` 缺 chromium_headless_shell-1217 (首轮 31/31 因此启动失败, 非代码问题);
下载被其他工作区持有的 `__dirlock` 卡住, 改用本地临时配置 `playwright.chrome.config.ts` (继承原配置, 仅 `channel: 'chrome'`, 不入库)。
首轮修后 3 例失败为测试选择器过宽 (区块 CTA 也链到 /deploy/claude/), 已收窄到 `.plat` 卡片内。

截图: `evidence/screenshots/` (platforms zh/en/ja 桌面、zh 手机、compare zh、deploy claude-skill zh、deploy chatgpt en)。
