#!/usr/bin/env python3
"""S5 CHANGELOG v1.6 段 (四个文件: CHANGELOG.md / .en / .zh / .ja). 原 v1.5 H1 降为 H2, 前插 v1.6 段. 只跑一次."""
from pathlib import Path

R = Path("releases/v1.6")
EN = """# SDTM Knowledge Base — Release v1.6 Changelog (EN)

> Version: v1.6 candidate (prepared 2026-12-18; not tagged or published)
> Previous release: `v1.5` (2026-12-10)
> Driver: the four v1.5 bundles still carried the 2026-05 knowledge base; v1.6 regenerates them from the current knowledge base (`kb-2026.11.28`).

## v1.6 — Knowledge base refresh of the four bundles

### Knowledge base

| Bundle | v1.5 | v1.6 | Files changed |
| --- | --- | --- | --- |
| Claude Projects | 2026-05-22 | `kb-2026.11.28` | 8 of 19 |
| ChatGPT Projects | 2026-05-22 | `kb-2026.11.28` | 6 of 9 |
| Gemini Skills | 2026-05-20 | `kb-2026.11.28` (files 01–03); file 04 hand-written, unchanged | 3 of 4 reference files |
| Gemini Notebook | 2026-05-22 | `kb-2026.11.28` | 33 of 42 sources |

The bundles now include the 194 knowledge base files revised since v1.4. Controlled terminology files are unchanged, so the terminology files in each bundle are the same as in v1.5. Deployment methods, file names and file counts are unchanged.

### Changes

- Bundles regenerated with the original merge scripts, run on the current knowledge base. The scripts were first re-run on the v1.4 knowledge base and reproduced the v1.4 files.
- Five script issues that would have dropped content without an error on the current knowledge base were fixed: the variable index headings are now in English; the Claude spec table would have dropped its Notes column; MB examples (and PC, RELREC and RS examples) were not recognized in the Claude example files; the CT count in the Claude variable index was fixed at 135 (now 147).
- As a result, the Claude example files now contain the RELREC and RS example tables, which were missing in v1.5, and the MB and PC (§6.3.5.9.3, Methods A–D) examples now carry their example headings.
- Claude instructions: file descriptions corrected (19 files of about 1.34 million tokens; chapters in full) and the source of the Method A–D mapping now points to the PC examples. Gemini skill instructions: token counts and the same source pointer updated.
- The "Method label mapping" table that the knowledge base had added to the PP examples was removed in the knowledge base repair (it is not in the PDF), so it is no longer in the bundles; the instructions keep the mapping.
- Guides, README, Platform Selection and Known Limitations updated for the new knowledge base version and sizes.

### Verification

- Every merged segment taken verbatim from the knowledge base (809 segments in the ChatGPT, Gemini, Gemini Notebook and Claude files) was compared with `kb-2026.11.28`: all identical. Per-domain counts of variables, assumptions and examples in the condensed Claude files match the knowledge base.
- Sample check (Rule A): 24 revised passages, 6 per platform, checked by an independent reviewer against the knowledge base; see `.work/14_platforms_kb_refresh/evidence/step_06_audit.md`.
- The v1.6 bundles have not yet been deployed and tested on the platforms.

---

"""
ZH = """# SDTM 知识库 — Release v1.6 变更说明 (中文)

> 版本：v1.6 候选版（2026-12-18 准备，尚未打标签或发布）
> 上一版：`v1.5`（2026-12-10）
> 起因：v1.5 的四个部署包仍为 2026-05 版知识库；v1.6 按当前知识库（`kb-2026.11.28`）重新生成。

## v1.6 — 四个部署包的知识库更新

### 知识库版本

| 部署包 | v1.5 | v1.6 | 有变化的文件 |
| --- | --- | --- | --- |
| Claude Projects | 2026-05-22 | `kb-2026.11.28` | 19 个中 8 个 |
| ChatGPT Projects | 2026-05-22 | `kb-2026.11.28` | 9 个中 6 个 |
| Gemini Skills | 2026-05-20 | `kb-2026.11.28`（文件 01–03）；文件 04 为人工编写，未变 | 4 个参考文件中 3 个 |
| Gemini Notebook | 2026-05-22 | `kb-2026.11.28` | 42 个来源中 33 个 |

各包现已包含 v1.4 之后修订的 194 个知识库文件。受控术语文件未修订，因此各包的术语文件与 v1.5 相同。部署方式、文件名和文件数均不变。

### 变更内容

- 使用原有的合并脚本，在当前知识库上重新生成各包。生成前先用 v1.4 知识库重跑脚本，确认可以复现 v1.4 的文件。
- 修正了 5 处在当前知识库上会无报错地漏掉内容的脚本问题：变量索引的标题已改为英文；Claude 的变量定义表会整列删除 Notes；Claude 的示例文件无法识别 MB（以及 PC、RELREC、RS）的示例；Claude 变量索引中的 CT 条数固定写为 135（现为 147）。
- 因此，Claude 的示例文件补上了 v1.5 缺少的 RELREC 和 RS 示例数据表，MB 和 PC（§6.3.5.9.3，Method A–D）的示例也带上了示例标题。
- Claude 指令：更正文件说明（19 个文件，约 134 万 tokens；各章为全文），Method A–D 对照的出处改为 PC 示例。Gemini skill 指令：更新 token 数和同一出处。
- 知识库补修删除了知识库自行添加到 PP 示例中的「Method label mapping」表（PDF 中没有该表），各包中也不再包含该表；指令中仍保留该对照。
- 管理员部署指南、README、平台选择和已知局限按新的知识库版本和文件大小更新。

### 验证

- 从知识库原样合并的全部段落（ChatGPT、Gemini、Gemini Notebook 和 Claude 文件中共 809 段）逐段与 `kb-2026.11.28` 比对，全部一致。Claude 压缩文件中各域的变量数、假设条数和示例数与知识库一致。
- 抽样核对（规则 A）：从修订内容中抽取 24 处（每个平台 6 处），由独立审阅者对照知识库逐条核对，结果见 `.work/14_platforms_kb_refresh/evidence/step_06_audit.md`。
- v1.6 包尚未在各平台部署实测。

---

"""
JA = """# SDTM ナレッジベース — Release v1.6 変更履歴 (日本語)

> バージョン：v1.6 候補版（2026-12-18 準備。タグ付け・公開は未実施）
> 前リリース：`v1.5`（2026-12-10）
> 背景：v1.5 の 4 パッケージは 2026-05 時点のナレッジベースのままであったため、v1.6 では現在のナレッジベース（`kb-2026.11.28`）から再生成しました。

## v1.6 — 4 パッケージのナレッジベース更新

### ナレッジベースのバージョン

| パッケージ | v1.5 | v1.6 | 変更されたファイル |
| --- | --- | --- | --- |
| Claude Projects | 2026-05-22 | `kb-2026.11.28` | 19 個中 8 個 |
| ChatGPT Projects | 2026-05-22 | `kb-2026.11.28` | 9 個中 6 個 |
| Gemini Skills | 2026-05-20 | `kb-2026.11.28`（ファイル 01～03）。ファイル 04 は手作業で作成、変更なし | 参照ファイル 4 個中 3 個 |
| Gemini Notebook | 2026-05-22 | `kb-2026.11.28` | 42 ソース中 33 ソース |

各パッケージは、v1.4 以降に改訂された 194 個のナレッジベースファイルを反映しています。統制用語ファイルは改訂されていないため、各パッケージの用語ファイルは v1.5 と同じです。デプロイ方法、ファイル名、ファイル数は変わりません。

### 変更内容

- 既存のマージスクリプトを現在のナレッジベースで再実行し、各パッケージを再生成しました。事前に v1.4 のナレッジベースでスクリプトを再実行し、v1.4 のファイルを再現できることを確認しています。
- 現在のナレッジベースではエラーを出さずに内容が欠落する、スクリプトの問題 5 件を修正しました：変数インデックスの見出しが英語に変更されたこと、Claude の変数定義表で Notes 列が丸ごと削除されること、Claude の例ファイルで MB（および PC、RELREC、RS）の例を認識できないこと、Claude の変数インデックスの CT 件数が 135 に固定されていたこと（現在は 147）。
- その結果、Claude の例ファイルに v1.5 では欠けていた RELREC と RS の例のデータ表が加わり、MB と PC（§6.3.5.9.3、Method A～D）の例にも例の見出しが付きました。
- Claude の指示文：ファイルの説明を訂正し（19 ファイル、約 134 万トークン、各章は全文）、Method A～D 対応表の出典を PC の例に変更しました。Gemini skill の指示文：トークン数と同じ出典を更新しました。
- ナレッジベース補修により、ナレッジベースが PP の例に独自に追加していた「Method label mapping」表（PDF には存在しない）が削除されたため、各パッケージにも含まれなくなりました。指示文には対応表が残っています。
- 管理者向けデプロイガイド、README、プラットフォームの選び方、既知の制限事項を、新しいナレッジベースのバージョンとサイズに合わせて更新しました。

### 検証

- ナレッジベースからそのまま結合したすべてのセグメント（ChatGPT、Gemini、Gemini Notebook、Claude のファイルで計 809 セグメント）を `kb-2026.11.28` と照合し、すべて一致しました。Claude の圧縮ファイルにおけるドメインごとの変数数、前提条件数、例の数はナレッジベースと一致しています。
- 抜き取り確認（ルール A）：改訂箇所から 24 か所（プラットフォームごとに 6 か所）を抽出し、独立したレビュー担当者がナレッジベースと照合しました。結果は `.work/14_platforms_kb_refresh/evidence/step_06_audit.md` を参照してください。
- v1.6 パッケージは各プラットフォームでのデプロイ確認をまだ行っていません。

---

"""
SPEC = {
    "CHANGELOG.md": (EN, "# SDTM Knowledge Base — Release v1.5 Changelog (EN)"),
    "CHANGELOG.en.md": (EN, "# SDTM Knowledge Base — Release v1.5 Changelog (EN)"),
    "CHANGELOG.zh.md": (ZH, "# SDTM 知识库 — Release v1.5 变更说明 (中文)"),
    "CHANGELOG.ja.md": (JA, "# SDTM ナレッジベース — Release v1.5 変更履歴 (日本語)"),
}
for fn, (block, h1) in SPEC.items():
    p = R / fn
    s = p.read_text(encoding="utf-8")
    assert s.count(h1) == 1, fn
    s = s.replace(h1, block + "#" + h1)
    p.write_text(s, encoding="utf-8")
    print("edited", fn)
