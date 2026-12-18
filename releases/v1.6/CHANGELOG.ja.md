---
lang: ja
slug: changelog
order: 60
title: "変更履歴"
---

# SDTM ナレッジベース — Release v1.6 変更履歴 (日本語)

> バージョン：v1.6（2026-12-18 公開）
> 前リリース：`v1.5`（2026-12-10）
> 背景：v1.5 の 4 パッケージは 2026-05 時点のナレッジベースのままであったため、v1.6 では現在のナレッジベース（`kb-2026.11.28`）から再生成しました。

## v1.6 — 4 パッケージのナレッジベース更新

### ナレッジベースのバージョン

| パッケージ | v1.5 | v1.6 | 変更されたファイル |
| --- | --- | --- | --- |
| Claude Projects | 2026-05-22 | `kb-2026.11.28` | 19 個中 8 個 |
| ChatGPT Projects | 2026-05-22 | `kb-2026.11.28` | 9 個中 6 個 |
| Gemini Skills | 2026-05-20 | `kb-2026.11.28`（ファイル 01～03）。ファイル 04 は手作業で作成、ナレッジベースと照合して全面改訂 | 参照ファイル 4 個すべて |
| Gemini Notebook | 2026-05-22 | `kb-2026.11.28` | 42 ソース中 33 ソース |

各パッケージは、v1.4 以降に改訂された 194 個のナレッジベースファイルを反映しています。統制用語ファイルは改訂されていないため、各パッケージの用語ファイルは v1.5 と同じです。デプロイ方法、ファイル名、ファイル数は変わりません。

### 変更内容

- 既存のマージスクリプトを現在のナレッジベースで再実行し、各パッケージを再生成しました。事前に v1.4 のナレッジベースでスクリプトを再実行し、v1.4 のファイルを再現できることを確認しています。
- 現在のナレッジベースではエラーを出さずに内容が欠落する、スクリプトの問題 5 件を修正しました：変数インデックスの見出しが英語に変更されたこと、Claude の変数定義表で Notes 列が丸ごと削除されること、Claude の例ファイルで MB（および PC、RELREC、RS）の例を認識できないこと、Claude の変数インデックスの CT 件数が 135 に固定されていたこと（現在は 147）。
- その結果、Claude の例ファイルに v1.5 では欠けていた RELREC と RS の例のデータ表が加わり、MB と PC（§6.3.5.9.3）の例にも例の見出しが付きました。PC の各 RELREC 表の上にある Method A～D の小見出しも残るようになりました（v1.6 の最初の候補ではこの小見出しが欠落しており、プラットフォームでの確認時に見つかったため、抽出スクリプトで修正しました）。
- Claude の指示文：ファイルの説明を訂正し（19 ファイル、約 134 万トークン、各章は全文）、Method A～D 対応表の出典を PC の例に変更しました。Gemini skill の指示文：トークン数と同じ出典を更新しました。
- Claude と ChatGPT の指示文：PC §6.3.5.9.3 の参照先の説明をナレッジベースに合わせ、Example 1～3 には Method A～D、Example 4 には Method A と D のみがあると明記しました（以前は各例に 4 つの方法がすべてあるかのような書き方でした）。
- ナレッジベース補修により、ナレッジベースが PP の例に独自に追加していた「Method label mapping」表（PDF には存在しない）が削除されたため、各パッケージにも含まれなくなりました。ChatGPT、Claude、Gemini の指示文には Method A～D の 4 行の対応が残っていますが、PC の例（§6.3.5.9.3）にある各方法の見出しを言い換えたものに改め、削除された表は参照しなくなりました。
- Gemini のファイル 04（手作業で作成した業務シナリオ）をナレッジベースと照合して全面改訂しました。§8 のドメイン早見表は各ドメインの spec から作り直し（64 行）、ほかに 216 か所の記述を修正しました（Core 区分、存在しない変数名・データセット名や命名規則に反する名前、ドメイン名、件数、RELREC と SUPP-- の規則、参照先、コードリスト名）。修正箇所とナレッジベース上の出典は `.work/14_platforms_kb_refresh/evidence/step_10_g04_edits.md` を参照してください。Gemini skill の指示文では、このファイルのトークン数（55,560）と 2 か所の参照先を更新しました。指示文もナレッジベースに合わせました：Gemini skill の AE Expected 一覧（16 変数）、ARMCD / ARM の Core（Expected）、RELREC の適用範囲の 1 行、ChatGPT と Claude の指示文にある AEDECOD の Role の例（Synonym Qualifier）。Gemini skill では BSTEST の codelist（C124299）と XPT v5 の label 上限（40 文字）も修正しました。NotebookLM の指示文は、bucket 42 には Req 変数名 186 個のうち 176 個しか載っていないこと、STUDYID は 63 ドメインすべてにあること、Day 1 は RFSTDTC の日であること、LBNRIND の codelist は C78736 であること、VISITNUM は多くのドメインで Expected であることを記すよう改めました。Claude の指示文では、例に挙げた 2 つの codelist の名前を正しく記しました（C65047 Laboratory Test Code、C67154 Laboratory Test Name。MedDRA ではありません）。
- 管理者向けデプロイガイド、README、プラットフォームの選び方、既知の制限事項を、新しいナレッジベースのバージョンとサイズに合わせて更新しました。

### 検証

- ナレッジベースからそのまま結合したすべてのセグメント（ChatGPT、Gemini、Gemini Notebook、Claude のファイルで計 809 セグメント）を `kb-2026.11.28` と照合し、すべて一致しました。Claude の圧縮ファイルにおけるドメインごとの変数数、前提条件数、例の数はナレッジベースと一致しています。
- 抜き取り確認（ルール A）：改訂箇所から 24 か所（プラットフォームごとに 6 か所）を抽出し、独立したレビュー担当者がナレッジベースと照合しました。スクリプトで生成したファイルの 23 か所はすべて一致しました。結果は `.work/14_platforms_kb_refresh/evidence/step_06_audit.md` を参照してください。
- Gemini のファイル 04：修正の各回を独立したレビュー担当者がナレッジベースと 1 件ずつ照合し、同種の誤りがないかファイル全体も改めて確認しました。最終回では、確認した区分（Core、名称、ドメイン名、件数、参照先、規則の記述）で誤りと漏れは見つかりませんでした。`.work/14_platforms_kb_refresh/evidence/step_10_audit*.md` を参照してください。
- ツールのみ（パッケージの内容は変更なし）：ChatGPT の検証スクリプトで 2026-04 に設定したファイルごとのトークン予算は警告扱いとし、プラットフォームの上限（テキストファイル 1 つあたり 200 万トークン）を超えた場合だけ不合格とします。
- プラットフォームでの確認（2026-12-18）：4 つのプラットフォームでそれぞれ 4 問を確認し、16 問すべて正解でした。Claude パッケージは Claude Projects の容量の 80% を使用します（v1.5 は 77%）。Claude の Method A～D 小見出しの修正（ファイル 09 のみ、+224 トークン）と、Claude・ChatGPT の指示文における Example 4 の記述修正は、この確認の後に行いました。

---

## SDTM ナレッジベース — Release v1.5 変更履歴 (日本語)

> バージョン：v1.5（2026-12-10 準備。タグ付け・公開は未実施）
> 前リリース：`v1.4-company-release`（2026-05-22）
> 背景：2026 年に各プラットフォームのデプロイ方法が変更されたこと（ChatGPT のカスタム GPT の提供終了予定（2026-12-11）、Gemini の Gems から skills への移行、NotebookLM から Gemini Notebook への名称変更）。

## v1.5 — プラットフォーム更新

### デプロイ方法

| パッケージ | v1.4 | v1.5 | ナレッジベース |
| --- | --- | --- | --- |
| Claude | Claude Projects | Claude Projects（従来版プロジェクト） | 2026-05-22（v1.4 のファイルを変更なしで使用） |
| ChatGPT | カスタム GPT | ChatGPT Projects | 2026-05-22（v1.4 のファイルを変更なしで使用） |
| Gemini | Gem | Gemini skill（`sdtm-pedia` フォルダ） | 2026-05-20（v1.4 のファイルを変更なしで使用。生成は v1.3） |
| Gemini Notebook | NotebookLM | Gemini Notebook（旧 NotebookLM） | 2026-05-22（v1.4 のファイルを変更なしで使用） |

4 パッケージはいずれも v1.4 のファイルを使用しており、2026-11-28 のナレッジベース補修で改訂された 194 ファイルはまだ反映されていません。

### 変更内容

- 管理者向けガイド 12 件（4 つのデプロイ方法 × 中国語 / 英語 / 日本語）を、各プラットフォームの現在の画面、プラン、上限、共有方法に合わせて書き直しました（公式ドキュメントは 2026-12-10 に確認）。
- Claude Skills は本リリースに含めていません。`claude_skill/` フォルダ（`SKILL.md` と `kb-2026.11.28` のナレッジベース 296 ファイル）と `tools/build_claude_skill.py` はリポジトリに残していますが、リリース資産にはしていません。2026-12-10 に claude.ai へアップロードしたところ「Zip contains too many files (maximum 200)」と表示されました（ZIP は 297 ファイル）。今後、ナレッジベースを 200 ファイル以内にまとめたうえで公開する予定です。
- Gemini 用パッケージを skill のフォルダ構成に変更：`sdtm-pedia/SKILL.md`（従来の指示文に skill のメタデータを追加）と参照ファイル 4 個。
- 指示文：ChatGPT、Gemini、Gemini Notebook の指示文でプラットフォームの呼称を更新し、Gemini の指示文は全量読み込みを前提としない記述に変更しました。内容上のルールは変わっていません。
- v1.4 から引き継いだ 4 パッケージのナレッジファイルは v1.4 とバイト単位で同一です。
- README、ユーザーガイド、プラットフォームの選択、既知の制限事項を新しいプラットフォーム名に合わせて更新しました。

### 検証

- 2026-12-10 にオーナーのアカウントでガイドどおりに Claude Projects、ChatGPT Projects、Gemini Skills をデプロイし、「基本確認」の質問（3～4 問）で簡易確認を行い、いずれも正答でした。Gemini Notebook は旧共有リンクが新しいドメインに移動することのみ確認しました。17 問のテストセットの再実行ではありません。
- v1.5 では 17 問のテストセットを再実行していません。以前の得点は旧デプロイ方法での過去の記録として残しています。
- Claude Skills（未公開）：Claude Code 2.1.341 で 3 問の自己テストを実施し 3/3 正答。claude.ai へのアップロードはファイル数の上限により失敗（上記参照）。

---

## SDTM ナレッジベース — Release v1.4 変更履歴 (日本語)

> タグ: `v1.4-company-release` (リリース: 2026-05-22)
> 前バージョン: `v1.3-company-release` (2026-05-20)
> 動機: Prompt フルスタックリファクタリング — 4 プラットフォーム v3/v9 clean rewrite (化石層除去 + KB グラウンディング default) + v1.3 からの minor carry 4 件 (C1-C4) + Claude bundle パイプラインアーキテクチャ修正. Gemini MAINTAINED_NO_SANITY_TEST (ユーザー 2026-05-22 決定).

## 概要

v1.4 は SDTM Pedia の **prompt-pass 級**リリースです — 維持中の 3 つの AI プラットフォーム (ChatGPT GPTs, Claude Projects, NotebookLM) が system prompt / instructions のフルスタック clean rewrite を完了し, v1.0-v1.3 の反復化石層を除去し, KB グラウンディングを主経路として再構築. Gemini Gems プラットフォームは v1.4 から「維持するが sanity テストは行わない」モードに移行 (ユーザー 2026-05-22 決定). v1.3 からの minor carry 4 件 (C1-C4) をマージ. C4 再構築中に検出された §N.N.N capture gap を Claude bundle パイプラインアーキテクチャ修正で解消 (Phase 6.5 reorg-A path regression).

## v1.4 (2026-05-22) — Prompt pass + Minor carries + パイプライン修正

**タイプ**: prompt-pass + minor carries (v1.3 の KB-pass に対して; 主作業は prompt 層に集中, KB 層は 1 ファイルのみ変更)

### Prompt 変更 (4 プラットフォーム system_prompt / instructions)

動機: v1.3 RETRO §二 8-carry リスト — 主軸は 4 プラットフォーム prompt フルスタックリファクタリング (Gemini v8.1 525 行に 17 件の CO-N 化石ルール + 他 3 プラットフォームの並行蓄積). v1.4 メイン carry は化石除去 + KB グラウンディング優先.

- **ChatGPT v3 system_prompt** (`self_deploy/chatgpt/system_prompt.md`): 120→119 行 + Method label anchor マッピング 4 行 (L77-80). v1.0-v1.3 反復注釈を除去, KB グラウンディングをデフォルト. A=Many-Many (PCGRPID/PPGRPID) / B=One-Many (PCSEQ/PPGRPID) / C=Many-One (PCGRPID/PPSEQ) / D=One-One (PCSEQ/PPSEQ).
- **Claude v3 system_prompt** (`self_deploy/claude/system_prompt.md`): 125→133 行. 5 essential rules + regex ゲート CO-N + Files A-S 19-file table すべて保持 (critic レビュアーが attempt 1 の truncated 19→7 file table を発見 → attempt 2 で外科的修正により PASS_WITH_OBSERVATIONS).
- **NotebookLM v3 instructions** (`self_deploy/notebooklm/instructions.md`): 157→156 行. footer Sources citation はセマンティック等価で保持 (バイト完全ではないが挙動保存). v1.0-v1.3 反復化石層除去.
- **Gemini v9 system_prompt** (`self_deploy/gemini/system_prompt.md`): 525→292 行 (2026-05-22 増分の Method label anchor 含む). **MAINTAINED_NO_SANITY_TEST** — 最適化継続, テスト停止 (KNOWN_LIMITATIONS §0.A 参照).

### KB 変更 (1 ファイル修正)

- **PP/examples.md** — §6.3.5.9.3 に明示的 Method label マッピングテーブル 13 行追加 (A/B/C/D × IDVAR1+IDVAR2 4 行 + ヘッダー). KB + prompt 二重アンカーで v1.3 Q-S2 ChatGPT PARTIAL ラベルドリフトを解消 (C4).

### プラットフォーム別 bundle 変更

- **chatgpt**: `06_domain_examples_all.md` 再構築 (PP/examples §6.3.5.9.3 Method label table 含む); manifest 同期更新.
- **claude**: `09_examples_data_high.md` 再構築 (2922→3268 行, パイプライン修正後 A3.1 §N.N.N capture が初めて正常動作). Method label table + 新規 capture された 3 個の §N.N.N segment を含む.
- **notebooklm**: バケット 16 (`16_fnd_pharma_pc_pp.md`) 再構築 (Method label table 含む).
- **gemini**: bundle 変更が KB delta と同期 (gem は KB グラウンディング経由で自動取得).

### パイプライン / ビルドスクリプト修正 (重要)

- **`ai_platforms/claude_projects/dev/scripts/extract_examples_data.py`** parents[3]→parents[4] パスバグ修正: Phase 6.5 reorg-A で導入された path regression (スクリプトが 1 階層深く移動したが parents[] インデックスが同期されなかった). 影響: 全 28 domains が誤って missing 報告, A3.1 smoke は別の working config 起因で見落とし (smoke は dev/ で実行, 本番パスは異なる). C4 再構築時に実戦発火 → 修正 → 3 bundle 再構築成功 + 3268 行 examples bundle (§N.N.N capture 含む).

### 検証

- **B1 UI sanity** (Chrome MCP fire-and-forget): 4 問 × 3 プラットフォーム = 12 セル = **10 PASS+ + 2 PASS + 0 PARTIAL + 0 FAIL = 100% PASS** (Gemini 4 セルは §0.A により除外).
  - Q-S1 BECAT EXTRACTION: 3/3 PASS
  - Q-S2 PP RELREC Method (v1.3→v1.4 メイントリガー): 3/3 PASS+ (Claude paper PARTIAL → A3.1 パイプライン修正後 UI PASS+)
  - Q-S3 TR TRSTRESN/TRSTRESU typo: 3/3 PASS
  - Q-S4 DI ドメイン (NotebookLM バケット 25): 3/3 PASS
- **B2 R4 17 問全量リグレッション** (元 Gemini 専用スコープ): **N/A** — Gemini sanity テスト停止 (§0.A 参照; 最適化継続, テスト不継続).
- **Q-S2 再構築後 sanity 再テスト**: ユーザー指示で SKIPPED (grep レベルのコンテンツ検証で十分と判断).
- **C2 UNSOURCED N=80 サンプリング**: 75 RI + 0 XLSX + 0 HALLUCINATED + 5 NEEDS_REVIEW (累計 N=80; v1.3 N=40 HIGH + v1.4 +40 LOW; HIGH プールは v1.3 で枯渇).
- **C1 section_coverage**: P4b 決定的部分の再実行完了 — FULL_COVERAGE 101→137, SKELETON 67→46. md_atoms は pre-v1.3 状態のまま (LLM パイプライン再実行は v1.5 に C1-bis として延期).

### 既知の問題 (v1.5 へ延期 — KNOWN_LIMITATIONS §0 参照)

- **C1-bis フルパイプライン LLM 再実行**: P2 増分 + P4a 順方向マッチング + P4b (決定的部分は C1 で完了).
- **C1-ter post-P6 Makefile gate**: section_coverage 安定性 gate.
- **C2 KB_INTERNAL_CROSSREF 新分類カテゴリ**: N=80 サンプリングが現行 4 クラス分類器を超える新カテゴリの必要性を明らかに.
- **C2 3 件の deep paraphrase atoms manual review**: 5 件の NEEDS_HUMAN_REVIEW のうち 3 件は deep paraphrase で人的判断待ち.
- **C3 NotebookLM screenshot チュートリアル (Chrome MCP)**: v1.4 DEPLOY_GUIDE はテキストレベルのリマインダー; screenshot キャプチャは延期.
- **Tier B 156 セクション + 全 437 UNSOURCED + Phase 7 RAG+KG**: すべて v1.3 §二 からの carry.

### v1.3 → v1.4 アップグレード手順

セルフホストユーザー向け:

1. **sanity 覆盖 3 プラットフォーム (ChatGPT / Claude / NotebookLM)**: プラットフォームの system prompt を `self_deploy/<platform>/system_prompt.md` (または `instructions.md`) で置き換え; uploads を `self_deploy/<platform>/uploads/` の対応する bundle ファイルで置き換え. 詳細手順は `.work/07_release_v1_4/V1_4_DEPLOY_GUIDE.md`.
2. **Gemini**: ユーザー自検. v1.4 は v9 system_prompt + Method label anchor + KB delta 増分を提供しますが, 本プラットフォームは **sanity テスト覆盖なし** — 回答正確性はユーザー自身で検証, 高正確性シナリオでは他 3 プラットフォームを推奨.
3. **NotebookLM バケット 25** (v1.3 carry): 既存デプロイに古いソース `25_td_meta_ti_ts_oi.md` が残っている場合, `25_td_meta_ti_ts_oi_di.md` をアップロード後 **古いソースを手動削除** してください (43 → 42). v1.4 DEPLOY_GUIDE に目立つリマインダー.

**タグ**: `v1.4-company-release`

---

# SDTM ナレッジベース — Release v1.3 変更履歴 (日本語)

> タグ: `v1.3-company-release` (リリース: 2026-05-20)
> 前バージョン: `v1.2-company-release` (2026-05-19)
> 動機: KB pass — PP RELREC OA-4 欠落 + BECAT EXTRACTION prompt-KB 乖離 + Tier B 部分修復 + 4 プラットフォーム再構築 + ライト sanity 14-15/16 PASS

## 概要

v1.3 は**ナレッジベース pass 級**リリースです — v1.0 以来最大規模のコンテンツ更新. 本バージョンは KB を直接修正し, 更新されたソースから 4 プラットフォーム全バンドルを再構築して, 4 つのデプロイ済み AI プラットフォームでエンドツーエンドの配信を検証しています. Gemini system prompt (v8.1, 525 行) は v1.2 から**変更なし**; v1.4 の prompt フルスタックリファクタリングは延期.

## v1.3 (2026-05-20) — KB pass + 4 プラットフォーム再構築 + ライト sanity

**タイプ**: ナレッジベース pass (v1.0 以来最大のコンテンツ変更; prompt のみの刷新ではない)

### KB 変更 (11 ファイル修正)

- **PP/examples.md** — §6.3.5.9.3 RELREC Method クイックリファレンスを追加 (Method A/B/C/D テーブル + Method C の省略形 relrec.xpt 1 件). 06 Deep Verification プロジェクトから引き継いだ OA-4 欠落を解消. (バンドルで +2,620 行)
- **BE/spec.md** — L111: CDISC 標準例 COLLECTION / PREPARATION / TRANSPORT の隣に `EXTRACTION` をスポンサー拡張可能な第 4 の例として追加. KB と Gemini v8.1 prompt L272 の表現を揃える.
- **TR/spec.md** (§6.3.12.2) — 列ヘッダー typo を修正: TR 結果表示テーブルの `TRSTRESN` → `TRSTRESU`.
- **Tier B 修復 (その他 8 ファイル)** — 高密度 shall/must セクション 10 件を修復: §2.7 SDTM 変数規則, §6.4.2 FA 命名, §7.2.1 Trial Arms Example 4, §7.3.2/§7.3.3 TD/TM, §4.5.1.2 Tests Not Done, §6.4.3 FA --OBJ, §7.2.1.1 TA Distinguishing, §4.3.5.

### プラットフォーム別バンドル変更

- **chatgpt**: 3 ファイル更新 — `04_specs_and_context.md` (+284), `05_domain_assumptions.md` (+333), `06_domain_examples_all.md` (+5,432)
- **gemini**: 3 ファイル更新 — `01_navigation_and_routing.md` (+3,103), `02_specs_and_assumptions.md` (+617), `03_domains_examples.md` (+5,432)
- **notebooklm**: 7 ファイル更新 + 1 ファイルリネーム (`25_td_meta_ti_ts_oi.md` → `25_td_meta_ti_ts_oi_di.md`, バケット名に DI を反映)
- **claude**: 5 ファイル更新 — `02_chapters.md`, `03_model_structure.md`, `06_assumptions_all.md`, `09_examples_data_high.md` (+592), `10_examples_data_others.md`

### ビルドスクリプト変更 (防御的強化)

- ChatGPT `merge_for_chatgpt.py`: `expected_segments` をハードコードの `63/64/63` から動的 `len(_collect_domain_assumptions())` に変更. セグメント数リグレッションなし; delta >5% 時は warn (fail ではない).
- NotebookLM 新規 `validate_bucket_coverage.py`: 190/190 KB ファイルがバケットに到達, 陳腐化参照 0 件, 未ルーティングドメイン 0 件.

### 検証

- **フェーズ B クロスプラットフォーム delta oracle**: 4 つのバイト完全等式 PASS (ChatGPT 04 delta = NotebookLM バケット 10 delta = Gemini 02 部分 delta (BE/spec 変更等)). サイレントロス 0 件.
- **フェーズ C ライト sanity (4 問 × 4 プラットフォーム = 16 セル)**: 14-15/16 PASS.
  - Q-S1 BECAT EXTRACTION: 4/4 PASS (2 PASS+)
  - Q-S2 PP RELREC 4 メソッド: Claude PASS+, NotebookLM PASS+, ChatGPT PARTIAL (IDVAR 組み合わせ正確, Method ラベルずれ), Gemini FAIL (prompt bloat — v1.4 継続)
  - Q-S3 TR TRSTRESN/TRSTRESU typo: 4/4 PASS (2 PASS+)
  - Q-S4 DI ドメイン / バケット 25 リネーム: NotebookLM PASS+ (フッターで `25_td_meta_ti_ts_oi_di.md` 引用), Claude PASS+, Gemini PASS, ChatGPT PASS 推定
- **UNSOURCED_MANUAL N=40 サンプル**: 0% HALLUCINATED (80% REASONABLE_INFERENCE + 20% DERIVED_FROM_XLSX). Rule D `scientist` レビュアーが確認.
- **system_prompt 監査**: 4 プラットフォーム全体で 20/20 grep プローブ PASS (陳腐化した数値参照 0 件).

### 既知の問題 (v1.4 へ延期 — KNOWN_LIMITATIONS §0 参照)

- **Gemini PP RELREC 取得の弱さ** (フェーズ C Q-S2 FAIL): Gemini v8.1 prompt bloat (525 行, 化石レイヤーとしての 17 件 CO-N ルール) が PP RELREC の KB グラウンディング失敗を引き起こす. v1.4 主要継続: 4 プラットフォーム全 prompt フルスタックリファクタリング (~200 行クリーン版, regex ゲート制御 CO-N ルール).
- **437 件 UNSOURCED_MANUAL 原子の全量分類**: v1.3 は N=40 のサンプリングのみ. 全量は延期.
- **Tier B セクション 11-25 + 全 level-2 Tier B**: v1.3 はランク 11-20 (10 セクション) を修復. 残り約 156 セクションは延期.
- **R4 全 17 問 Gemini リグレッション**: v1.3 はライト sanity 4 問 × 4 プラットフォームを使用; Pro 専用 R4 はクォータ制約により延期.
- **section_coverage.jsonl フルパイプライン再実行**: ベースラインはバックアップ済み; 完全再実行は v1.4 へ延期.

### v1.2 → v1.3 アップグレード手順

セルフホストユーザー向け:

1. **全 4 プラットフォーム**: `self_deploy/<platform>/uploads/` のファイルで uploads を置き換える.
2. **NotebookLM**: `25_td_meta_ti_ts_oi_di.md` をアップロードし, 古い `25_td_meta_ti_ts_oi.md` を NotebookLM のソースリストから**削除** (ソース数が 43 から 42 に減少するはず).
3. **System prompts / instructions**: 変更不要 (Gemini v8.1 + 他 3 プラットフォームの prompt は v1.2 から変更なし).

**タグ**: `v1.3-company-release`

---

## v1.2 (2026-05-19) — Gemini 専用 prompt 刷新 v7.1 → v8.1

> タグ: `v1.2-company-release` (リリース: 2026-05-19)
> 前バージョン: `v1.1-company-release` (2026-05-15)
> 動機: SMOKE_V4 R3 (2026-05-19) の Gemini v7.1 リグレッション → v8.1 system prompt 修正

v1.2 は v1.1 の **Gemini 専用 system prompt 刷新**です. ナレッジベース / 4 プラットフォーム uploads / 全メタ文書 / 他 3 プラットフォーム (Claude / ChatGPT / NotebookLM) の system prompt はすべて v1.1 と同じ. **`self_deploy/gemini/system_prompt.md` のみを置換**しました (v7.1 → v8.1, 422 → 525 行, +24%).

### 動機: SMOKE_V4 R3 における Gemini リグレッション

v1.1 を 4 プラットフォームへデプロイ後, 2026-05-19 に完全リグレッションテスト (SMOKE_V4 R3) を実施. 4 プラットフォーム中 3 つが R1 ベースラインを維持:

- **Claude v2.6**: 17/17 (維持)
- **ChatGPT v2.2**: 17/17 (微増)
- **NotebookLM v2**: 15.5/17 (Q9 PUNT + Q11 PARTIAL は RAG アーキテクチャ制約, 想定内)
- **Gemini v7.1**: **13/17 (4 FAIL)** — R1 16/17 から後退

### v8.1 変更概要

4-prong fix: CO-4 入口ガード (biospecimen キーワード) + CO-2f ファイル形式 ground rule + CO-1e IS スコープシフト v3.3→v3.4 + CO-5 デフォルトリフレクション (SDTM-regex KB ダブルチェック). 6 件のレビュアー駆動修正 (H1/H2/M1/M2/L1/L2). 詳細は完全版 CHANGELOG.ja.md 参照.

### 検証

- v8.1 dry-run: 4/4 PASS, Gemini 3.1 Pro (R3 ベースラインと同 model).
- Rule D #16 (`pr-review-toolkit:code-reviewer`): PASS_WITH_OBSERVATIONS, 6 件の reconcile fix を適用.
- Rule D #17 (`oh-my-claudecode:verifier`): APPROVE 0 ブロッカー.

**タグ**: `v1.2-company-release`
