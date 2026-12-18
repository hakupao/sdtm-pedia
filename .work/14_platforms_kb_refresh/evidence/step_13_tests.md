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

- 干净工作区: 内容提交到 `41ef829f` (第七轮 + 指令对齐; 上一次为 `b89d0a82`) 后 `git status` 为空, 再运行 `bash tools/build_release.sh v1.6 --skip-jp` (rc=0);
  `releases/v1.6/BUILD_MANIFEST.json` 记录 `git_commit: 41ef829f44b6d0ab1348d4c9cbc42f6e14937ee0`, 单独提交为 `8db2d06b`。
- ZIP 内容核对: 解开四个 ZIP 共 91 个文件, 与已提交文件逐字节比对 91/91 一致。

| ZIP (`web/dist-bundles/`, gitignored) | 字节 | sha256 |
|---|---|---|
| `chatgpt_bundle_v1.6.zip` | 1,590,926 | `08ee155099f96a5256ed35ab56363d1d434f810a0f89d7b4eb6cac1c665421ac` |
| `claude_bundle_v1.6.zip` | 830,948 | `806c3f6d6ab4ca8ae63a52bb6d7ebd7c46ff17344f518ac1f5dc67d0bc789037` |
| `gemini_bundle_v1.6.zip` | 578,724 | `2ec6b6e33ad7f1a36abb1540f0d24915682ce37854a24e9c6b9ab32e85e6bca7` |
| `notebooklm_bundle_v1.6.zip` | 1,679,869 | `52510e8c7dd53169184140138da92b6c9750c35b4fd67ba68b7e694d3478b985` |

- 网站 (在 `8db2d06b` 上, `web/`):
  - `npm ci` rc=0; `npm run build` rc=0, **49 page(s) built** (页数不变)
  - `npx vitest run` → **14 files, 65/65 passed**
  - `CI=1 npx playwright test --reporter=line` (标准配置, chromium 1217) → **31 passed (31.2s)**
- `python3 tools/check_links.py` 末行 `live docs: 42` (= 基线)。
- 禁用域名: 对 `releases/v1.6`、`web/src`、`.work/14_platforms_kb_refresh` 做 grep, 无命中。
- `git diff --stat kb-2026.11.28 -- knowledge_base` 为空 (KB 未改)。
- Gemini validator: `validate_gemini.py --stage all --uploads releases/v1.6/self_deploy/gemini/sdtm-pedia` rc=0, 合计 727,918 tokens (04 = 55,560)。
