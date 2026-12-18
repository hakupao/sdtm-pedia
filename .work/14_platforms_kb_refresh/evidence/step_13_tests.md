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

- 干净工作区: 内容提交到 `b89d0a82` 后 `git status` 为空, 再运行 `bash tools/build_release.sh v1.6 --skip-jp` (rc=0);
  `releases/v1.6/BUILD_MANIFEST.json` 记录 `git_commit: b89d0a82e7d1a0e2a293c3a19dcedaf0413f80b4`, 单独提交为 `beec7ea0`。
- ZIP 内容核对: 解开四个 ZIP 共 91 个文件, 与已提交文件逐字节比对 91/91 一致。

| ZIP (`web/dist-bundles/`, gitignored) | 字节 | sha256 |
|---|---|---|
| `chatgpt_bundle_v1.6.zip` | 1,590,919 | `1f6580859778ec3c34f5fb8f81929f4ccda999718e05acc7cb21474ca490acc9` |
| `claude_bundle_v1.6.zip` | 830,933 | `3150d55e85c3f633b6e41b89de881d2188dfff5262c070421a07b180abe9a107` |
| `gemini_bundle_v1.6.zip` | 578,599 | `8b63f8b0ab1f2f070a896ff7ec747aaf2dc71aef6702a551145bff4e38cf2e98` |
| `notebooklm_bundle_v1.6.zip` | 1,679,732 | `6b298c01b67783948bcaf07a81c334576022417af5931af2d0c86717035139e9` |

- 网站 (在 `beec7ea0` 上, `web/`):
  - `npm ci` rc=0; `npm run build` rc=0, **49 page(s) built** (页数不变)
  - `npx vitest run` → **14 files, 65/65 passed**
  - `CI=1 npx playwright test --reporter=line` (标准配置, chromium 1217) → **31 passed (6.9s)**
- `python3 tools/check_links.py` 末行 `live docs: 42` (= 基线)。
- 禁用域名: 对 `releases/v1.6`、`web/src`、`.work/14_platforms_kb_refresh` 做 grep, 无命中。
- `git diff --stat kb-2026.11.28 -- knowledge_base` 为空 (KB 未改)。
- Gemini validator: `validate_gemini.py --stage all --uploads releases/v1.6/self_deploy/gemini/sdtm-pedia` rc=0, 合计 727,862 tokens (04 = 55,504)。
