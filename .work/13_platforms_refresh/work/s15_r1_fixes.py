"""S15: apply R1 review + Rule A fixes (run once from repo root)."""
from pathlib import Path
import json

def edit(p, pairs, count=1):
    p = Path(p); s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, (str(p), a[:70])
        s = s.replace(a, b) if count == 0 else s.replace(a, b, 1)
    p.write_text(s, encoding="utf-8")

SD = "releases/v1.5/self_deploy"
R = "releases/v1.5"

# ---- M1 tense: GPT retirement / Gems removal ----
edit(f"{SD}/chatgpt/tutorial.zh.md", [("> **平台变更**：ChatGPT 自定义 GPT 已于 2026-12-11 退役（部分获批延期的企业工作区为 2027-02-28），个人账号已不能新建 GPT。",
  "> **平台变更**：ChatGPT 自定义 GPT 定于 2026-12-11 退役（FedRAMP 工作区及获批延期的部分企业工作区为 2027-02-28），退役后 GPT 及其页面将无法访问；个人账号已不能新建 GPT。")])
edit(f"{SD}/chatgpt/tutorial.en.md", [("> **Platform change**: ChatGPT custom GPTs are retired as of 2026-12-11 (2027-02-28 for some enterprise workspaces with an approved deferral), and personal accounts can no longer create GPTs.",
  "> **Platform change**: ChatGPT custom GPTs are scheduled to retire on 2026-12-11 (2027-02-28 for FedRAMP workspaces and some enterprise workspaces with an approved deferral); after retirement, GPTs and their pages can no longer be opened. Personal accounts can no longer create GPTs.")])
edit(f"{SD}/chatgpt/tutorial.ja.md", [("> **プラットフォームの変更**：ChatGPT のカスタム GPT は 2026-12-11 に提供終了となり（延期が承認された一部の企業ワークスペースは 2027-02-28）、個人アカウントでは GPT を新規作成できなくなりました。",
  "> **プラットフォームの変更**：ChatGPT のカスタム GPT は 2026-12-11 に提供終了予定です（FedRAMP ワークスペースおよび延期が承認された一部の企業ワークスペースは 2027-02-28）。提供終了後は GPT とその画面にアクセスできなくなります。また、個人アカウントでは GPT を新規作成できなくなっています。")])
for lang, a, b in [
  ("zh", "Workspace 商业版账号的 Gems 保留至 2027-03，教育版至 2027-06。", "Workspace 商业版、企业版和非营利组织账号的 Gems 保留至 2027-03，教育版至 2027-06。"),
  ("en", "on Workspace business accounts Gems remain until March 2027, and on education accounts until June 2027.", "on Workspace business, enterprise and non-profit accounts Gems remain until March 2027, and on education accounts until June 2027."),
  ("ja", "Workspace のビジネス向けアカウントでは 2027 年 3 月まで、", "Workspace のビジネス向け、エンタープライズ向け、非営利団体向けアカウントでは 2027 年 3 月まで、"),
]:
    edit(f"{SD}/gemini/tutorial.{lang}.md", [(a, b)])
edit(f"{R}/README.zh.md", [("ChatGPT 自定义 GPT（2026-12-11 退役）和 Gemini Gems（个人账号 2026-12-17 移除）已由平台下线，v1.5 改用上述替代方式。",
  "ChatGPT 自定义 GPT 定于 2026-12-11 退役，Gemini Gems 在个人账号上已于 2026-11-17 转为只读并将于 2026-12-17 移除，v1.5 因此改用上述替代方式。")])
edit(f"{R}/README.en.md", [("ChatGPT custom GPTs (retired 2026-12-11) and Gemini Gems (removed from personal accounts on 2026-12-17) have been discontinued by the platforms, so v1.5 uses the replacements above. ",
  "ChatGPT custom GPTs are scheduled to retire on 2026-12-11, and on personal accounts Gemini Gems became read-only on 2026-11-17 and are removed on 2026-12-17, so v1.5 uses the replacements above. ")])
edit(f"{R}/README.ja.md", [("ChatGPT のカスタム GPT（2026-12-11 提供終了）と Gemini の Gems（個人アカウントでは 2026-12-17 に削除）は各プラットフォームで提供が終了したため、v1.5 では上記の代替手段を使用します。",
  "ChatGPT のカスタム GPT は 2026-12-11 に提供終了予定であり、Gemini の Gems は個人アカウントで 2026-11-17 に読み取り専用となり 2026-12-17 に削除されるため、v1.5 では上記の代替手段を使用します。")])
edit(f"{R}/PLATFORM_COMPARISON.zh.md", [("自定义 GPT 已于 2026-12-11 退役；", "自定义 GPT 定于 2026-12-11 退役；")])
edit(f"{R}/PLATFORM_COMPARISON.en.md", [("Custom GPTs retired on 2026-12-11;", "Custom GPTs scheduled to retire on 2026-12-11;")])
edit(f"{R}/PLATFORM_COMPARISON.ja.md", [("カスタム GPT は 2026-12-11 に提供終了。", "カスタム GPT は 2026-12-11 に提供終了予定。")])
edit(f"{R}/KNOWN_LIMITATIONS.zh.md", [("ChatGPT 自定义 GPT 于 2026-12-11 退役，改用", "ChatGPT 自定义 GPT 定于 2026-12-11 退役，改用"),
  ("Gemini Gems 在个人账号上由 skills 取代（2026-12-17 移除）", "Gemini Gems 在个人账号上由 skills 取代（2026-11-17 起只读，2026-12-17 移除）")])
edit(f"{R}/KNOWN_LIMITATIONS.en.md", [("ChatGPT custom GPTs are retired as of 2026-12-11, so", "ChatGPT custom GPTs are scheduled to retire on 2026-12-11, so"),
  ("Gemini Gems are replaced by skills on personal accounts (removed 2026-12-17)", "Gemini Gems are replaced by skills on personal accounts (read-only since 2026-11-17, removed on 2026-12-17)")])
edit(f"{R}/KNOWN_LIMITATIONS.ja.md", [("（2026-12-17 削除）", "（2026-11-17 から読み取り専用、2026-12-17 に削除）")])
for f in ("CHANGELOG.md", "CHANGELOG.en.md"):
    edit(f"{R}/{f}", [("(ChatGPT custom GPTs retired, Gemini Gems replaced by skills,", "(ChatGPT custom GPTs scheduled to retire on 2026-12-11, Gemini Gems replaced by skills,")])
edit(f"{R}/CHANGELOG.zh.md", [("（ChatGPT 自定义 GPT 退役、", "（ChatGPT 自定义 GPT 定于 2026-12-11 退役、")])
edit(f"{R}/CHANGELOG.ja.md", [("（ChatGPT のカスタム GPT の提供終了、", "（ChatGPT のカスタム GPT の提供終了予定（2026-12-11）、")])

# ---- M2 Gemini "long context" ----
for lang, a, b in [
  ("zh", "| 长上下文查询和开放式比较 | Gemini Skills | 适合较大范围的资料综合；v1.4 起未做回归测试。 |", "| 较大范围的资料综合和开放式比较 | Gemini Skills | 以 Gem（全量载入）测试时的特点；skill 方式下是否保持尚未验证，自 v1.4 起未做回归测试。 |"),
  ("en", "| Long-context synthesis and broad comparison | Gemini Skills | Useful for broader source synthesis; not regression-tested since v1.4. |", "| Broader synthesis and open comparison | Gemini Skills | A strength observed when tested as a Gem (full-context loading); not verified for skills, and not regression-tested since v1.4. |"),
  ("ja", "| 長い文脈の総合と広い比較 | Gemini Skills | 広い範囲の資料をまとめる場面に向いています。v1.4 以降回帰テストは未実施です。 |", "| 広い範囲の資料の総合と比較 | Gemini Skills | Gem（全量読み込み）としてテストした際の特長です。skill での再現は未検証で、v1.4 以降回帰テストは実施していません。 |"),
]:
    edit(f"{R}/USER_GUIDE.{lang}.md", [(a, b)])
edit(f"{R}/PLATFORM_COMPARISON.zh.md", [("| 较大范围的资料综合和开放式比较 | Gemini Skills |", "| 较大范围的资料综合和开放式比较（Gem 时期的特点，skill 方式未验证） | Gemini Skills |"),
  ("Gems 已由 skills 取代；v1.4 起未做回归测试 |", "Gems 已由 skills 取代；自 v1.4 起未做回归测试 |")])
edit(f"{R}/PLATFORM_COMPARISON.en.md", [("| Broader synthesis and exploratory comparison | Gemini Skills |", "| Broader synthesis and exploratory comparison (observed as a Gem; not verified for skills) | Gemini Skills |")])
edit(f"{R}/PLATFORM_COMPARISON.ja.md", [("| 広い範囲の資料の総合や探索的な比較 | Gemini Skills |", "| 広い範囲の資料の総合や探索的な比較（Gem 時点の特長。skill では未検証） | Gemini Skills |"),
  ("管理者は、まずアクセス権が明確で、軽い検証済みの安定したインスタンスを 1 つ維持することを優先してください。", "管理者は、まずアクセス権が明確で、基本確認を済ませた安定したインスタンスを 1 つ維持することを優先してください。")])

# ---- M3 unsupported facts ----
edit(f"{SD}/notebooklm/tutorial.zh.md", [("官方称原有共享链接会自动重定向。", "Google 在 Workspace 更新公告中说明，原有的共享 notebook 和链接会自动重定向。"),
  ("| 自定义聊天指令的字符上限：官方未说明（第三方报道为 10,000 字符） | 约 8,100 字符 |", "| 自定义聊天指令的字符上限：官方未说明 | 约 8,100 字符 |"),
  ("如从旧版 notebook 升级，请删除旧来源 `25_td_meta_ti_ts_oi.md`（新文件为 `25_td_meta_ti_ts_oi_di.md`）。", "从 v1.4 的 notebook 升级时来源文件无需替换（与 v1.4 逐字节一致）；仅 v1.2 及更早的 notebook 需删除旧来源 `25_td_meta_ti_ts_oi.md`（新文件为 `25_td_meta_ti_ts_oi_di.md`）。"),
  ("- 更名公告：https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/", "- 更名公告：https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/\n- Workspace 更新公告（重定向说明）：https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html")])
edit(f"{SD}/notebooklm/tutorial.en.md", [("Google states that existing shared links redirect automatically.", "Google's Workspace update notes that existing shared notebooks and links redirect automatically."),
  ("| Character limit for custom chat instructions: not stated officially (reported by third parties as 10,000 characters) | About 8,100 characters |", "| Character limit for custom chat instructions: not stated officially | About 8,100 characters |"),
  ("If you are upgrading an older notebook, delete the old source `25_td_meta_ti_ts_oi.md` (the new file is `25_td_meta_ti_ts_oi_di.md`).", "When upgrading a v1.4 notebook, no source needs replacing (the files are byte-identical to v1.4); only notebooks from v1.2 or earlier need the old source `25_td_meta_ti_ts_oi.md` deleted (the new file is `25_td_meta_ti_ts_oi_di.md`)."),
  ("- Rename announcement: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/", "- Rename announcement: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/\n- Workspace update (redirects): https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html")])
edit(f"{SD}/notebooklm/tutorial.ja.md", [("既存の共有リンクは自動的にリダイレクトされると公式に案内されています。", "既存の共有 notebook とリンクは自動的にリダイレクトされると Google Workspace の更新情報で案内されています。"),
  ("| カスタムチャットの指示文の文字数上限：公式の記載なし（第三者の報道では 10,000 文字） | 約 8,100 文字 |", "| カスタムチャットの指示文の文字数上限：公式の記載なし | 約 8,100 文字 |"),
  ("旧版の notebook を更新する場合は、旧ソース `25_td_meta_ti_ts_oi.md` を削除してください（新ファイルは `25_td_meta_ti_ts_oi_di.md`）。", "v1.4 の notebook から更新する場合、ソースの差し替えは不要です（v1.4 とバイト単位で同一）。v1.2 以前の notebook のみ、旧ソース `25_td_meta_ti_ts_oi.md` を削除してください（新ファイルは `25_td_meta_ti_ts_oi_di.md`）。"),
  ("- 名称変更のお知らせ：https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/", "- 名称変更のお知らせ：https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/\n- Workspace の更新情報（リダイレクト）：https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html")])
for lang, a, b in [
  ("zh", "组织 Owner 可关闭项目共享。", "组织 Owner 可在组织设置中关闭项目共享。"),
  ("en", "Organization owners can turn project sharing off.", "Organization owners can turn project sharing off in the organization settings."),
  ("ja", "組織の Owner はプロジェクト共有を無効にできます。", "組織の Owner は組織設定でプロジェクト共有を無効にできます。"),
]:
    edit(f"{SD}/claude/tutorial.{lang}.md", [(a, b)])
edit(f"{SD}/claude/tutorial.zh.md", [("- Upload files to Claude：https://support.claude.com/en/articles/8241126-upload-files-to-claude", "- Upload files to Claude：https://support.claude.com/en/articles/8241126-upload-files-to-claude\n- Control project sharing：https://support.claude.com/en/articles/9927533-control-project-sharing-for-your-organization")])
edit(f"{SD}/claude/tutorial.en.md", [("- Upload files to Claude: https://support.claude.com/en/articles/8241126-upload-files-to-claude", "- Upload files to Claude: https://support.claude.com/en/articles/8241126-upload-files-to-claude\n- Control project sharing: https://support.claude.com/en/articles/9927533-control-project-sharing-for-your-organization")])
edit(f"{SD}/claude/tutorial.ja.md", [("- Upload files to Claude：https://support.claude.com/en/articles/8241126-upload-files-to-claude", "- Upload files to Claude：https://support.claude.com/en/articles/8241126-upload-files-to-claude\n- Control project sharing：https://support.claude.com/en/articles/9927533-control-project-sharing-for-your-organization")])
# Claude Projects token estimate (MINOR 2)
edit(f"{SD}/claude/tutorial.zh.md", [("但本包约 128 万 tokens，超出上下文窗口，需依赖项目检索（RAG）", "但本包约 128 万 tokens（估算），超出上下文窗口，需依赖项目检索（RAG）"), ("| 19 个文件，约 128 万 tokens，依赖 RAG |", "| 19 个文件，约 128 万 tokens（估算），依赖 RAG |")])
edit(f"{SD}/claude/tutorial.en.md", [("but this bundle is about 1.28 million tokens, more than the context window,", "but this bundle is about 1.28 million tokens (estimated), more than the context window,"), ("| 19 files, about 1.28 million tokens; relies on RAG |", "| 19 files, about 1.28 million tokens (estimated); relies on RAG |")])
edit(f"{SD}/claude/tutorial.ja.md", [("本パッケージは約 128 万トークンでコンテキストウィンドウを超えるため", "本パッケージは約 128 万トークン（推計）でコンテキストウィンドウを超えるため"), ("| 19 ファイル、約 128 万トークン。RAG を利用 |", "| 19 ファイル、約 128 万トークン（推計）。RAG を利用 |")])
# ChatGPT invite by name / counting
edit(f"{SD}/chatgpt/tutorial.zh.md", [("- 在项目中点击 **Share**：可按姓名或邮箱邀请成员（Business / Enterprise / Edu 还可邀请工作区群组），", "- 在项目中点击 **Share**：可按邮箱邀请成员（Business / Enterprise / Edu 还可按姓名或工作区群组邀请），"),
  ("任何已登录 ChatGPT 的用户凭链接即可加入项目，加入者计入协作者人数。", "任何已登录 ChatGPT 的用户凭链接即可加入项目。"),
  ("- 协作者上限：Free 5 人，Go / Plus 10 人，Pro / Business / Enterprise / Edu 100 人。", "- 协作者上限由项目所有者的套餐决定：Free 5 人，Go / Plus 10 人，Pro / Business / Enterprise / Edu 100 人。")])
edit(f"{SD}/chatgpt/tutorial.en.md", [("You can invite members by name or email (Business / Enterprise / Edu can also invite workspace groups)", "You can invite members by email (Business / Enterprise / Edu can also invite by name or workspace group)"),
  ("any logged-in ChatGPT user who has the link can join the project, and each person who joins counts as a collaborator.", "any logged-in ChatGPT user who has the link can join the project."),
  ("- Collaborator limits: Free 5,", "- The collaborator limit depends on the owner's plan: Free 5,")])
edit(f"{SD}/chatgpt/tutorial.ja.md", [("名前またはメールアドレスでメンバーを招待でき（Business / Enterprise / Edu ではワークスペースのグループも招待可能）", "メールアドレスでメンバーを招待でき（Business / Enterprise / Edu では名前やワークスペースのグループでも招待可能）"),
  ("リンクを知っている ChatGPT にログイン済みのユーザーは誰でもプロジェクトに参加でき、参加者は共同作業者の人数に含まれます。", "リンクを知っている ChatGPT にログイン済みのユーザーは誰でもプロジェクトに参加できます。"),
  ("- 共同作業者の上限：Free 5 人、", "- 共同作業者の上限はプロジェクト所有者のプランで決まります：Free 5 人、")])
# ChatGPT largest file size MiB (MINOR 3)
edit(f"{SD}/chatgpt/tutorial.zh.md", [("、4.1 MB |", "、约 4.0 MB |")])
edit(f"{SD}/chatgpt/tutorial.en.md", [(", 4.1 MB |", ", about 4.0 MB |")])
edit(f"{SD}/chatgpt/tutorial.ja.md", [("、4.1 MB |", "、約 4.0 MB |")])

# ---- Claude Skill tutorial (Owner wording, unzipped size, untested note, troubleshooting) ----
edit(f"{SD}/claude_skill/tutorial.zh.md", [("Team / Enterprise 由组织管理员控制。", "Team / Enterprise 由组织 Owner 控制（Team 版默认开启）。"),
  ("（解压后约 10 MB）", "（解压后约 9.5 MB）"),
  ("Claude 在回答 SDTM 问题时自动加载该 skill，并按需读取相关文件。", "Claude 在回答 SDTM 问题时会根据描述自动加载该 skill，并按需读取相关文件。"),
  ("4. 新建对话，直接提出 SDTM 问题。Claude 会根据描述自动调用该 skill，无需另行指定。按下方「基础验证」提问，确认回答正常。",
   "4. 新建对话，直接提出 SDTM 问题。按官方说明，Claude 会根据描述自动调用该 skill，无需另行指定。按下方「基础验证」提问，确认回答正常。\n\n> 说明：本项目仅在 Claude Code 上实测过该 skill；claude.ai 上的上传与自动调用尚未由本项目实测。若上传时提示缺少 `skill.md`，请将 `SKILL.md` 改名为小写 `skill.md` 后重新压缩上传，并告知维护者。"),
  ("如 Claude 未调用 skill，请确认代码执行已开启、skill 开关为开启状态，并在提问中明确提到 SDTM。", "如 Claude 未调用 skill，请确认代码执行已开启、skill 开关为开启状态，并在提问中写明 SDTM。")])
edit(f"{SD}/claude_skill/tutorial.en.md", [("On Team / Enterprise plans, organization admins control it.", "On Team / Enterprise plans, organization owners control it (on by default for Team)."),
  ("(about 10 MB unzipped)", "(about 9.5 MB unzipped)"),
  ("Claude loads the skill automatically for SDTM questions and reads the relevant files as needed.", "Based on its description, Claude loads the skill automatically for SDTM questions and reads the relevant files as needed."),
  ("4. Start a conversation and ask an SDTM question. Claude invokes the skill automatically based on its description; you do not need to select it. Ask the questions in Basic Verification below.",
   "4. Start a conversation and ask an SDTM question. According to the official documentation, Claude invokes the skill automatically based on its description; you do not need to select it. Ask the questions in Basic Verification below.\n\n> Note: this project has tested the skill only in Claude Code; uploading and automatic invocation on claude.ai have not yet been tested by this project. If the upload reports a missing `skill.md`, rename `SKILL.md` to lowercase `skill.md`, zip the folder again, upload it, and let the maintainers know.")])
edit(f"{SD}/claude_skill/tutorial.ja.md", [("Team / Enterprise では組織の管理者が管理します。", "Team / Enterprise では組織の Owner が管理します（Team では既定で有効）。"),
  ("（展開後 約 10 MB）", "（展開後 約 9.5 MB）"),
  ("Claude は SDTM に関する質問に対してこの skill を自動的に読み込み、必要なファイルを参照して回答します。", "Claude は説明文に基づき、SDTM に関する質問に対してこの skill を自動的に読み込み、必要なファイルを参照して回答します。"),
  ("4. 新しい会話で SDTM に関する質問をします。Claude は説明文に基づいて skill を自動的に呼び出すため、個別に指定する必要はありません。下記「基本確認」の質問を行います。",
   "4. 新しい会話で SDTM に関する質問をします。公式ドキュメントによると、Claude は説明文に基づいて skill を自動的に呼び出すため、個別に指定する必要はありません。下記「基本確認」の質問を行います。\n\n> 注：本プロジェクトでこの skill を実際に確認したのは Claude Code 上のみで、claude.ai でのアップロードと自動呼び出しはまだ確認していません。アップロード時に `skill.md` がないというエラーが表示された場合は、`SKILL.md` を小文字の `skill.md` に名前を変更して再度圧縮・アップロードし、管理者にお知らせください。"),
  ("質問の中で SDTM について尋ねていることを明示してください。", "質問に SDTM と明記してください。")])
for lang, a, b in [("zh","说明：本包未内置","说明：本包未内置"),]:
    pass
edit(f"{SD}/gemini/tutorial.zh.md", [("v1.4 起本平台未做回归测试；", "自 v1.4 起未在本平台做回归测试；")])

# ---- Skill SKILL.md fact fix (MINOR 1) ----
edit("tools/claude_skill/SKILL.md", [("reading whole files — several terminology files exceed 1 MB.", "reading whole files — some terminology files run to several hundred KB.")])

# ---- M4 repo docs ----
edit("docs/REFERENCE.md", [("""### Use the hosted platform instances (archived, no setup)

The four-platform deployment line below was frozen on 2026-06-15; the instances and bundles are retained unchanged.

Pre-built instances you can open and use right away — no install, no API key. Sign-in to the host platform may be required.

| Platform | Direct link |
|----------|-------------|
| **ChatGPT GPT** | [Open ↗](https://chatgpt.com/g/g-69e635b99e848191a2818cd8e8e7e9cc-sdtm-knowledge-base) |
| **Gemini Gem** | [Open ↗](https://gemini.google.com/gem/10HcbqLoT3UxTj0O63M8qgPHpMxGNkHay?usp=sharing) |
| **NotebookLM** | [Open ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> Claude Projects cannot be shared by link — to use it, deploy your own via Option A below.""", """### Use the hosted instance (no setup)

The ChatGPT GPT and Gemini Gem instances were withdrawn when those platforms retired GPTs (2026-12-11) and replaced Gems with skills. The Gemini Notebook (formerly NotebookLM) instance remains, built from the v1.4 bundle (knowledge base as of 2026-05-22); a Google sign-in is required.

| Platform | Direct link |
|----------|-------------|
| **Gemini Notebook** | [Open ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> The other deployment options cannot be opened by a public link — deploy your own via Option A below."""),
 ("A turn-key release bundle for **4 platforms** (Claude Projects, ChatGPT GPTs, Gemini Gems, NotebookLM) ships at [`releases/v1.4/`](../releases/v1.4/) (latest, 2026-05-22); the same bundles are downloadable as zips from [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases). Each platform sub-directory is self-contained: system prompt + uploads + step-by-step tutorial in 3 languages (zh/en/ja). Earlier releases (`releases/v1.{0,1,2,3}/`) remain immutable for reference. Note: **Gemini is MAINTAINED_NO_SANITY_TEST from v1.4 onwards** — bundle still ships, but sanity testing was discontinued; users self-verify.",
  "Release bundles for **5 deployment options** (Claude Projects, Claude Skills, ChatGPT Projects, Gemini Skills, Gemini Notebook) ship at [`releases/v1.5/`](../releases/v1.5/) (prepared 2026-12-10, after the platforms retired ChatGPT GPTs and Gemini Gems). Each sub-directory is self-contained: instructions + files + step-by-step tutorial in 3 languages (zh/en/ja). The Claude Skills bundle carries the knowledge base as of `kb-2026.11.28`; the other four reuse the v1.4 files (knowledge base as of 2026-05-22). Earlier releases (`releases/v1.{0,1,2,3,4}/`) remain immutable for reference; zips appear on [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) once published. Gemini has not been regression-tested since v1.4; users self-verify."),
 ("   cd sdtm-pedia/releases/v1.4", "   cd sdtm-pedia/releases/v1.5")])
edit("docs/REFERENCE_CN.md", [("""### 使用四平台在线实例（已存档，无需部署）

以下四平台部署线已于 2026-06-15 冻结，实例与部署包原样保留。

已经建好的在线实例，打开即用——无需安装、无需 API key（可能需要登录对应平台账号）。

| 平台 | 直达链接 |
|------|---------|
| **ChatGPT GPT** | [打开 ↗](https://chatgpt.com/g/g-69e635b99e848191a2818cd8e8e7e9cc-sdtm-knowledge-base) |
| **Gemini Gem** | [打开 ↗](https://gemini.google.com/gem/10HcbqLoT3UxTj0O63M8qgPHpMxGNkHay?usp=sharing) |
| **NotebookLM** | [打开 ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> Claude Projects 无法通过链接分享——如需使用，请用下方"方式 A"自行部署。""", """### 使用在线实例（无需部署）

ChatGPT 自定义 GPT 定于 2026-12-11 退役、Gemini Gems 已由 skills 取代，原 GPT 与 Gem 实例已撤下。Gemini Notebook（原 NotebookLM）实例保留，基于 v1.4 部署包（知识库 2026-05-22 版），需登录 Google 账号。

| 平台 | 直达链接 |
|------|---------|
| **Gemini Notebook** | [打开 ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> 其他部署方式无法通过公开链接使用——请用下方"方式 A"自行部署。"""),
 ("[`releases/v1.4/`](../releases/v1.4/)（最新版, 2026-05-22）提供 **4 个平台**（Claude Projects / ChatGPT GPTs / Gemini Gems / NotebookLM）的开箱即用部署包。每个平台子目录自成一体：system prompt + 上传文件 + 三语教程（zh/en/ja）；同样的包也可以从 [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) 下载 zip。早期 release（`releases/v1.{0,1,2,3}/`）作为不可变历史保留。注意: **v1.4 起 Gemini 切换到 MAINTAINED_NO_SANITY_TEST 模式** — 仍交付 bundle, 但停 sanity 测试, 用户自验。",
  "[`releases/v1.5/`](../releases/v1.5/)（2026-12-10 准备；ChatGPT GPT 与 Gemini Gem 下线后更新）提供 **5 种部署方式**（Claude Projects / Claude Skills / ChatGPT Projects / Gemini Skills / Gemini Notebook）的部署包。每个子目录自成一体：指令 + 文件 + 三语教程（zh/en/ja）。Claude Skills 包收录 `kb-2026.11.28` 版知识库，其余四个沿用 v1.4 文件（知识库 2026-05-22 版）。早期 release（`releases/v1.{0,1,2,3,4}/`）作为不可变历史保留；zip 发布后可从 [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) 下载。Gemini 自 v1.4 起未做回归测试，请自行验证。"),
 ("   cd sdtm-pedia/releases/v1.4", "   cd sdtm-pedia/releases/v1.5")])
edit("README.md", [("The archived release bundles for Claude Projects, ChatGPT GPTs, Gemini Gems and NotebookLM ([`releases/v1.4/`](releases/v1.4/), released 2026-05-22; the platform line was frozen on 2026-06-15) and their hosted instances are described in [docs/REFERENCE.md](docs/REFERENCE.md#quick-start).",
  "Deployment bundles for Claude Projects, Claude Skills, ChatGPT Projects, Gemini Skills and Gemini Notebook ([`releases/v1.5/`](releases/v1.5/), refreshed 2026-12-10 after ChatGPT GPTs and Gemini Gems were discontinued) are described in [docs/REFERENCE.md](docs/REFERENCE.md#quick-start).")])
edit("README_CN.md", [("面向 Claude Projects、ChatGPT GPTs、Gemini Gems 与 NotebookLM 的已存档发布包（[`releases/v1.4/`](releases/v1.4/)，2026-05-22 发布；该平台线于 2026-06-15 冻结）及其在线实例，见 [docs/REFERENCE_CN.md](docs/REFERENCE_CN.md#快速开始)。",
  "面向 Claude Projects、Claude Skills、ChatGPT Projects、Gemini Skills 与 Gemini Notebook 的部署包（[`releases/v1.5/`](releases/v1.5/)，ChatGPT GPT 与 Gemini Gem 下线后于 2026-12-10 更新），见 [docs/REFERENCE_CN.md](docs/REFERENCE_CN.md#快速开始)。")])

# ---- site ----
p = Path("web/src/data/platforms.json"); d = json.loads(p.read_text())
by = {x["key"]: x for x in d}
by["chatgpt"]["liveNote"] = {"zh": "原 GPT 试用链接已撤下（自定义 GPT 定于 2026-12-11 退役）", "en": "The former GPT demo link has been withdrawn (custom GPTs retire on 2026-12-11)", "ja": "旧 GPT の試用リンクは削除済み（カスタム GPT は 2026-12-11 に提供終了予定）"}
by["gemini"]["liveNote"] = {"zh": "原 Gem 试用链接已撤下；skill 按邮箱共享（官方未说明链接共享）", "en": "The former Gem demo link has been withdrawn; skills are shared by email (link sharing not documented)", "ja": "旧 Gem の試用リンクは削除済み。skill はメールで共有（リンク共有は公式に記載なし）"}
by["gemini"]["strength"] = {"zh": "以 Gem 测试时适合较长资料和跨主题追问；skill 方式尚未验证", "en": "As a Gem, suited longer material and cross-topic follow-ups; not yet verified as a skill", "ja": "Gem としてテストした際は長めの資料や複数テーマの追加質問に適していました。skill では未検証"}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")

p = Path("web/src/data/compare-dimensions.json"); dims = json.loads(p.read_text())
D = {x["key"]: x for x in dims}
D["best-at"]["label"] = {"zh": "最强场景（据 2026-04 测试）", "en": "Best at (per 2026-04 tests)", "ja": "最も得意（2026-04 のテストに基づく）"}
D["best-at"]["values"]["gemini"] = {"zh": "长上下文（Gem 时期；skill 未验证）", "en": "Long context (as a Gem; not verified as a skill)", "ja": "長文脈（Gem 時点。skill では未検証）"}
D["best-at"]["values"]["claude-skill"] = {"zh": "完整定义与术语取值（未测）", "en": "Full definitions and term values (not tested)", "ja": "完全な定義と用語の値（未テスト）"}
D["footprint"]["values"]["claude-skill"] = {"zh": "297 个文件 · 约 9.5 MB（ZIP 1.8 MB）", "en": "297 files · about 9.5 MB (ZIP 1.8 MB)", "ja": "297 ファイル · 約 9.5 MB（ZIP 1.8 MB）"}
D["sharing"]["values"]["gemini"] = {"zh": "按邮箱（Viewer / Editor）；链接共享未说明", "en": "By email (Viewer / Editor); link sharing not documented", "ja": "メール（Viewer / Editor）。リンク共有は記載なし"}
D["worst-at"]["values"]["gemini"] = {"zh": "链接共享未说明；自 v1.4 起未做回归测试", "en": "Link sharing not documented; no regression test since v1.4", "ja": "リンク共有は記載なし。v1.4 以降回帰テストなし"}
D["subscription"]["label"]["ja"] = "必要なプラン"
p.write_text(json.dumps(dims, ensure_ascii=False, indent=2) + "\n")

p = Path("web/src/data/downloads.json"); s = p.read_text()
s = s.replace('"filename": "claude_skill_bundle_v1.5.zip", "files": 300, "sizeMB": 1.9', '"filename": "claude_skill_bundle_v1.5.zip", "files": 300, "sizeMB": 1.8')
p.write_text(s)

edit("web/src/i18n/metrics.ts", [("此后 ChatGPT 自定义 GPT 于 2026-12-11 退役，Gemini Gem 由 skill 取代，", "此后 ChatGPT 自定义 GPT 定于 2026-12-11 退役，Gemini Gem 由 skill 取代，"),
  ("Since then ChatGPT custom GPTs were retired on 2026-12-11, Gemini Gems were replaced by skills,", "Since then ChatGPT custom GPTs have been scheduled to retire on 2026-12-11, Gemini Gems have been replaced by skills,"),
  ("その後、ChatGPT のカスタム GPT は 2026-12-11 に提供終了となり、", "その後、ChatGPT のカスタム GPT は 2026-12-11 に提供終了予定となり、")])
ui = {
 "zh": "2026-12-10 起更新多平台部署方式（v1.5）：ChatGPT 自定义 GPT 定于 2026-12-11 退役，改为 ChatGPT Projects；Gemini Gems 在个人账号上由 skills 取代（2026-12-17 移除），改为 Gemini Skills；NotebookLM 已更名为 Gemini Notebook；并新增 Claude Skills。平台条件按 2026-12-10 查阅的官方说明更新。Claude Skills 收录 2026-11-28 版知识库；其余四种方式的部署资料仍为 2026-05-22 版，尚未包含 2026-11-28 的补修。测试得分为 2026-04 至 2026-05 在旧部署方式上的历史记录。",
 "en": "Platform deployments updated on 2026-12-10 (v1.5): ChatGPT custom GPTs are scheduled to retire on 2026-12-11, so ChatGPT Projects is used instead; Gemini Gems are replaced by skills on personal accounts (removed 2026-12-17), so Gemini Skills is used instead; NotebookLM is now Gemini Notebook; and Claude Skills is new. Platform conditions follow the official documentation as checked on 2026-12-10. Claude Skills carries the knowledge base as of 2026-11-28; the material for the other four options is still the 2026-05-22 version, without the 2026-11-28 repair. Test scores are historical records from April–May 2026 on the former deployment methods.",
 "ja": "2026-12-10 にマルチプラットフォームのデプロイ方法を更新しました（v1.5）。ChatGPT のカスタム GPT は 2026-12-11 に提供終了予定のため ChatGPT Projects に、Gemini の Gems は個人アカウントで skills に置き換えられる（2026-12-17 削除）ため Gemini Skills に変更し、NotebookLM は Gemini Notebook に名称が変わりました。また Claude Skills を追加しました。プラットフォームの条件は 2026-12-10 時点の公式ドキュメントに基づいて更新しています。Claude Skills には 2026-11-28 時点のナレッジベースを収録しています。他の 4 つの方法の資料は 2026-05-22 版のままで、2026-11-28 の補修は反映されていません。テスト得点は 2026 年 4～5 月に旧デプロイ方法で得た過去の記録です。",
}
for lang, txt in ui.items():
    p = Path(f"web/src/i18n/ui.{lang}.json"); d = json.loads(p.read_text())
    d["platforms.notice"] = txt
    if lang == "ja": d["section.platforms.noLive"] = "オンライン試用なし"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("done")
