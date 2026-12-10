# Claude Skills デプロイガイド

本ガイドは、SDTM Pedia を Claude の skill としてデプロイする管理者向けです。skill は `SKILL.md`（名前、説明、利用ルール）と完全なナレッジベース（`kb/` フォルダ、Markdown ファイル 296 個）で構成されます。Claude は説明文に基づき、SDTM に関する質問に対してこの skill を自動的に読み込み、必要なファイルを参照して回答します。

> **ナレッジベースのバージョン**：本 skill には 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）を収録しており、v1.5 の各パッケージの中で最新の内容です。他の 4 プラットフォーム向けパッケージは 2026-05-22 版のままです。また、他のパッケージと異なり圧縮・統合を行っていないため、変数定義、前提事項、例、統制用語の値をすべて含みます。

## 事前確認

| 項目 | 内容 |
| --- | --- |
| アカウント | Claude ヘルプセンターでは Free、Pro、Max、Ultra、Team、Enterprise のいずれでも skills を利用できると記載されています。一方、Claude の開発者向けドキュメントではカスタム skill を有料プランの機能としています。記載が一致しないため、ご自身のアカウントでの表示を優先してください。 |
| コード実行 | コード実行を有効にする必要があります。個人プランでは **Settings > Capabilities** で **Code execution and file creation**（新しい画面では **Create and edit files**）を有効にします。Team / Enterprise では組織の Owner が管理します（Team では既定で有効）。 |
| 資料 | リリースページの `sdtm-pedia-skill_v1.5.zip`（約 1.8 MB。ZIP の最上位は `sdtm-pedia/` フォルダ）、または本パッケージの `sdtm-pedia/` フォルダをご自身で圧縮したもの（フォルダが ZIP の最上位になるようにしてください）。 |
| データの取り扱い | 組織として本資料を Claude で使用してよいこと、データセキュリティ要件を満たしていることを確認してください。 |

## プラットフォームの要件と本パッケージ

| プラットフォームの要件（2026-12-10 確認） | 本パッケージ |
| --- | --- |
| ZIP の最上位に skill のフォルダを置き、その中に `SKILL.md` を含める | `sdtm-pedia/SKILL.md` |
| 名前は 64 文字まで。英小文字・数字・ハイフンのみで、“claude” と “anthropic” は使用不可 | `sdtm-pedia` |
| 説明は 200 文字まで（ヘルプセンター。開発者向けドキュメントでは 1,024 文字） | 177 文字 |
| `SKILL.md` の本文は 500 行未満を推奨 | 56 行 |
| ZIP のサイズとファイル数の上限：具体的な数値は非公開 | ZIP 約 1.8 MB、297 ファイル（展開後 約 9.5 MB） |

## デプロイ手順（claude.ai）

1. 上記のとおりコード実行を有効にします。
2. 左サイドバーの **Plugins**（または claude.ai/plugins）を開き、**Add** をクリックして **Upload plugin** を選び、`sdtm-pedia-skill_v1.5.zip` を選択します。サイドバーに **Customize** が表示されている場合は、**Customize > Skills** で **+** をクリックし、**+ Create skill**、**Upload a skill** の順に選びます。
3. アップロード後、一覧に `sdtm-pedia` が表示され、右側のスイッチがオンになっていることを確認します。スイッチがオフの skill は Claude に使用されません。
4. 新しい会話で SDTM に関する質問をします。公式ドキュメントによると、Claude は説明文に基づいて skill を自動的に呼び出すため、個別に指定する必要はありません。下記「基本確認」の質問を行います。

> 注：本プロジェクトでこの skill を実際に確認したのは Claude Code 上のみで、claude.ai でのアップロードと自動呼び出しはまだ確認していません。アップロード時に `skill.md` がないというエラーが表示された場合は、`SKILL.md` を小文字の `skill.md` に名前を変更して再度圧縮・アップロードし、管理者にお知らせください。

## Claude Code での利用（任意）

`sdtm-pedia/` フォルダを `~/.claude/skills/`（すべてのプロジェクトで利用）またはプロジェクトの `.claude/skills/` にコピーします。2026-12-10 に Claude Code 2.1.341 で自己テストを行い、3 問（変数の値、存在しない変数、日本語での質問）のいずれでも skill が自動的に呼び出され、ナレッジベースと一致する回答が得られました。

## 基本確認

- AE ドメインの `AESER` の値と Core 属性を質問し、Y / N および Core が Exp であることを根拠とともに回答することを確認します。
- `LBNRIND` の統制用語を質問し、コードリスト C78736 とその値を示すことを確認します。
- 存在しない変数（例：`AESEVGR`）について質問し、属性を作り出さずに、まず標準変数ではないと指摘することを確認します。

Claude が skill を呼び出さない場合は、コード実行と skill のスイッチがオンになっているかを確認し、質問に SDTM と明記してください。

回答の言語は、Claude アカウント設定の個人設定（personal preferences）に左右されることがあります。個人設定で特定の言語を指定していると、別の言語で質問してもその言語で回答される場合があります。

## チーム共有

- **Team / Enterprise**：作成した skill を特定の同僚と共有でき（グループとの共有は Enterprise のみ）、組織に公開（Publish to org）することもできます。
- **その他のプラン**：利用者がそれぞれ自分のアカウントに skill をアップロードします。
- プロジェクトの機密情報、患者レベルのデータ、匿名化されていないデータを入力しないよう周知してください。

## 保守

- 更新前に別の名前（例：フォルダ名と `SKILL.md` の `name` をともに `sdtm-pedia-test` に変更）でテスト用 skill をアップロードし、確認後に本番の skill を置き換えます。
- 更新日、担当者、変更概要、確認結果を記録します。

## 利用上の注意

本 skill は SDTM の調査・説明を補助するツールです。正式な申請、医学コーディング、プロジェクト単位のマッピング、品質管理は、組織の手順に従い担当者が確認してください。

## 公式ドキュメント（2026-12-10 確認）

- Use skills in Claude：https://support.claude.com/en/articles/12512180-use-skills-in-claude
- How to create custom skills：https://support.claude.com/en/articles/12512198
- Agent Skills の概要：https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- skill 作成のベストプラクティス：https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

画面構成やプランの条件は変更される場合があります。最新の情報は公式ドキュメントをご確認ください。
