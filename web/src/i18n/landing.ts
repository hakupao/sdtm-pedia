// Landing-page copy (zh / en / ja). The shape is enforced by the `Copy` type,
// so a missing key in one language fails `astro check`/build type-checking.
import type { Lang } from './helpers';

type Copy = {
  pageTitle: string;
  description: string;
  eyebrow: string;
  h1a: string;
  h1em: string;
  h1b: string;
  h1c: string;
  lead: string;
  ctaAsk: string;
  ctaKb: string;
  ctaDocs: string;
  trust: string;
  langChips: string[]; // "ask in X → answer in X" examples, last one = "any language"
  demoQ: string;
  demoH: string;
  demoA: [string, string, string]; // three sentences, each followed by a cite badge
  demoNote: string;
  demoOpen: string;
  srcOpen: string;
  stats: { domains: string; variables: string; terms: string; coverage: string; recall: string };
  why: {
    kicker: string; h2: string; p: string; pains: string[];
    kbTag: string; kbH: string; kbP: string; kbCta: string;
    qaTag: string; qaH: string; qaP: string; qaCta: string;
  };
  how: { kicker: string; h2: string; p: string; cards: { h: string; p: string }[] };
  kb: { kicker: string; h2: string; p: string; all: string; note: string; browse: string };
  arch: {
    kicker: string; h2: string; p: string;
    ask: string; askSub: string; hybrid: string; hybridSub: string; lookup: string; lookupSub: string;
    ctx: string; ctxSub: string; model: string; modelSub: string; out: string; outSub: string;
  };
  ev: {
    kicker: string; h2: string; bigLabel: string;
    rows: { single: string; mixed: string; cross: string; concept: string };
    q: string; rerun: string; unmet: string;
    kbH: string; kv: [string, string][]; engH: string; eng: [string, string][]; method: string;
  };
  author: { kicker: string; bio: string; homepage: string; contact: string };
  platformsLink: string;
};

const zh: Copy = {
  pageTitle: 'SDTM Pedia — 用你的语言读懂 CDISC SDTM',
  description: 'CDISC SDTM 官方文档是英文的，又长又难读。SDTM Pedia 把它整理成开放知识库；配套问答站可以用任何语言提问，用同一种语言得到带出处的回答，帮你更快了解、上手 SDTM。',
  eyebrow: '开源 SDTM 知识库',
  h1a: '用你的语言',
  h1em: '读懂 CDISC SDTM',
  h1b: '',
  h1c: '',
  lead: 'CDISC SDTM 的官方文档是英文的，又长又难读。这里把它整理成结构化的知识库；配套问答站可以用任何语言提问，用同一种语言回答，并附上知识库出处，帮你更快了解、上手 SDTM。',
  ctaAsk: '去问答站提问',
  ctaKb: '浏览 63 个域',
  ctaDocs: '使用文档',
  trust: '个人开源项目，与 CDISC 无隶属关系 · 问答站每天免费 10 题，也可用自己的 API key · 问答站界面为中文 / 英文，提问语言不限',
  langChips: ['中文问，中文答', 'Ask in English, answer in English', '日本語で質問、日本語で回答', '其他语言同理'],
  demoQ: 'AE 域中 AESER 与 AESEV 的区别是什么?',
  demoH: '一个问「多严重」, 一个问「是不是 SAE」',
  demoA: [
    'AESEV 记录事件的严重程度 (MILD / MODERATE / SEVERE), 绑定码表 C66769',
    '；AESER 记录事件是否满足法规定义的严重不良事件, 取值 Y / N, 绑定 C66742',
    '。两者互不推导: 一个 SEVERE 的头痛可以 AESER = N',
  ],
  demoNote: '据问答站 2026-12-10 的真实回答整理; 来源卡片为本站示意 (问答站的来源列表正在改版)',
  demoOpen: '自己问一题',
  srcOpen: '原文',
  stats: {
    domains: '个 SDTM 域',
    variables: '个变量规格',
    terms: '个受控术语',
    coverage: '原子级逐字核验覆盖 (调整分母)',
    recall: '140 题检索来源召回',
  },
  why: {
    kicker: '为什么做这个',
    h2: '官方文档是英文的，又长又难读',
    p: '想弄清一个变量该放哪个域、用哪个码表，往往要在几百页 PDF 和几张大表之间来回翻；英语不是母语时更慢。SDTM Pedia 分成两部分来解决。',
    pains: ['SDTMIG v3.4 + SDTM v2.0 共 535 页 PDF', '1,005 个码表、37,939 个受控术语', '全部只有英文'],
    kbTag: 'sdtm-pedia · 本站',
    kbH: '整理好的知识库',
    kbP: '把标准拆成 293 个 Markdown 文件: 63 个域各有规格、假设和示例，另有受控术语、模型和实施指南章节，逐条对照原文核验。可以直接浏览，也可以拿去给别的 AI 工具用。',
    kbCta: '浏览知识库',
    qaTag: 'sdtm-rag · sdtm.itms.work',
    qaH: '基于它的问答',
    qaP: '用任何语言提问，用同一种语言得到回答；回答里标出引用了知识库的哪个文件，点开就能对照原文。SDTM 的域名、变量名、码表编号保持英文原样。',
    qaCta: '去提问',
  },
  how: {
    kicker: '原理',
    h2: '三层，每层都留证据',
    p: '不是把 PDF 直接丢给模型：先把标准拆成可核对的 Markdown，再做检索，最后要求回答写明出处。',
    cards: [
      { h: '知识库', p: 'xlsx 规格与受控术语用程序转换; PDF 内容由 AI 辅助分 11 批抽取、逐批核验; 12,487 个 PDF 原子逐字对账, 覆盖 99.02% (调整分母), 判定为凭空生成的 0 条, 437 条未逐条裁定并公开写明; 两次不合格项 (NCR-001、NCR-002) 公开记录。' },
      { h: '检索', p: '向量 + BM25 混合检索, 再用确定性查表补上 embedding 找不到的 CT 码和「变量→域」关系。140 题金标题集在知识库或检索改动后复跑。' },
      { h: '回答', p: '模型只依据检索到的段落作答并标注来源, 回答语言跟随提问语言; 回答里的计数与图谱矛盾时自动追加更正; 换了备用模型会在界面上写明。' },
    ],
  },
  kb: {
    kicker: '知识库',
    h2: '63 个域, 每个都有规格、假设和示例',
    p: '按观察类筛选; 点一个域, 在 GitHub 上打开它在知识库里的目录 (spec / assumptions / examples)。',
    all: '全部',
    note: '另有 91 个术语文件、6 个模型章节、6 个实施指南章节, 以及 1,523 个不重名变量的反向索引。',
    browse: '在 GitHub 上浏览整个知识库',
  },
  arch: {
    kicker: '技术架构',
    h2: '一次提问经过哪些环节',
    p: '问答服务在独立仓 sdtm-rag, 以子模块引用本知识库的版本标签。',
    ask: '提问', askSub: '任何语言',
    hybrid: '混合检索', hybridSub: 'Chroma + BM25 · RRF',
    lookup: '结构化直查', lookupSub: 'CT 码 · 变量→域',
    ctx: '上下文拼装', ctxSub: '4,333 个切块',
    model: '答题模型', modelSub: '8 家服务商可选',
    out: '回答 + 出处', outSub: '计数闸 · 降级明示',
  },
  ev: {
    kicker: '评测',
    h2: '成绩带复跑命令, 不只是一个数',
    bigLabel: 'CDISC 140 题 · 检索来源召回 (只测正确出处是否被找回, 不含模型答题)',
    rows: { single: '单域', mixed: '混合', cross: '跨域', concept: '概念' },
    q: '题',
    rerun: '复跑',
    unmet: '未满分 2 题在 sdtm-rag 仓公开登记',
    kbH: '知识库核验',
    kv: [
      ['PDF 原子', '12,487'],
      ['KB 原子', '10,435'],
      ['覆盖率', '99.02% (原子级, 调整分母)'],
      ['凭空生成', '0'],
      ['抽检误判', '3.3% (2/60)'],
      ['遗留', '437 条未逐条裁定, 公开写明'],
    ],
    engH: '工程',
    eng: [
      ['后端测试', '3,781 个用例 (pytest 收集数)'],
      ['前端测试', '130 个, 全部通过'],
      ['模型服务商', '8 家, 支持自带 key'],
    ],
    method: '方法论与遗留项',
  },
  author: {
    kicker: '作者',
    bio: '这个知识库和问答服务的作者。',
    homepage: '个人主页',
    contact: 'GitHub',
  },
  platformsLink: '四平台部署包 (已冻结, 保留下载)',
};

const en: Copy = {
  pageTitle: 'SDTM Pedia — learn CDISC SDTM in your own language',
  description: 'The official CDISC SDTM documents are in English, long and hard to read. SDTM Pedia curates them into an open knowledge base; its Q&A site takes questions in any language and answers in the same language, with sources, so you can understand and start using SDTM faster.',
  eyebrow: 'Open-source SDTM knowledge base',
  h1a: 'Learn CDISC SDTM',
  h1em: 'in your own language',
  h1b: '',
  h1c: '',
  lead: 'The official CDISC SDTM documents are in English, long and hard to read. SDTM Pedia curates them into a structured knowledge base, and its Q&A site lets you ask in any language and get the answer in that same language, with the knowledge-base sources attached — a faster way to understand SDTM and get started.',
  ctaAsk: 'Ask on the Q&A site',
  ctaKb: 'Browse 63 domains',
  ctaDocs: 'User guide',
  trust: 'Personal open-source project, not affiliated with CDISC · 10 free questions a day, or bring your own API key · the Q&A site interface is in Chinese / English; questions can be in any language',
  langChips: ['中文问，中文答', 'Ask in English, answer in English', '日本語で質問、日本語で回答', 'Same for other languages'],
  demoQ: 'What is the difference between AESER and AESEV in the AE domain?',
  demoH: 'One asks "how severe", the other asks "is it an SAE"',
  demoA: [
    'AESEV records the intensity of the event (MILD / MODERATE / SEVERE), bound to codelist C66769',
    '; AESER records whether the event meets the regulatory definition of a serious adverse event, Y / N, bound to C66742',
    '. Neither implies the other: a SEVERE headache can have AESER = N',
  ],
  demoNote: 'Condensed from a real Q&A-site answer (2026-12-10, translated from Chinese); the source cards are illustrative while the Q&A site\'s source list is being redesigned',
  demoOpen: 'Ask your own',
  srcOpen: 'Source',
  stats: {
    domains: 'SDTM domains',
    variables: 'variable specs',
    terms: 'controlled terms',
    coverage: 'atom-level verbatim coverage (adj. denominator)',
    recall: 'retrieval source recall (140 Qs)',
  },
  why: {
    kicker: 'WHY',
    h2: 'The official documents are in English, long and hard to read',
    p: 'Working out which domain a variable belongs to, or which codelist it uses, often means paging through hundreds of PDF pages and several large spreadsheets — slower still if English isn\'t your first language. SDTM Pedia tackles this in two parts.',
    pains: ['535 PDF pages across SDTMIG v3.4 + SDTM v2.0', '1,005 codelists, 37,939 controlled terms', 'English only'],
    kbTag: 'sdtm-pedia · this site',
    kbH: 'A curated knowledge base',
    kbP: 'The standard split into 293 Markdown files: spec, assumptions and examples for each of the 63 domains, plus controlled terminology, model and implementation-guide chapters, each checked against the source. Browse it directly, or feed it to other AI tools.',
    kbCta: 'Browse the knowledge base',
    qaTag: 'sdtm-rag · sdtm.itms.work',
    qaH: 'Q&A built on it',
    qaP: 'Ask in any language and get the answer in the same language; each answer names the knowledge-base files it drew on, so you can open the original and check. SDTM identifiers — domain codes, variable names, codelist codes — stay in their original English form.',
    qaCta: 'Ask a question',
  },
  how: {
    kicker: 'HOW IT WORKS',
    h2: 'Three layers, each leaves evidence',
    p: 'Not "throw the PDF at a model": the standard is first split into checkable Markdown, then retrieved, and the answer must cite where it came from.',
    cards: [
      { h: 'Knowledge base', p: 'xlsx specs and terminology converted by script; PDF content extracted with AI assistance in 11 batches, each verified; 12,487 PDF atoms reconciled word for word, 99.02% covered (adjusted denominator), 0 judged hallucinated, 437 not individually adjudicated and disclosed; two non-conformance reports (NCR-001, NCR-002) published.' },
      { h: 'Retrieval', p: 'Hybrid vector + BM25 retrieval, plus deterministic lookups for the CT codes and variable→domain links embeddings miss. A 140-question gold set is rerun after KB or retrieval changes.' },
      { h: 'Answer', p: 'The model answers only from retrieved passages, cites them, and replies in the language of the question; counts that contradict the graph get an appended correction; a fallback model is disclosed in the UI.' },
    ],
  },
  kb: {
    kicker: 'KNOWLEDGE BASE',
    h2: '63 domains, each with spec, assumptions and examples',
    p: 'Filter by observation class; click a domain to open its folder (spec / assumptions / examples) on GitHub.',
    all: 'All',
    note: 'Plus 91 terminology files, 6 model chapters, 6 implementation-guide chapters and a reverse index of 1,523 unique variables.',
    browse: 'Browse the whole knowledge base on GitHub',
  },
  arch: {
    kicker: 'ARCHITECTURE',
    h2: 'What happens to one question',
    p: 'The Q&A service lives in its own repo, sdtm-rag, which pins this knowledge base by version tag.',
    ask: 'Question', askSub: 'any language',
    hybrid: 'Hybrid retrieval', hybridSub: 'Chroma + BM25 · RRF',
    lookup: 'Structured lookup', lookupSub: 'CT codes · var→domain',
    ctx: 'Context assembly', ctxSub: '4,333 chunks',
    model: 'Answer model', modelSub: '8 providers',
    out: 'Answer + sources', outSub: 'count gate · fallback shown',
  },
  ev: {
    kicker: 'EVALUATION',
    h2: 'Scores ship with the command to rerun them',
    bigLabel: 'CDISC 140 questions · retrieval source recall (were the right sources found; answer quality not scored)',
    rows: { single: 'Single-domain', mixed: 'Mixed', cross: 'Cross-domain', concept: 'Concept' },
    q: 'Qs',
    rerun: 'rerun',
    unmet: 'the 2 questions not at full marks are logged publicly in sdtm-rag',
    kbH: 'Knowledge-base verification',
    kv: [
      ['PDF atoms', '12,487'],
      ['KB atoms', '10,435'],
      ['Coverage', '99.02% (atom-level, adjusted denominator)'],
      ['Hallucinated', '0'],
      ['Spot-check error', '3.3% (2/60)'],
      ['Residual', '437 atoms not individually adjudicated, disclosed'],
    ],
    engH: 'Engineering',
    eng: [
      ['Backend tests', '3,781 (pytest collected)'],
      ['Frontend tests', '130, all passing'],
      ['Model providers', '8, bring your own key'],
    ],
    method: 'Methodology & residuals',
  },
  author: {
    kicker: 'AUTHOR',
    bio: 'Author of this knowledge base and the Q&A service.',
    homepage: 'Homepage',
    contact: 'GitHub',
  },
  platformsLink: 'Four-platform bundles (frozen, downloads kept)',
};

const ja: Copy = {
  pageTitle: 'SDTM Pedia — CDISC SDTM をあなたの言葉で',
  description: 'CDISC SDTM の公式ドキュメントは英語で、長くて読みにくい。SDTM Pedia はそれをオープンな知識ベースに整理し、Q&A サイトではどの言語で質問しても同じ言語で出典つきの回答が返ります。SDTM をすばやく理解し、使い始めるためのツールです。',
  eyebrow: 'オープンソースの SDTM 知識ベース',
  h1a: 'CDISC SDTM を',
  h1em: 'あなたの言葉で',
  h1b: '',
  h1c: '理解する',
  lead: 'CDISC SDTM の公式ドキュメントは英語で、長くて読みにくい。SDTM Pedia はそれを構造化した知識ベースに整理しました。Q&A サイトでは、どの言語で質問しても同じ言語で回答が返り、知識ベースの出典が添えられます。SDTM をすばやく理解し、使い始めるために。',
  ctaAsk: 'Q&A サイトで質問',
  ctaKb: '63 ドメインを見る',
  ctaDocs: 'ドキュメント',
  trust: '個人のオープンソースプロジェクト、CDISC とは無関係 · 1 日 10 問まで無料、自分の API キーも利用可 · Q&A サイトの画面は中国語・英語ですが、質問はどの言語でも可',
  langChips: ['中文问，中文答', 'Ask in English, answer in English', '日本語で質問、日本語で回答', 'ほかの言語も同様'],
  demoQ: 'AE ドメインの AESER と AESEV の違いは?',
  demoH: '一方は「どれほど重いか」、もう一方は「SAE かどうか」',
  demoA: [
    'AESEV は事象の重症度 (MILD / MODERATE / SEVERE) を記録し、コードリスト C66769 に紐づく',
    '。AESER は規制上の重篤な有害事象に該当するかを Y / N で記録し、C66742 に紐づく',
    '。一方から他方は導けない: SEVERE な頭痛でも AESER = N になりうる',
  ],
  demoNote: 'Q&A サイトの実際の回答 (2026-12-10) を要約・中国語から翻訳。出典カードはイメージです (Q&A サイトの出典表示は改修中)',
  demoOpen: '自分で質問する',
  srcOpen: '原文',
  stats: {
    domains: 'SDTM ドメイン',
    variables: '変数仕様',
    terms: '統制用語',
    coverage: 'アトム単位の逐語検証カバー率 (調整後分母)',
    recall: '140 問の検索出典リコール',
  },
  why: {
    kicker: 'なぜ作ったか',
    h2: '公式ドキュメントは英語で、長くて読みにくい',
    p: 'ある変数がどのドメインに入り、どのコードリストを使うのか。それを確かめるだけで、数百ページの PDF と大きな表を行き来することになります。英語が母語でなければなおさらです。SDTM Pedia は 2 つの部分でこれを解決します。',
    pains: ['SDTMIG v3.4 + SDTM v2.0 で PDF 535 ページ', 'コードリスト 1,005、統制用語 37,939', 'すべて英語のみ'],
    kbTag: 'sdtm-pedia · 本サイト',
    kbH: '整理済みの知識ベース',
    kbP: '標準を 293 の Markdown ファイルに分解。63 ドメインそれぞれに仕様・前提・例があり、統制用語、モデル、実装ガイドの章もそろっています。すべて原文と照合済み。そのまま閲覧でき、ほかの AI ツールにも使えます。',
    kbCta: '知識ベースを見る',
    qaTag: 'sdtm-rag · sdtm.itms.work',
    qaH: 'それを使った Q&A',
    qaP: 'どの言語で質問しても、同じ言語で回答が返ります。回答には参照した知識ベースのファイルが示され、開けば原文と照合できます。ドメインコード・変数名・コードリスト番号などの SDTM 識別子は英語のまま残します。',
    qaCta: '質問する',
  },
  how: {
    kicker: '仕組み',
    h2: '3 層、どの層にも証跡を残す',
    p: 'PDF をそのままモデルに渡すのではなく、まず標準を検証可能な Markdown に分解し、検索し、回答には出典の明記を求めます。',
    cards: [
      { h: '知識ベース', p: 'xlsx 仕様と用語はスクリプトで変換。PDF は AI 支援で 11 バッチに分けて抽出し、バッチごとに検証。12,487 の PDF アトムを逐語照合し、カバー率 99.02% (調整後分母)、捏造と判定 0、個別裁定していない 437 件は公開。不適合 2 件 (NCR-001、NCR-002) を公開。' },
      { h: '検索', p: 'ベクトル + BM25 のハイブリッド検索に、埋め込みでは拾えない CT コードや「変数→ドメイン」を決定的な表引きで補完。140 問のゴールドセットを変更後に再実行。' },
      { h: '回答', p: 'モデルは検索した段落だけを根拠に、質問と同じ言語で答え、出典を付ける。件数がグラフと矛盾すれば訂正を追記し、代替モデルで答えた場合は画面に明示。' },
    ],
  },
  kb: {
    kicker: '知識ベース',
    h2: '63 ドメイン、それぞれに仕様・前提・例',
    p: '観察クラスで絞り込み。ドメインをクリックすると GitHub 上のフォルダ (spec / assumptions / examples) が開きます。',
    all: 'すべて',
    note: 'ほかに用語ファイル 91、モデル章 6、実装ガイド章 6、重複なし 1,523 変数の逆引き索引。',
    browse: 'GitHub で知識ベース全体を見る',
  },
  arch: {
    kicker: 'アーキテクチャ',
    h2: '1 つの質問が通る経路',
    p: 'Q&A サービスは独立リポジトリ sdtm-rag にあり、この知識ベースをバージョンタグで参照しています。',
    ask: '質問', askSub: '任意の言語',
    hybrid: 'ハイブリッド検索', hybridSub: 'Chroma + BM25 · RRF',
    lookup: '構造化検索', lookupSub: 'CT コード · 変数→ドメイン',
    ctx: 'コンテキスト構築', ctxSub: '4,333 チャンク',
    model: '回答モデル', modelSub: '8 プロバイダ',
    out: '回答 + 出典', outSub: '件数チェック · 代替明示',
  },
  ev: {
    kicker: '評価',
    h2: 'スコアには再実行コマンドを添える',
    bigLabel: 'CDISC 140 問 · 検索出典リコール (正しい出典が見つかったか。回答品質は含まない)',
    rows: { single: '単一ドメイン', mixed: '混合', cross: 'クロスドメイン', concept: '概念' },
    q: '問',
    rerun: '再実行',
    unmet: '満点でない 2 問は sdtm-rag で公開登録',
    kbH: '知識ベースの検証',
    kv: [
      ['PDF アトム', '12,487'],
      ['KB アトム', '10,435'],
      ['カバー率', '99.02% (アトム単位、調整後分母)'],
      ['捏造', '0'],
      ['抜き取り誤判定', '3.3% (2/60)'],
      ['残件', '437 件は個別裁定せず、公開'],
    ],
    engH: 'エンジニアリング',
    eng: [
      ['バックエンドテスト', '3,781 件 (pytest 収集数)'],
      ['フロントエンドテスト', '130 件、すべて合格'],
      ['モデルプロバイダ', '8 社、自分のキーも可'],
    ],
    method: '方法論と残件',
  },
  author: {
    kicker: '作者',
    bio: 'この知識ベースと Q&A サービスの作者。',
    homepage: 'ホームページ',
    contact: 'GitHub',
  },
  platformsLink: '4 プラットフォーム配布パッケージ (凍結、ダウンロードは継続)',
};

export const LANDING: Record<Lang, Copy> = { zh, en, ja };
