# S13 Playwright 标准配置 + 重建后测试

> 裁定第 4、5 条 (bot 受托代裁, 2026-12-18). 命令均在仓库根目录或 `web/` 下运行.

## 1. Playwright chromium 1217 安装到共享缓存

- `web/` 用 Playwright 1.59.1, 需 chromium 1217 + chromium-headless-shell 1217 + ffmpeg 1011
  (`web/node_modules/playwright-core/browsers.json`). 共享缓存 `/Volumes/DevSSD/caches/ms-playwright` (`PLAYWRIGHT_BROWSERS_PATH`, 见 ~/.zshrc) 原只有 1259.
- `npx playwright install chromium` 两次都在解压阶段卡死: 下载完成, Node 解压进程 0% CPU 停在
  `Google Chrome for Testing.app/Contents/Resources/...` (第 1 次手动终止, 第 2 次 540 s 超时 rc=124). 下载的 zip 完好 (`unzip -t` 通过, 657 个文件).
- 改为手动安装 (与官方安装结果等价: Playwright 以浏览器目录下的 `INSTALLATION_COMPLETE` 标记判定已安装,
  见 `playwright-core/lib/server/registry/index.js`):

```bash
P=/Volumes/DevSSD/caches/ms-playwright
ditto -x -k <playwright-download-chromium-mac15-arm64-1217.zip> $P/chromium-1217
curl -fsSL -o hs.zip https://cdn.playwright.dev/builds/cft/147.0.7727.15/mac-arm64/chrome-headless-shell-mac-arm64.zip
curl -fsSL -o ff.zip https://cdn.playwright.dev/builds/ffmpeg/1011/ffmpeg-mac-arm64.zip
ditto -x -k hs.zip $P/chromium_headless_shell-1217; ditto -x -k ff.zip $P/ffmpeg-1011
touch $P/{chromium-1217,chromium_headless_shell-1217,ffmpeg-1011}/INSTALLATION_COMPLETE
cd web && npx playwright install --dry-run chromium   # Install location 均指向上述 3 个目录
```

- 结果: chromium-1217 336M, chromium_headless_shell-1217 189M, ffmpeg-1011 2.5M.
- 借用系统 Chrome 的临时配置: 已不存在 (`web/` 下只有 `playwright.config.ts`, 该文件自 534ab17d/c70a434f 起未改; `git status web/` 干净).
- 标准配置 e2e (重建前, 当时的 dist): `cd web && CI=1 npx playwright test --reporter=line` → **31 passed (7.8s)**.

## 2. 重建后测试

(见下方, 在 BUILD_MANIFEST 提交后补)
