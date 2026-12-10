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
  demoQ: string;
  demoH: string;
  demoA: [string, string, string]; // three sentences, each followed by a cite badge
  demoNote: string;
  demoOpen: string;
  srcOpen: string;
  stats: { domains: string; variables: string; terms: string; coverage: string; recall: string };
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
  pageTitle: 'SDTM Pedia — 有出处的 SDTM 问答',
  description: '把 CDISC SDTMIG v3.4、SDTM v2.0 与受控术语整理成逐字核验过的开放知识库, 并提供带出处的检索问答。',
  eyebrow: '公开演示运行中',
  h1a: '把 CDISC SDTM 标准',
  h1em: '有出处的回答',
  h1b: '变成',
  h1c: '',
  lead: '从 SDTMIG v3.4、SDTM v2.0 和受控术语逐条整理出的开放知识库, 加一套混合检索问答服务。每个回答都附上检索到的知识库来源。',
  ctaAsk: '在线提问 →',
  ctaKb: '浏览 63 个域',
  ctaDocs: '使用文档',
  trust: '个人开源项目 · 与 CDISC 无隶属关系 · 问答站每天免费 10 题, 也可以用自己的 API key',
  demoQ: 'AE 域中 AESER 与 AESEV 的区别是什么?',
  demoH: '一个问「多严重」, 一个问「是不是 SAE」',
  demoA: [
    'AESEV 记录事件的严重程度 (MILD / MODERATE / SEVERE), 绑定码表 C66769',
    '；AESER 记录事件是否满足法规定义的严重不良事件, 取值 Y / N, 绑定 C66742',
    '。两者互不推导: 一个 SEVERE 的头痛可以 AESER = N',
  ],
  demoNote: '据问答站 2026-12-10 的真实回答整理; 来源卡片为本站示意 (问答站的来源列表正在改版)',
  demoOpen: '自己问一题 →',
  srcOpen: '原文 ↗',
  stats: {
    domains: '个 SDTM 域',
    variables: '个变量规格',
    terms: '个受控术语',
    coverage: '原子级逐字核验覆盖 (调整分母)',
    recall: '140 题检索来源召回',
  },
  how: {
    kicker: '怎么做的',
    h2: '三层, 每层都留证据',
    p: '不是把 PDF 丢给模型, 而是先把标准拆成可核对的 Markdown, 再做检索, 最后要求回答写明出处。',
    cards: [
      { h: '知识库', p: 'xlsx 规格与受控术语用程序转换; PDF 内容由 AI 辅助分 11 批抽取、逐批核验; 12,487 个 PDF 原子逐字对账, 覆盖 99.02% (调整分母), 判定为凭空生成的 0 条, 437 条未逐条裁定并公开写明; 两次不合格项 (NCR-001、NCR-002) 公开记录。' },
      { h: '检索', p: '向量 + BM25 混合检索, 再用确定性查表补上 embedding 找不到的 CT 码和「变量→域」关系。140 题金标题集在知识库或检索改动后复跑。' },
      { h: '回答', p: '模型只依据检索到的段落作答并标注来源; 回答里的计数与图谱矛盾时自动追加更正; 换了备用模型会在界面上写明。' },
    ],
  },
  kb: {
    kicker: '知识库',
    h2: '63 个域, 每个都有规格、假设和示例',
    p: '按观察类筛选; 点一个域, 在 GitHub 上打开它在知识库里的目录 (spec / assumptions / examples)。',
    all: '全部',
    note: '另有 91 个术语文件、6 个模型章节、6 个实施指南章节, 以及 1,523 个不重名变量的反向索引。',
    browse: '在 GitHub 上浏览整个知识库 ↗',
  },
  arch: {
    kicker: '技术架构',
    h2: '一次提问经过哪些环节',
    p: '问答服务在独立仓 sdtm-rag, 以子模块引用本知识库的版本标签。',
    ask: '提问', askSub: '中文 / 英文',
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
    method: '方法论与遗留项 ↗',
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
  pageTitle: 'SDTM Pedia — sourced answers for SDTM',
  description: 'An open knowledge base of CDISC SDTMIG v3.4, SDTM v2.0 and controlled terminology, verified word for word against the source PDFs, with a retrieval Q&A service that cites its sources.',
  eyebrow: 'Public demo live',
  h1a: 'Turn the CDISC SDTM standard',
  h1em: 'answers with sources',
  h1b: 'into ',
  h1c: '.',
  lead: 'An open knowledge base built item by item from SDTMIG v3.4, SDTM v2.0 and controlled terminology, plus a hybrid-retrieval Q&A service. Every answer comes with the knowledge-base sources it retrieved.',
  ctaAsk: 'Ask a question →',
  ctaKb: 'Browse 63 domains',
  ctaDocs: 'User guide',
  trust: 'Personal open-source project · not affiliated with CDISC · 10 free questions a day, or bring your own API key',
  demoQ: 'What is the difference between AESER and AESEV in the AE domain?',
  demoH: 'One asks "how severe", the other asks "is it an SAE"',
  demoA: [
    'AESEV records the intensity of the event (MILD / MODERATE / SEVERE), bound to codelist C66769',
    '; AESER records whether the event meets the regulatory definition of a serious adverse event, Y / N, bound to C66742',
    '. Neither implies the other: a SEVERE headache can have AESER = N',
  ],
  demoNote: 'Condensed from a real Q&A-site answer (2026-12-10, translated from Chinese); the source cards are illustrative while the Q&A site\'s source list is being redesigned',
  demoOpen: 'Ask your own →',
  srcOpen: 'Source ↗',
  stats: {
    domains: 'SDTM domains',
    variables: 'variable specs',
    terms: 'controlled terms',
    coverage: 'atom-level verbatim coverage (adj. denominator)',
    recall: 'retrieval source recall (140 Qs)',
  },
  how: {
    kicker: 'HOW IT WORKS',
    h2: 'Three layers, each leaves evidence',
    p: 'Not "throw the PDF at a model": the standard is first split into checkable Markdown, then retrieved, and the answer must cite where it came from.',
    cards: [
      { h: 'Knowledge base', p: 'xlsx specs and terminology converted by script; PDF content extracted with AI assistance in 11 batches, each verified; 12,487 PDF atoms reconciled word for word, 99.02% covered (adjusted denominator), 0 judged hallucinated, 437 not individually adjudicated and disclosed; two non-conformance reports (NCR-001, NCR-002) published.' },
      { h: 'Retrieval', p: 'Hybrid vector + BM25 retrieval, plus deterministic lookups for the CT codes and variable→domain links embeddings miss. A 140-question gold set is rerun after KB or retrieval changes.' },
      { h: 'Answer', p: 'The model answers only from retrieved passages and cites them; counts that contradict the graph get an appended correction; a fallback model is disclosed in the UI.' },
    ],
  },
  kb: {
    kicker: 'KNOWLEDGE BASE',
    h2: '63 domains, each with spec, assumptions and examples',
    p: 'Filter by observation class; click a domain to open its folder (spec / assumptions / examples) on GitHub.',
    all: 'All',
    note: 'Plus 91 terminology files, 6 model chapters, 6 implementation-guide chapters and a reverse index of 1,523 unique variables.',
    browse: 'Browse the whole knowledge base on GitHub ↗',
  },
  arch: {
    kicker: 'ARCHITECTURE',
    h2: 'What happens to one question',
    p: 'The Q&A service lives in its own repo, sdtm-rag, which pins this knowledge base by version tag.',
    ask: 'Question', askSub: 'Chinese / English',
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
    method: 'Methodology & residuals ↗',
  },
  author: {
    kicker: 'AUTHOR',
    bio: 'Author of this knowledge base and Q&A service.',
    homepage: 'Homepage',
    contact: 'GitHub',
  },
  platformsLink: 'Four-platform bundles (frozen, downloads kept)',
};

const ja: Copy = {
  pageTitle: 'SDTM Pedia — 出典つきの SDTM 回答',
  description: 'CDISC SDTMIG v3.4・SDTM v2.0・Controlled Terminology を逐語検証したオープンな知識ベースと、出典を示す検索 Q&A サービス。',
  eyebrow: '公開デモ稼働中',
  h1a: 'CDISC SDTM 標準を',
  h1em: '出典つきの回答',
  h1b: '',
  h1c: 'に。',
  lead: 'SDTMIG v3.4・SDTM v2.0・Controlled Terminology から一項目ずつ整理したオープンな知識ベースと、ハイブリッド検索の Q&A サービス。すべての回答に、検索した知識ベースの出典を添えます。',
  ctaAsk: 'オンラインで質問 →',
  ctaKb: '63 ドメインを見る',
  ctaDocs: 'ドキュメント',
  trust: '個人のオープンソースプロジェクト · CDISC とは無関係 · 1 日 10 問まで無料、自分の API キーも利用可 · Q&A サイトの画面は中国語・英語',
  demoQ: 'AE ドメインの AESER と AESEV の違いは?',
  demoH: '一方は「どれほど重いか」、もう一方は「SAE かどうか」',
  demoA: [
    'AESEV は事象の重症度 (MILD / MODERATE / SEVERE) を記録し、コードリスト C66769 に紐づく',
    '。AESER は規制上の重篤な有害事象に該当するかを Y / N で記録し、C66742 に紐づく',
    '。一方から他方は導けない: SEVERE な頭痛でも AESER = N になりうる',
  ],
  demoNote: 'Q&A サイトの実際の回答 (2026-12-10) を要約・中国語から翻訳。出典カードはイメージです (Q&A サイトの出典表示は改修中)',
  demoOpen: '自分で質問する →',
  srcOpen: '原文 ↗',
  stats: {
    domains: 'SDTM ドメイン',
    variables: '変数仕様',
    terms: '統制用語',
    coverage: 'アトム単位の逐語検証カバー率 (調整後分母)',
    recall: '140 問の検索出典リコール',
  },
  how: {
    kicker: '仕組み',
    h2: '3 層、どの層にも証跡を残す',
    p: 'PDF をそのままモデルに渡すのではなく、まず標準を検証可能な Markdown に分解し、検索し、回答には出典の明記を求めます。',
    cards: [
      { h: '知識ベース', p: 'xlsx 仕様と用語はスクリプトで変換。PDF は AI 支援で 11 バッチに分けて抽出し、バッチごとに検証。12,487 の PDF アトムを逐語照合し、カバー率 99.02% (調整後分母)、捏造と判定 0、個別裁定していない 437 件は公開。不適合 2 件 (NCR-001、NCR-002) を公開。' },
      { h: '検索', p: 'ベクトル + BM25 のハイブリッド検索に、埋め込みでは拾えない CT コードや「変数→ドメイン」を決定的な表引きで補完。140 問のゴールドセットを変更後に再実行。' },
      { h: '回答', p: 'モデルは検索した段落だけを根拠に答え、出典を付ける。件数がグラフと矛盾すれば訂正を追記し、代替モデルで答えた場合は画面に明示。' },
    ],
  },
  kb: {
    kicker: '知識ベース',
    h2: '63 ドメイン、それぞれに仕様・前提・例',
    p: '観察クラスで絞り込み。ドメインをクリックすると GitHub 上のフォルダ (spec / assumptions / examples) が開きます。',
    all: 'すべて',
    note: 'ほかに用語ファイル 91、モデル章 6、実装ガイド章 6、重複なし 1,523 変数の逆引き索引。',
    browse: 'GitHub で知識ベース全体を見る ↗',
  },
  arch: {
    kicker: 'アーキテクチャ',
    h2: '1 つの質問が通る経路',
    p: 'Q&A サービスは独立リポジトリ sdtm-rag にあり、この知識ベースをバージョンタグで参照しています。',
    ask: '質問', askSub: '中国語 / 英語',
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
    method: '方法論と残件 ↗',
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
