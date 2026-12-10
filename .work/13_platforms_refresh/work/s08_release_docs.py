"""S8: update releases/v1.5 top-level docs (run once from repo root; idempotency not needed)."""
from pathlib import Path

R = Path("releases/v1.5")


def sub(path, old, new):
    p = R / path
    s = p.read_text(encoding="utf-8")
    assert old in s, (path, old[:40])
    p.write_text(s.replace(old, new, 1), encoding="utf-8")


# ---------- README ----------
for lang in ("zh", "en", "ja"):
    sub(f"README.{lang}.md", "# SDTM Pedia v1.0", "# SDTM Pedia v1.5")

sub("README.zh.md",
    "本版本可在 Claude Projects、ChatGPT GPTs、Gemini Gems 和 NotebookLM 四类平台上使用。普通用户通常只需要访问已经配置好的实例；需要自行配置或维护实例的管理员，可查看对应平台的管理员部署指南。",
    "本版本提供五种部署方式：Claude Projects、Claude Skills、ChatGPT Projects、Gemini Skills 和 Gemini Notebook（原 NotebookLM）。"
    "ChatGPT 自定义 GPT（2026-12-11 退役）和 Gemini Gems（个人账号 2026-12-17 移除）已由平台下线，v1.5 改用上述替代方式。"
    "普通用户通常只需要访问已经配置好的实例；需要自行配置或维护实例的管理员，可查看对应平台的管理员部署指南。\n\n"
    "知识库版本：Claude Skills 包收录 2026-11-28 版知识库（`kb-2026.11.28`）；其余四个平台的包沿用 v1.4 生成的文件（2026-05-22 版知识库），尚未包含 2026-11-28 的 194 个文件修订。")
sub("README.en.md",
    "This release can be used through Claude Projects, ChatGPT GPTs, Gemini Gems, and NotebookLM. Most users only need access to an already configured instance. Administrators who need to configure or maintain an instance can use the platform-specific administrator guides.",
    "This release offers five deployment options: Claude Projects, Claude Skills, ChatGPT Projects, Gemini Skills, and Gemini Notebook (formerly NotebookLM). "
    "ChatGPT custom GPTs (retired 2026-12-11) and Gemini Gems (removed from personal accounts on 2026-12-17) have been discontinued by the platforms, so v1.5 uses the replacements above. "
    "Most users only need access to an already configured instance. Administrators who need to configure or maintain an instance can use the platform-specific administrator guides.\n\n"
    "Knowledge base version: the Claude Skills bundle contains the knowledge base as of 2026-11-28 (`kb-2026.11.28`). The bundles for the other four platforms reuse the files generated for v1.4 (knowledge base as of 2026-05-22) and do not yet include the 194 files revised on 2026-11-28.")
sub("README.ja.md",
    "本リリースは Claude Projects、ChatGPT GPTs、Gemini Gems、NotebookLM で利用できます。通常のユーザーは、すでに設定済みのインスタンスにアクセスすれば十分です。自分で設定または保守する管理者は、各プラットフォームの管理者向けガイドを参照してください。",
    "本リリースでは、Claude Projects、Claude Skills、ChatGPT Projects、Gemini Skills、Gemini Notebook（旧 NotebookLM）の 5 つのデプロイ方法を提供します。"
    "ChatGPT のカスタム GPT（2026-12-11 提供終了）と Gemini の Gems（個人アカウントでは 2026-12-17 に削除）は各プラットフォームで提供が終了したため、v1.5 では上記の代替手段を使用します。"
    "通常のユーザーは、すでに設定済みのインスタンスにアクセスすれば十分です。自分で設定または保守する管理者は、各プラットフォームの管理者向けガイドを参照してください。\n\n"
    "ナレッジベースのバージョン：Claude Skills 用パッケージには 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）を収録しています。他の 4 プラットフォーム向けパッケージは v1.4 で生成したファイル（2026-05-22 時点のナレッジベース）を引き続き使用しており、2026-11-28 に改訂された 194 ファイルはまだ反映されていません。")

# ---------- USER_GUIDE platform table ----------
UG = {
    "zh": ("""| 复杂标准问题和跨域推理 | Claude Projects | 适合较长上下文和多步解释。 |
| 团队日常查询和共享 | ChatGPT GPTs | 入口熟悉，适合组织内部使用。 |
| 长上下文查询和开放式比较 | Gemini Gems | 适合较大范围的资料综合。 |
| 严格来源边界和引用回查 | NotebookLM | 适合希望回答严格基于已上传来源的场景。 |""",
           """| 复杂标准问题和跨域推理 | Claude Projects | 适合较长解释和多步推理；组织内共享需 Team / Enterprise。 |
| 完整变量定义与受控术语取值 | Claude Skills | 收录最新版完整知识库（`kb-2026.11.28`），按需读取原始文件。 |
| 团队日常查询和共享 | ChatGPT Projects | 入口熟悉；可邀请协作者或通过链接加入（Plus 最多 10 人）。 |
| 长上下文查询和开放式比较 | Gemini Skills | 适合较大范围的资料综合；v1.4 起未做回归测试。 |
| 严格来源边界和引用回查 | Gemini Notebook（原 NotebookLM） | 回答严格基于已上传来源；免费版即可部署。 |"""),
    "en": ("""| Complex standards reasoning and cross-domain explanation | Claude Projects | Strong fit for longer explanations and multi-step interpretation. |
| Team sharing and everyday lookup | ChatGPT GPTs | Familiar entry point for many organizations. |
| Long-context synthesis and broad comparison | Gemini Gems | Useful for broader source synthesis. |
| Strict source boundary and citation review | NotebookLM | Best when answers should stay close to uploaded source material. |""",
           """| Complex standards reasoning and cross-domain explanation | Claude Projects | Strong fit for longer explanations and multi-step reasoning; sharing within an organization requires Team / Enterprise. |
| Full variable definitions and controlled terminology values | Claude Skills | Contains the latest complete knowledge base (`kb-2026.11.28`) and reads the original files as needed. |
| Team sharing and everyday lookup | ChatGPT Projects | Familiar entry point; invite collaborators or let them join by link (up to 10 on Plus). |
| Long-context synthesis and broad comparison | Gemini Skills | Useful for broader source synthesis; not regression-tested since v1.4. |
| Strict source boundary and citation review | Gemini Notebook (formerly NotebookLM) | Answers stay within the uploaded sources; the free plan is sufficient. |"""),
    "ja": ("""| 複雑な標準解釈やクロスドメイン説明 | Claude Projects | 長めの説明と多段階の解釈に向いています。 |
| チーム共有と日常的な検索 | ChatGPT GPTs | 多くの組織で使いやすい入口です。 |
| 長い文脈の総合と広い比較 | Gemini Gems | 広い範囲の資料をまとめる場面に向いています。 |
| 厳格な出典境界と引用確認 | NotebookLM | アップロード済み資料に近い回答を求める場面に向いています。 |""",
           """| 複雑な標準解釈やクロスドメイン説明 | Claude Projects | 長めの説明と多段階の解釈に向いています。組織内での共有には Team / Enterprise が必要です。 |
| 変数定義と統制用語の値の全体確認 | Claude Skills | 最新の完全なナレッジベース（`kb-2026.11.28`）を収録し、必要に応じて元のファイルを参照します。 |
| チーム共有と日常的な検索 | ChatGPT Projects | 使い慣れた入口です。共同作業者の招待やリンクからの参加が可能です（Plus は最大 10 人）。 |
| 長い文脈の総合と広い比較 | Gemini Skills | 広い範囲の資料をまとめる場面に向いています。v1.4 以降回帰テストは未実施です。 |
| 厳格な出典境界と引用確認 | Gemini Notebook（旧 NotebookLM） | アップロード済みのソースに基づいて回答します。無料プランでデプロイできます。 |"""),
}
for lang, (old, new) in UG.items():
    sub(f"USER_GUIDE.{lang}.md", old, new)

# ---------- KNOWN_LIMITATIONS: v1.5 section before §0 ----------
KL = {
    "zh": ("release: v1.4", "## 0. v1.4 审计范围 (2026-05-22 更新)", """## v1.5 平台变更说明 (2026-12-10)

- **部署方式变更**：ChatGPT 自定义 GPT 于 2026-12-11 退役，改用 ChatGPT Projects；Gemini Gems 在个人账号上由 skills 取代（2026-12-17 移除），改用 Gemini Skills；NotebookLM 更名为 Gemini Notebook；新增 Claude Skills。Claude Projects 继续使用经典版项目。
- **知识库版本不一致**：Claude Skills 包收录 2026-11-28 版知识库（`kb-2026.11.28`）；Claude Projects、ChatGPT、Gemini、Gemini Notebook 四个包沿用 v1.4 生成的文件（2026-05-22 版知识库），尚未包含 2026-11-28 补修的 194 个文件。按当前知识库重新生成这四个包列为后续工作。
- **未重新测试**：v1.5 未在各平台重新运行测试集。站点和本页引用的得分均为 2026-04 至 2026-05 在旧部署方式（Claude Projects、ChatGPT GPT、Gemini Gem、NotebookLM）上的历史记录，不代表新部署方式的表现。Claude Skills 仅在 Claude Code 上做过 3 题本机自测。
- **指令改动**：ChatGPT、Gemini、Gemini Notebook 的指令只改了平台称呼和参考文件读取方式的描述，内容规则未变；这些改动未经平台实测。
- **平台条件**：各平台的套餐、上限与共享方式以 2026-12-10 查阅的官方说明为准，此后可能变化。

以下 §0 起为 v1.4 的原始说明，保留作记录。

"""),
    "en": ("release: v1.4", "## 0. v1.4 Audit Scope (updated 2026-05-22)", """## v1.5 Platform Changes (2026-12-10)

- **Deployment changes**: ChatGPT custom GPTs are retired as of 2026-12-11, so v1.5 uses ChatGPT Projects. Gemini Gems are replaced by skills on personal accounts (removed 2026-12-17), so v1.5 uses Gemini Skills. NotebookLM has been renamed Gemini Notebook. Claude Skills is new. Claude Projects continues to use classic projects.
- **Different knowledge base versions**: the Claude Skills bundle contains the knowledge base as of 2026-11-28 (`kb-2026.11.28`). The Claude Projects, ChatGPT, Gemini and Gemini Notebook bundles reuse the files generated for v1.4 (knowledge base as of 2026-05-22) and do not yet include the 194 files revised on 2026-11-28. Regenerating these four bundles from the current knowledge base is planned as follow-up work.
- **Not re-tested**: the test set was not re-run on any platform for v1.5. The scores quoted on the site and on this page are historical records from April–May 2026 on the former deployment methods (Claude Projects, ChatGPT GPT, Gemini Gem, NotebookLM) and do not describe the new methods. Claude Skills has only a 3-question local self-test in Claude Code.
- **Instruction changes**: the ChatGPT, Gemini and Gemini Notebook instructions changed only in platform names and in how they describe reading the reference files; the content rules are unchanged. These changes have not been tested on the platforms.
- **Platform conditions**: plans, limits and sharing options follow the official documentation as checked on 2026-12-10 and may change afterwards.

Section 0 onward is the original v1.4 text, kept for the record.

"""),
    "ja": ("release: v1.4", "## 0. v1.4 監査範囲 (2026-05-22 更新)", """## v1.5 プラットフォーム変更の説明 (2026-12-10)

- **デプロイ方法の変更**：ChatGPT のカスタム GPT は 2026-12-11 に提供終了となるため ChatGPT Projects に、Gemini の Gems は個人アカウントで skills に置き換えられた（2026-12-17 削除）ため Gemini Skills に変更しました。NotebookLM は Gemini Notebook に名称変更されました。Claude Skills を新たに追加しました。Claude Projects は引き続き従来版のプロジェクトを使用します。
- **ナレッジベースのバージョンの違い**：Claude Skills 用パッケージには 2026-11-28 時点のナレッジベース（`kb-2026.11.28`）を収録しています。Claude Projects、ChatGPT、Gemini、Gemini Notebook の 4 パッケージは v1.4 で生成したファイル（2026-05-22 時点のナレッジベース）を引き続き使用しており、2026-11-28 に改訂された 194 ファイルはまだ反映されていません。この 4 パッケージを現在のナレッジベースから再生成する作業は今後の課題です。
- **再テスト未実施**：v1.5 ではいずれのプラットフォームでもテストセットを再実行していません。サイトおよび本ページに記載の得点は、2026 年 4～5 月に旧デプロイ方法（Claude Projects、ChatGPT GPT、Gemini Gem、NotebookLM）で得た過去の記録であり、新しいデプロイ方法での結果ではありません。Claude Skills は Claude Code 上で 3 問の自己テストを行ったのみです。
- **指示文の変更**：ChatGPT、Gemini、Gemini Notebook の指示文で変更したのは、プラットフォームの呼称と参照ファイルの読み込み方法に関する記述のみで、内容上のルールは変わっていません。これらの変更はプラットフォーム上で検証していません。
- **プラットフォームの条件**：各プラットフォームのプラン、上限、共有方法は 2026-12-10 時点の公式ドキュメントに基づいており、その後変更される可能性があります。

以下の §0 以降は v1.4 の元の記載であり、記録として残しています。

"""),
}
for lang, (fm, anchor, block) in KL.items():
    sub(f"KNOWN_LIMITATIONS.{lang}.md", fm, "release: v1.5")
    sub(f"KNOWN_LIMITATIONS.{lang}.md", anchor, block + anchor)

# ---------- CHANGELOG: prepend v1.5 ----------
CL_EN = """# SDTM Knowledge Base — Release v1.5 Changelog (EN)

> Version: v1.5 (prepared 2026-12-10; not yet tagged or published)
> Previous release: `v1.4-company-release` (2026-05-22)
> Driver: platform deployment methods changed in 2026 (ChatGPT custom GPTs retired, Gemini Gems replaced by skills, NotebookLM renamed Gemini Notebook); Claude Skills added.

## v1.5 — Platform refresh + Claude Skills

### Deployment methods

| Bundle | v1.4 | v1.5 | Knowledge base |
| --- | --- | --- | --- |
| Claude | Claude Projects | Claude Projects (classic projects) | 2026-05-22 (files from v1.4, unchanged) |
| Claude Skills | — | New: `sdtm-pedia` skill (SKILL.md + full knowledge base) | 2026-11-28 (`kb-2026.11.28`) |
| ChatGPT | Custom GPT | ChatGPT Projects | 2026-05-22 (files from v1.4, unchanged) |
| Gemini | Gem | Gemini skill (`sdtm-pedia` folder) | 2026-05-22 (files from v1.4, unchanged) |
| Gemini Notebook | NotebookLM | Gemini Notebook (formerly NotebookLM) | 2026-05-22 (files from v1.4, unchanged) |

The four bundles built from v1.4 files do not yet include the 194 files revised in the 2026-11-28 knowledge base repair; Claude Skills is the most current bundle.

### Changes

- All 15 administrator guides (5 deployments x zh / en / ja) rewritten for the current platform screens, plans, limits and sharing options (official documentation checked 2026-12-10).
- Claude Skills bundle added: `SKILL.md` plus the knowledge base at `kb-2026.11.28` (296 files) under `kb/`; importable ZIP `sdtm-pedia-skill_v1.5.zip` built by `tools/build_claude_skill.py`.
- Gemini bundle restructured as a skill folder: `sdtm-pedia/SKILL.md` (former instructions with skill frontmatter) plus the 4 reference files.
- Instructions: platform names updated in the ChatGPT, Gemini and Gemini Notebook instructions; the Gemini instructions no longer assume full-context injection. Content rules unchanged.
- Knowledge files of the four carried-over bundles are byte-identical to v1.4.
- README, User Guide, Platform Selection and Known Limitations updated for the new platform names.

### Verification

- Claude Skills: 3-question local self-test in Claude Code 2.1.341, 3/3 correct with the skill invoked automatically. Not tested on claude.ai.
- No other platform was re-tested for v1.5; earlier scores remain historical records of the former deployment methods.

---

"""
CL_ZH = """# SDTM 知识库 — Release v1.5 变更说明 (中文)

> 版本：v1.5（2026-12-10 准备，尚未打标签或发布）
> 上一版：`v1.4-company-release`（2026-05-22）
> 起因：2026 年各平台部署方式变化（ChatGPT 自定义 GPT 退役、Gemini Gems 由 skills 取代、NotebookLM 更名 Gemini Notebook）；新增 Claude Skills。

## v1.5 — 平台更新 + Claude Skills

### 部署方式

| 部署包 | v1.4 | v1.5 | 知识库版本 |
| --- | --- | --- | --- |
| Claude | Claude Projects | Claude Projects（经典版项目） | 2026-05-22（沿用 v1.4 文件，未改动） |
| Claude Skills | — | 新增：`sdtm-pedia` skill（SKILL.md + 完整知识库） | 2026-11-28（`kb-2026.11.28`） |
| ChatGPT | 自定义 GPT | ChatGPT Projects | 2026-05-22（沿用 v1.4 文件，未改动） |
| Gemini | Gem | Gemini skill（`sdtm-pedia` 文件夹） | 2026-05-22（沿用 v1.4 文件，未改动） |
| Gemini Notebook | NotebookLM | Gemini Notebook（原 NotebookLM） | 2026-05-22（沿用 v1.4 文件，未改动） |

沿用 v1.4 文件的四个部署包尚未包含 2026-11-28 知识库补修的 194 个文件；Claude Skills 为最新版本。

### 变更内容

- 15 份管理员部署指南（5 种部署方式 × 中 / 英 / 日）按各平台现行界面、套餐、上限和共享方式重写（官方说明 2026-12-10 查阅）。
- 新增 Claude Skills 包：`SKILL.md` 加 `kb/` 下的 `kb-2026.11.28` 知识库（296 个文件）；可导入的 ZIP `sdtm-pedia-skill_v1.5.zip` 由 `tools/build_claude_skill.py` 生成。
- Gemini 包改为 skill 文件夹结构：`sdtm-pedia/SKILL.md`（原指令加 skill 元数据）+ 4 个参考文件。
- 指令：ChatGPT、Gemini、Gemini Notebook 指令中的平台称呼已更新；Gemini 指令不再假定全量载入。内容规则未变。
- 沿用的四个部署包中，知识文件与 v1.4 逐字节一致。
- README、用户手册、平台选择和已知限制按新的平台名称更新。

### 验证

- Claude Skills：在 Claude Code 2.1.341 上做 3 题本机自测，skill 均自动调用，3/3 正确；未在 claude.ai 上测试。
- 其他平台在 v1.5 未重新测试；此前的得分保留为旧部署方式的历史记录。

---

"""
CL_JA = """# SDTM ナレッジベース — Release v1.5 変更履歴 (日本語)

> バージョン：v1.5（2026-12-10 準備。タグ付け・公開は未実施）
> 前リリース：`v1.4-company-release`（2026-05-22）
> 背景：2026 年に各プラットフォームのデプロイ方法が変更されたこと（ChatGPT のカスタム GPT の提供終了、Gemini の Gems から skills への移行、NotebookLM から Gemini Notebook への名称変更）。Claude Skills を追加。

## v1.5 — プラットフォーム更新 + Claude Skills

### デプロイ方法

| パッケージ | v1.4 | v1.5 | ナレッジベース |
| --- | --- | --- | --- |
| Claude | Claude Projects | Claude Projects（従来版プロジェクト） | 2026-05-22（v1.4 のファイルを変更なしで使用） |
| Claude Skills | — | 新規：`sdtm-pedia` skill（SKILL.md + 完全なナレッジベース） | 2026-11-28（`kb-2026.11.28`） |
| ChatGPT | カスタム GPT | ChatGPT Projects | 2026-05-22（v1.4 のファイルを変更なしで使用） |
| Gemini | Gem | Gemini skill（`sdtm-pedia` フォルダ） | 2026-05-22（v1.4 のファイルを変更なしで使用） |
| Gemini Notebook | NotebookLM | Gemini Notebook（旧 NotebookLM） | 2026-05-22（v1.4 のファイルを変更なしで使用） |

v1.4 のファイルを使用する 4 パッケージには、2026-11-28 のナレッジベース補修で改訂された 194 ファイルはまだ反映されていません。最新の内容は Claude Skills 用パッケージです。

### 変更内容

- 管理者向けガイド 15 件（5 つのデプロイ方法 × 中国語 / 英語 / 日本語）を、各プラットフォームの現在の画面、プラン、上限、共有方法に合わせて書き直しました（公式ドキュメントは 2026-12-10 に確認）。
- Claude Skills 用パッケージを追加：`SKILL.md` と、`kb/` 配下の `kb-2026.11.28` 時点のナレッジベース（296 ファイル）。インポート用 ZIP `sdtm-pedia-skill_v1.5.zip` は `tools/build_claude_skill.py` で生成します。
- Gemini 用パッケージを skill のフォルダ構成に変更：`sdtm-pedia/SKILL.md`（従来の指示文に skill のメタデータを追加）と参照ファイル 4 個。
- 指示文：ChatGPT、Gemini、Gemini Notebook の指示文でプラットフォームの呼称を更新し、Gemini の指示文は全量読み込みを前提としない記述に変更しました。内容上のルールは変わっていません。
- v1.4 から引き継いだ 4 パッケージのナレッジファイルは v1.4 とバイト単位で同一です。
- README、ユーザーガイド、プラットフォームの選択、既知の制限事項を新しいプラットフォーム名に合わせて更新しました。

### 検証

- Claude Skills：Claude Code 2.1.341 で 3 問の自己テストを実施し、いずれも skill が自動的に呼び出され、3/3 正答。claude.ai 上では未テスト。
- その他のプラットフォームは v1.5 で再テストしていません。以前の得点は旧デプロイ方法での過去の記録として残しています。

---

"""
for name, block in (("CHANGELOG.md", CL_EN), ("CHANGELOG.en.md", CL_EN), ("CHANGELOG.zh.md", CL_ZH), ("CHANGELOG.ja.md", CL_JA)):
    p = R / name
    s = p.read_text(encoding="utf-8")
    head, sep, rest = s.partition("\n---\n")  # frontmatter end
    assert sep and head.startswith("---")
    body = rest.lstrip("\n")
    assert body.startswith("# ")
    p.write_text(head + sep + "\n" + block + "#" + body, encoding="utf-8")  # demote the v1.4 H1 to H2
print("done")
