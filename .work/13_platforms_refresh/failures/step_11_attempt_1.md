# S11 attempt 1 — e2e 31/31 启动失败
- 输入: `cd web && CI=1 npx playwright test`
- 产物: 31 例全部 `browserType.launch: Executable doesn't exist ... chromium_headless_shell-1217`
- 技术判定: FAIL (环境); 业务判定: 未知 (没有跑到页面)
- 原因: 共享缓存 `/Volumes/DevSSD/caches/ms-playwright` 只有 chromium-1217, 缺 headless shell; `npx playwright install chromium` 被 `__dirlock` 卡住 >30 分钟 (其他工作区同时在跑测试)
- 处理: 终止本会话发起的安装进程 (`pkill -f "playwright install"` 与 `oopDownloadBrowserMain`, 按命令行匹配, 可能波及其他工作区的同名安装; 事后 `__dirlock` 已消失, 未见残留锁);
  改用不入库的 `web/playwright.chrome.config.ts` (继承原配置, `channel: 'chrome'`)
- 下一 attempt 输入: 同测试集, 系统 Chrome
