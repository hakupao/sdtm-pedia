# Gemini Notebook（旧 NotebookLM）デプロイガイド

本ガイドは、SDTM Pedia を Gemini Notebook に自らデプロイする管理者向けです。notebook を新規作成し、42 個のソースファイルを追加して、カスタムチャット設定で指示文を登録します。

> **プラットフォームの変更**：NotebookLM は 2026-07-16 に **Gemini Notebook** に名称変更されました。引き続き独立した製品であり、既存の共有 notebook とリンクは自動的にリダイレクトされると Google Workspace の更新情報で案内されています（2026-12-10 の実機確認では、旧リンク `notebooklm.google.com/notebook/…` は `notebook.google.com/notebook/…` の同じ notebook に移動しました）。デプロイ手順は v1.4 とほぼ同じです。主な変更点は名称と、無料プランで本パッケージを収容できることです。
>
> **ナレッジベースのバージョン**：本パッケージのソースファイルは v1.4 向けに 2026-05-22 時点のナレッジベースから生成したものです。2026-11-28 のナレッジベース補修（`kb-2026.11.28`、194 ファイルを改訂）はまだ反映されていません。最新の内容が必要な場合は、GitHub 上の本リポジトリの `knowledge_base/` を直接ご覧ください。

## 事前確認

| 項目 | 内容 |
| --- | --- |
| アカウント | Google アカウントがあれば無料で利用できます。無料プランは 1 notebook あたり 50 ソースまでで、本パッケージを収容できます。有料プラン（Plus / Pro / Ultra）ではソース数と利用上限が緩和されます。 |
| 資料 | 本パッケージの `instructions.md`（チャットの指示文、約 8,100 文字）と `uploads/` 内のソースファイル 42 個。合計約 9.4 MB。`uploads/MANIFEST.md` は一覧表のため、アップロードしないでください。 |
| データの取り扱い | 組織として本資料を Gemini Notebook で使用してよいこと、データセキュリティ要件を満たしていることを確認してください。 |

## プラットフォームの上限と本パッケージ

| プラットフォームの上限（2026-12-10 確認） | 本パッケージ |
| --- | --- |
| 1 notebook あたりのソース数（メモを除く）：無料 50、Plus 100、Pro 300、Ultra 500 または 600 | 42 ソース |
| 1 ソースあたり 50 万語まで、ローカルからのアップロードは 200 MB まで | 最大のソースは約 30 万語 |
| Markdown（`.md`）に対応 | すべて `.md` |
| カスタムチャットの指示文の文字数上限：公式の記載なし | 約 8,100 文字 |

## デプロイ手順

1. Gemini Notebook（https://notebook.google.com/ ）を開き、`SDTM Pedia - Internal Reference` などの名前で notebook を作成します。
2. 左側の **Add sources**（または作成時のダイアログの **Upload a source**）をクリックし、`uploads/` 内の 42 個のソースファイルをアップロードします。`MANIFEST.md` はアップロードしないでください。
3. すべてのソースの処理が完了するまで待ち、ソース一覧が 42 件であることを確認します。v1.4 の notebook から更新する場合、ソースの差し替えは不要です（v1.4 とバイト単位で同一）。v1.2 以前の notebook のみ、旧ソース `25_td_meta_ti_ts_oi.md` を削除してください（新ファイルは `25_td_meta_ti_ts_oi_di.md`）。
4. **Chat** パネルで **Configure Chat** を選び、**Custom** を選択して `instructions.md` の内容をすべて貼り付け、必要に応じて回答の長さを選んで保存します。
5. 下記「基本確認」の質問を行います。

## 基本確認

- AE ドメインの `AESER` の意味と Core 属性を質問し、ソースを引用して回答することを確認します。
- `LBNRIND` の統制用語を質問し、コードリストを示すことを確認します。
- 存在しない変数（例：`AESEVGR`）について質問し、属性を作り出さずに標準変数ではないと指摘することを確認します。

注：Gemini Notebook は追加したソースのみに基づいて回答し、ソースの範囲外の質問には回答できない旨を示します。公式ヘルプには Web 検索などの試験的なエージェント機能も記載されていますが、既定の設定は説明されていません。

## チーム共有

- メールアドレスで共有：相手ごとに **Viewer** または **Editor** の権限を設定します。個人の Gmail アカウントでは最大 50 人まで共有でき、Google グループとは共有できません。
- 公開リンク：notebook を公開に設定すると、Google アカウントを持つユーザーはログイン後にリンクからアクセスできます。**Copy link to chat view** でチャット画面へのリンクをコピーすることもできますが、閲覧者がソースを参照できる場合があります。
- Editor 権限は少数の管理者に限定し、プロジェクトの機密情報、患者レベルのデータ、匿名化されていないデータを入力しないよう周知してください。

## 保守

- 更新前に別途作成したテスト用 notebook で確認し、問題がなければ本番 notebook のソースまたは指示文を更新します。
- 更新日、担当者、変更概要、確認結果を記録します。

## 利用上の注意

本 notebook は SDTM の調査・説明を補助するツールです。正式な申請、医学コーディング、プロジェクト単位のマッピング、品質管理は、組織の手順に従い担当者が確認してください。

## 公式ドキュメント（2026-12-10 確認）

- 名称変更のお知らせ：https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
- Workspace の更新情報（リダイレクト）：https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
- プランと上限：https://support.google.com/notebooklm/answer/16213268
- ソース：https://support.google.com/gemininotebook/answer/16215270
- notebook の作成と共有：https://support.google.com/gemininotebook/answer/16206563
- チャットの設定：https://support.google.com/gemininotebook/answer/16179559

画面構成やプランの条件は変更される場合があります。最新の情報は公式ドキュメントをご確認ください。
