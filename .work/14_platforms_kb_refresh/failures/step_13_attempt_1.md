# S13 attempt 1 — `npx playwright install chromium` 解压卡死

> 状态: 失败 (归档, 规则 B). 下一 attempt = 手动 `ditto` 解压 (成功, 见 `evidence/step_13_tests.md` §1).

## 输入
- 裁定第 4 条: chromium 1217 (含 headless shell) 装到 `/Volumes/DevSSD/caches/ms-playwright` (`PLAYWRIGHT_BROWSERS_PATH`)
- 命令: `cd web && npx playwright install chromium` (Playwright 1.59.1)

## 产物
- 下载完成: `$TMPDIR/playwright-download-*/playwright-download-chromium-mac15-arm64-1217.zip` (`unzip -t` 通过, 657 个文件)
- `chromium-1217/` 只解出约 448K, 无 `INSTALLATION_COMPLETE` 标记

## 技术判定
- 两次都卡在解压: Node 解压进程 0% CPU, 停在 `Google Chrome for Testing.app/Contents/Resources/...` 内写文件
  - 第 1 次: 手动终止
  - 第 2 次: 540 s 超时, rc=124
- 同一 zip 用 `ditto -x -k` 解到同一目录 0.5 s 完成 (336M), 说明 zip 和目标盘都没问题, 卡在 Node 解压器

## 业务判定
- 不影响交付: 安装结果与官方等价 (同一 zip + Playwright 用来判定已安装的 `INSTALLATION_COMPLETE` 标记); `playwright.config.ts` 未改.

## 下一 attempt 输入
- 同一 zip `ditto` 解压; headless shell 1217 与 ffmpeg 1011 按 `browsers.json` 的 CDN 地址下载后同法解压; 三个目录各放 `INSTALLATION_COMPLETE`
