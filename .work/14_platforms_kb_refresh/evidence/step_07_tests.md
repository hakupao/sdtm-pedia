# S7 包 / 网站 / 测试

## ZIP (v1.6 候选, gitignored)

命令: `bash tools/build_release.sh v1.6 --skip-jp` (rc=0), 输出到 `web/dist-bundles/`。最后一次构建在 Gemini 04 三处修正、CHANGELOG 和已知局限更新之后; 构建后重跑了 site build、vitest 65/65、e2e 31/31 (日志 /tmp/sdtm14_e2e3.log)。

| ZIP | 字节 | 文件数 (`unzip -Z1 | grep -v '/$' | wc -l`) | 含 .omc |
|---|---|---|---|
| chatgpt_bundle_v1.6.zip | 1,590,843 | 13 | 0 |
| claude_bundle_v1.6.zip | 830,870 | 23 | 0 |
| gemini_bundle_v1.6.zip | 576,056 | 8 | 0 |
| notebooklm_bundle_v1.6.zip | 1,679,732 | 47 | 0 |

## 网站 (web/)

- 改动 (commit 77e4db99):
  - 平台页的 KB 版本改为 2026-11-28, 体积数字改为 4.7/9.5/2.4/9.6 MB。
  - 文档读 `releases/v1.6`。
  - 下载链接仍为 v1.5 (`downloads.json` 没有改)。
  - 提示条注明下载仍为 v1.5, v1.6 发布后更新。
- `cd web && npm ci && npm run build`: rc=0, 共 49 页, 与改动前一致。
- `npm test` (vitest): 65/65 通过。
- e2e (Playwright):
  - 本机缺 bundled chromium 1217, 改用系统 Chrome 跑。
  - 第一次跑: 28 通过, 3 失败。失败的是 `smoke.spec.ts:34` 的 zh/en/ja 三个用例, 原断言写的是「平台卡片不带 2026-11-28」(v1.5 时代的假设)。
  - 处理: 断言改为 4 张卡都带 2026-11-28; 下载断言 (4 个 v1.5 链接) 不变。
  - 第二次跑: **31/31 通过** (日志 /tmp/sdtm14_e2e2.log)。
  - 复跑命令:
    ```bash
    cd web && printf "%s\n" "import base from './playwright.config'; import { defineConfig } from '@playwright/test'; export default defineConfig({ ...base, use: { ...base.use, channel: 'chrome' } });" > playwright.chrome.tmp.config.ts \
      && CI=1 npx playwright test --config playwright.chrome.tmp.config.ts --reporter=line; rm -f playwright.chrome.tmp.config.ts
    ```
- 任务禁用的旧站域名: 用 grep 扫本分支全部改动文件, 0 命中。
