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
  langChips: string[]; // "question in X · answer in X" examples; the last one is "other languages accepted"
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
  pageTitle: 'SDTM Pedia — 面向 CDISC SDTM 标准的多语言知识库与可溯源问答',
  description: 'CDISC SDTM 官方文档篇幅浩繁，且仅有英文版本。SDTM Pedia 将其整理为结构化知识库；sdtm-rag 支持以任意语言提问并以同一语言作答，每条回答均列出所检索的知识库来源，可打开对应文件核对。',
  eyebrow: '开源项目',
  h1a: '面向 CDISC SDTM 标准的',
  h1em: '多语言知识库与可溯源问答',
  h1b: '',
  h1c: '',
  lead: 'CDISC SDTM 官方文档篇幅浩繁，且仅有英文版本。SDTM Pedia 将其整理为结构化知识库；sdtm-rag 支持以任意语言提问并以同一语言作答，每条回答均列出所检索的知识库来源，可打开对应文件核对。',
  ctaAsk: '前往问答站',
  ctaKb: '浏览 63 个域',
  ctaDocs: '使用文档',
  trust: '个人开源项目，与 CDISC 无隶属关系。问答站每日提供 10 次免费提问，亦可使用自有 API key；界面提供中文、日文与英文，提问语言不限。',
  langChips: ['中文提问 · 中文回答', 'English question · English answer', '日本語の質問 · 日本語の回答', '亦可使用其他语言提问'],
  demoQ: 'AE 域中 AESER 与 AESEV 的区别是什么？',
  demoH: '严重程度与严重性：两个相互独立的属性',
  demoA: [
    'AESEV 记录事件的严重程度（MILD / MODERATE / SEVERE），对应码表 C66769',
    '；AESER 记录事件是否符合法规定义的严重不良事件，取值 Y / N，对应码表 C66742',
    '。两者不可互相推导：严重程度为 SEVERE 的头痛，AESER 仍可为 N',
  ],
  demoNote: '据问答站 2026-12-10 的实际回答节选整理。问答站在回答下方列出编号来源，正文角标仅为示意。',
  demoOpen: '前往提问',
  srcOpen: '知识库文件',
  stats: {
    domains: '个 SDTM 域',
    variables: '条变量定义（按域计）',
    terms: '个受控术语',
    coverage: '原子级逐字核验覆盖率（2026-05 审计，调整分母）',
    recall: '140 题检索来源召回率',
  },
  why: {
    kicker: '背景',
    h2: '标准文档篇幅浩繁，且仅有英文版本',
    p: '确认一个变量所属的域及其适用码表，通常需要在数百页 PDF 与多份规格表之间交叉查阅；对非英语母语的使用者而言，查阅成本更高。SDTM Pedia 由以下两部分组成。',
    pains: ['SDTMIG v3.4 与 SDTM v2.0 合计 535 页', '1,005 个码表，37,939 个受控术语', '仅提供英文版本'],
    kbTag: 'sdtm-pedia · 本站',
    kbH: '结构化知识库',
    kbP: '将标准拆分为 293 个 Markdown 文件：63 个域各含规格、假设与示例，另含受控术语、模型及实施指南章节。内容经原文核验（PDF 原子级逐字对账覆盖率 99.02%，详见方法论），可直接查阅，亦可供其他 AI 工具使用。',
    kbCta: '浏览知识库',
    qaTag: 'sdtm-rag · sdtm.bojiang.org',
    qaH: '可溯源问答',
    qaP: '支持以任意语言提问，并以同一语言作答；每条回答列出所检索的知识库来源，可打开对应知识库文件核对。域代码、变量名、码表编号等 SDTM 标识符保留英文原形。',
    qaCta: '前往问答站',
  },
  how: {
    kicker: '方法',
    h2: '三层架构，逐层留存证据',
    p: '标准文本先拆分为可核对的 Markdown，再经检索取得相关段落；每条回答列出所检索的知识库来源，可打开对应知识库文件核对。',
    cards: [
      { h: '知识库', p: 'xlsx 规格与受控术语经程序转换；PDF 内容在 AI 辅助下分 11 批抽取并逐批核验。12,487 个 PDF 原子逐字对账，覆盖率 99.02%（调整分母），判定为凭空生成（HALLUCINATED）的原子为 0；437 条未逐条裁定，已公开说明；两项不合格（NCR-001、NCR-002）公开记录。' },
      { h: '检索', p: '向量检索与 BM25 混合检索，并以确定性查表补充 embedding 难以覆盖的 CT 码及「变量→域」关系。知识库或检索逻辑变更后，复跑 140 题金标准题集。' },
      { h: '回答', p: '模型仅依据检索所得段落作答，回答语言与提问语言一致，并列出所检索的知识库来源，可打开对应知识库文件核对；回答中的计数与知识图谱不符时自动追加更正；切换至备用模型时在界面中注明。' },
    ],
  },
  kb: {
    kicker: '知识库',
    h2: '63 个域，均含规格、假设与示例',
    p: '可按观察类筛选；选择任一域，即在 GitHub 打开其知识库目录（spec / assumptions / examples）。',
    all: '全部',
    note: '另含 91 个术语文件、6 个模型章节、6 个实施指南章节，以及覆盖 1,523 个唯一变量的反向索引。',
    browse: '在 GitHub 浏览完整知识库',
  },
  arch: {
    kicker: '技术架构',
    h2: '问答处理流程',
    p: '问答服务位于独立仓库 sdtm-rag，以子模块方式引用本知识库的版本标签。',
    ask: '提问', askSub: '任意语言',
    hybrid: '混合检索', hybridSub: 'Chroma + BM25 · RRF',
    lookup: '结构化查询', lookupSub: 'CT 码 · 变量→域',
    ctx: '上下文组装', ctxSub: '4,333 个文本块',
    model: '答题模型', modelSub: '8 家服务商可选',
    out: '回答与出处', outSub: '计数校验 · 降级提示',
  },
  ev: {
    kicker: '评测',
    h2: '评测结果附复现命令',
    bigLabel: 'CDISC 140 题 · 检索来源召回率（仅评估正确出处是否被检索到，不含答题质量）',
    rows: { single: '单域', mixed: '混合', cross: '跨域', concept: '概念' },
    q: '题',
    rerun: '复现',
    unmet: '未满分的 2 题（q38、q126）及原因已在 sdtm-rag 公开说明',
    kbH: '知识库核验',
    kv: [
      ['PDF 原子', '12,487'],
      ['KB 原子', '10,435'],
      ['覆盖率', '99.02%（原子级，2026-05 审计，调整分母）'],
      ['判定为凭空生成（HALLUCINATED）的原子', '0'],
      ['抽检误判率', '3.3%（2/60）'],
      ['遗留项', '437 条未逐条裁定，已公开'],
    ],
    engH: '工程',
    eng: [
      ['问答服务后端测试', '3,723 个通过（无本地数据、索引、KB tag 或 Playwright 的环境下跳过 63 个）'],
      ['问答站前端测试', '161 个，全部通过'],
      ['模型服务商', '8 家，支持自有 API key'],
    ],
    method: '方法论与遗留项',
  },
  author: {
    kicker: '作者',
    bio: '本知识库与问答服务的作者。',
    homepage: '个人主页',
    contact: 'GitHub',
  },
  platformsLink: '多平台部署：Claude、ChatGPT、Gemini 共四种方式（v1.5）',
};

const en: Copy = {
  pageTitle: 'SDTM Pedia — a multilingual knowledge base and source-grounded Q&A for CDISC SDTM',
  description: 'The CDISC SDTM documentation is extensive and published in English only. SDTM Pedia structures it into a navigable knowledge base; sdtm-rag answers questions in the language in which they are asked, and every answer lists the knowledge-base sources it retrieved, each linked to the corresponding file.',
  eyebrow: 'Open-source project',
  h1a: 'A multilingual knowledge base',
  h1em: 'source-grounded Q&A',
  h1b: 'and ',
  h1c: ' for CDISC SDTM',
  lead: 'The CDISC SDTM documentation is extensive and published in English only. SDTM Pedia structures it into a navigable knowledge base; sdtm-rag answers questions in the language in which they are asked, and every answer lists the knowledge-base sources it retrieved, each linked to the corresponding file.',
  ctaAsk: 'Open the Q&A site',
  ctaKb: 'Browse 63 domains',
  ctaDocs: 'Documentation',
  trust: 'Independent open-source project, not affiliated with CDISC. The Q&A site offers 10 free questions per day; your own API key may also be used. Its interface is available in Chinese, Japanese, and English; questions may be asked in any language.',
  langChips: ['中文提问 · 中文回答', 'English question · English answer', '日本語の質問 · 日本語の回答', 'Other languages accepted'],
  demoQ: 'What is the difference between AESER and AESEV in the AE domain?',
  demoH: 'Intensity and seriousness: two independent attributes',
  demoA: [
    'AESEV records the intensity of the event (MILD / MODERATE / SEVERE) and uses codelist C66769',
    '; AESER records whether the event meets the regulatory definition of a serious adverse event (Y / N) and uses codelist C66742',
    '. Neither can be derived from the other: a SEVERE headache may still have AESER = N',
  ],
  demoNote: 'Condensed from an actual Q&A-site answer (2026-12-10), translated from Chinese. The Q&A site lists numbered sources beneath each answer; the in-text markers here are illustrative.',
  demoOpen: 'Ask a question',
  srcOpen: 'KB file',
  stats: {
    domains: 'SDTM domains',
    variables: 'variable definitions (per domain)',
    terms: 'controlled terms',
    coverage: 'atom-level verbatim coverage (May 2026 audit, adjusted denominator)',
    recall: 'retrieval source recall (140 questions)',
  },
  why: {
    kicker: 'BACKGROUND',
    h2: 'Extensive documentation, available in English only',
    p: 'Confirming which domain a variable belongs to, or which codelist applies, typically requires cross-referencing hundreds of PDF pages and several specification workbooks — a higher cost still for readers whose first language is not English. SDTM Pedia addresses this in two parts.',
    pains: ['535 pages across SDTMIG v3.4 and SDTM v2.0', '1,005 codelists and 37,939 controlled terms', 'Published in English only'],
    kbTag: 'sdtm-pedia · this site',
    kbH: 'Structured knowledge base',
    kbP: 'The standard organized into 293 Markdown files: specification, assumptions and examples for each of the 63 domains, together with controlled terminology, model and implementation-guide chapters. Content is verified against the source (99.02% atom-level verbatim coverage of the PDF; see the methodology) and can be read directly or used by other AI tools.',
    kbCta: 'Browse the knowledge base',
    qaTag: 'sdtm-rag · sdtm.bojiang.org',
    qaH: 'Source-grounded Q&A',
    qaP: 'Accepts questions in any language and answers in the same language. Each answer lists the knowledge-base sources it retrieved, each of which can be opened and checked. SDTM identifiers — domain codes, variable names, codelist codes — are kept in their original English form.',
    qaCta: 'Open the Q&A site',
  },
  how: {
    kicker: 'METHOD',
    h2: 'Three layers, each with an audit trail',
    p: 'The standard is first decomposed into verifiable Markdown and relevant passages are then retrieved; every answer lists the knowledge-base sources it retrieved, each of which can be opened and checked.',
    cards: [
      { h: 'Knowledge base', p: 'xlsx specifications and terminology converted programmatically; PDF content extracted with AI assistance in 11 batches, each verified. 12,487 PDF atoms reconciled verbatim: 99.02% coverage (adjusted denominator), 0 atoms judged hallucinated; 437 not individually adjudicated and disclosed; two non-conformance reports (NCR-001, NCR-002) published.' },
      { h: 'Retrieval', p: 'Hybrid vector and BM25 retrieval, supplemented by deterministic lookups for CT codes and variable-to-domain relationships that embeddings tend to miss. A 140-question gold set is re-run after any change to the knowledge base or retrieval.' },
      { h: 'Answer', p: 'The model answers only from retrieved passages, in the language of the question, and lists the knowledge-base sources it retrieved, each of which can be opened and checked. Counts that contradict the knowledge graph trigger an appended correction; use of a fallback model is disclosed in the interface.' },
    ],
  },
  kb: {
    kicker: 'KNOWLEDGE BASE',
    h2: '63 domains, each with specification, assumptions and examples',
    p: 'Filter by observation class; select a domain to open its folder (spec / assumptions / examples) on GitHub.',
    all: 'All',
    note: 'Also included: 91 terminology files, 6 model chapters, 6 implementation-guide chapters and a reverse index of 1,523 unique variables.',
    browse: 'Browse the full knowledge base on GitHub',
  },
  arch: {
    kicker: 'ARCHITECTURE',
    h2: 'Question-answering pipeline',
    p: 'The Q&A service is maintained in a separate repository, sdtm-rag, which pins this knowledge base by version tag.',
    ask: 'Question', askSub: 'any language',
    hybrid: 'Hybrid retrieval', hybridSub: 'Chroma + BM25 · RRF',
    lookup: 'Structured lookup', lookupSub: 'CT codes · variable→domain',
    ctx: 'Context assembly', ctxSub: '4,333 chunks',
    model: 'Answer model', modelSub: '8 providers',
    out: 'Answer with sources', outSub: 'count check · fallback disclosed',
  },
  ev: {
    kicker: 'EVALUATION',
    h2: 'Results published with reproduction commands',
    bigLabel: 'CDISC 140 questions · retrieval source recall (measures whether the correct sources are retrieved; answer quality is not scored)',
    rows: { single: 'Single-domain', mixed: 'Mixed', cross: 'Cross-domain', concept: 'Concept' },
    q: 'Qs',
    rerun: 'reproduce',
    unmet: 'the 2 questions below full marks (q38, q126) and the reasons are documented in sdtm-rag',
    kbH: 'Knowledge-base verification',
    kv: [
      ['PDF atoms', '12,487'],
      ['KB atoms', '10,435'],
      ['Coverage', '99.02% (atom-level, May 2026 audit, adjusted denominator)'],
      ['Atoms judged hallucinated', '0'],
      ['Spot-check error rate', '3.3% (2/60)'],
      ['Residual', '437 atoms not individually adjudicated, disclosed'],
    ],
    engH: 'Engineering',
    eng: [
      ['Q&A backend tests', '3,723 passing (63 skipped without local data, index, KB tags or Playwright)'],
      ['Q&A frontend tests', '161, all passing'],
      ['Model providers', '8; own API key supported'],
    ],
    method: 'Methodology and residuals',
  },
  author: {
    kicker: 'AUTHOR',
    bio: 'Author of this knowledge base and the Q&A service.',
    homepage: 'Homepage',
    contact: 'GitHub',
  },
  platformsLink: 'Platform deployments: four options across Claude, ChatGPT and Gemini (v1.5)',
};

const ja: Copy = {
  pageTitle: 'SDTM Pedia — CDISC SDTM のための多言語ナレッジベースと出典付き Q&A',
  description: 'CDISC SDTM の公式ドキュメントは分量が多く、英語でのみ提供されています。SDTM Pedia はこれを体系的なナレッジベースとして整理し、sdtm-rag は任意の言語による質問に同じ言語で回答します。各回答には検索したナレッジベースの出典を示し、該当するファイルを開いて確認できます。',
  eyebrow: 'オープンソースプロジェクト',
  h1a: 'CDISC SDTM のための',
  h1em: '出典付き Q&A',
  h1b: '多言語ナレッジベースと',
  h1c: '',
  lead: 'CDISC SDTM の公式ドキュメントは分量が多く、英語でのみ提供されています。SDTM Pedia はこれを体系的なナレッジベースとして整理し、sdtm-rag は任意の言語による質問に同じ言語で回答します。各回答には検索したナレッジベースの出典を示し、該当するファイルを開いて確認できます。',
  ctaAsk: 'Q&A サイトへ',
  ctaKb: '63 ドメインを見る',
  ctaDocs: 'ドキュメント',
  trust: '個人によるオープンソースプロジェクトであり、CDISC とは提携関係にありません。Q&A サイトは 1 日 10 問まで無料で、ご自身の API キーも利用できます。画面は中国語・日本語・英語に対応し、質問はどの言語でも可能です。',
  langChips: ['中文提问 · 中文回答', 'English question · English answer', '日本語の質問 · 日本語の回答', 'その他の言語でも質問可能'],
  demoQ: 'AE ドメインの AESER と AESEV の違いは何ですか？',
  demoH: '重症度と重篤性：互いに独立した 2 つの属性',
  demoA: [
    'AESEV は事象の重症度（MILD / MODERATE / SEVERE）を記録し、コードリスト C66769 を使用します',
    '。AESER は規制上の重篤な有害事象に該当するかを Y / N で記録し、コードリスト C66742 を使用します',
    '。両者は互いに導出できません。重症度が SEVERE の頭痛であっても、AESER = N となり得ます',
  ],
  demoNote: 'Q&A サイトの実際の回答（2026-12-10）を要約し、中国語から翻訳したものです。Q&A サイトでは回答の下に番号付きの出典を表示します。本文中の番号はイメージです。',
  demoOpen: '質問する',
  srcOpen: 'KB ファイル',
  stats: {
    domains: 'SDTM ドメイン',
    variables: '変数定義（ドメイン別）',
    terms: '統制用語',
    coverage: 'アトム単位の逐語カバー率（2026 年 5 月の監査、調整後分母）',
    recall: '140 問の検索出典リコール',
  },
  why: {
    kicker: '背景',
    h2: '分量が多く、英語でのみ提供される標準文書',
    p: 'ある変数がどのドメインに属し、どのコードリストを使用するかを確認するには、数百ページの PDF と複数の仕様書を横断して参照する必要があります。英語を母語としない利用者にとって、その負担はさらに大きくなります。SDTM Pedia は次の 2 つの要素でこの課題に対応します。',
    pains: ['SDTMIG v3.4 と SDTM v2.0 で計 535 ページ', 'コードリスト 1,005、統制用語 37,939', '英語版のみ提供'],
    kbTag: 'sdtm-pedia · 本サイト',
    kbH: '体系的なナレッジベース',
    kbP: '標準を 293 の Markdown ファイルに整理しました。63 ドメインごとに仕様・前提・例を収録し、統制用語、モデル、実装ガイドの各章も含みます。内容は原文と照合済みで（PDF アトム単位の逐語カバー率 99.02%、詳細は方法論を参照）、直接参照できるほか、他の AI ツールでも利用できます。',
    kbCta: 'ナレッジベースを見る',
    qaTag: 'sdtm-rag · sdtm.bojiang.org',
    qaH: '出典付き Q&A',
    qaP: '任意の言語による質問に対し、同じ言語で回答します。各回答には検索したナレッジベースの出典を示し、該当するナレッジベースのファイルを開いて確認できます。ドメインコード、変数名、コードリスト番号などの SDTM 識別子は英語の原形のまま保持します。',
    qaCta: 'Q&A サイトへ',
  },
  how: {
    kicker: '方法',
    h2: '3 層構成、各層に検証の記録',
    p: 'まず標準を検証可能な Markdown に分解し、次に関連箇所を検索します。各回答には検索したナレッジベースの出典を示し、該当するファイルを開いて確認できます。',
    cards: [
      { h: 'ナレッジベース', p: 'xlsx の仕様と用語はプログラムで変換しました。PDF の内容は AI の支援のもと 11 バッチに分けて抽出し、バッチごとに検証しています。12,487 の PDF アトムを逐語照合し、カバー率は 99.02%（調整後分母）、捏造（HALLUCINATED）と判定されたアトムは 0 件です。個別裁定を行っていない 437 件と、不適合 2 件（NCR-001、NCR-002）は公開しています。' },
      { h: '検索', p: 'ベクトル検索と BM25 によるハイブリッド検索に加え、埋め込みでは捉えにくい CT コードや「変数→ドメイン」の対応を決定的な表引きで補完します。ナレッジベースまたは検索処理の変更後には、140 問のゴールドセットを再実行します。' },
      { h: '回答', p: 'モデルは検索された箇所のみに基づき、質問と同じ言語で回答します。検索したナレッジベースの出典を示し、該当するファイルを開いて確認できます。件数がナレッジグラフと矛盾する場合は訂正を追記し、代替モデルを使用した場合は画面上に明示します。' },
    ],
  },
  kb: {
    kicker: 'ナレッジベース',
    h2: '63 ドメイン、それぞれに仕様・前提・例',
    p: '観察クラスで絞り込めます。ドメインを選択すると、GitHub 上の該当フォルダ（spec / assumptions / examples）が開きます。',
    all: 'すべて',
    note: 'このほか、用語ファイル 91、モデル章 6、実装ガイド章 6、および重複を除く 1,523 変数の逆引き索引を収録しています。',
    browse: 'GitHub でナレッジベース全体を見る',
  },
  arch: {
    kicker: 'アーキテクチャ',
    h2: '質問応答の処理フロー',
    p: 'Q&A サービスは独立したリポジトリ sdtm-rag で管理され、本ナレッジベースをバージョンタグで参照しています。',
    ask: '質問', askSub: '任意の言語',
    hybrid: 'ハイブリッド検索', hybridSub: 'Chroma + BM25 · RRF',
    lookup: '構造化検索', lookupSub: 'CT コード · 変数→ドメイン',
    ctx: 'コンテキスト構築', ctxSub: '4,333 チャンク',
    model: '回答モデル', modelSub: '8 プロバイダ',
    out: '回答と出典', outSub: '件数チェック · 代替モデル明示',
  },
  ev: {
    kicker: '評価',
    h2: '評価結果と再現コマンドを公開',
    bigLabel: 'CDISC 140 問 · 検索出典リコール（正しい出典が検索されたかを評価。回答品質は対象外）',
    rows: { single: '単一ドメイン', mixed: '混合', cross: 'クロスドメイン', concept: '概念' },
    q: '問',
    rerun: '再現',
    unmet: '満点に満たない 2 問（q38、q126）とその理由は sdtm-rag で公開しています',
    kbH: 'ナレッジベースの検証',
    kv: [
      ['PDF アトム', '12,487'],
      ['KB アトム', '10,435'],
      ['カバー率', '99.02%（アトム単位、2026 年 5 月の監査、調整後分母）'],
      ['捏造（HALLUCINATED）と判定されたアトム', '0'],
      ['抜き取り誤判定率', '3.3%（2/60）'],
      ['残件', '個別裁定なし 437 件（公開済み）'],
    ],
    engH: 'エンジニアリング',
    eng: [
      ['Q&A バックエンドテスト', '3,723 件合格（ローカルデータ、インデックス、KB タグまたは Playwright がない環境では 63 件スキップ）'],
      ['Q&A フロントエンドテスト', '161 件、すべて合格'],
      ['モデルプロバイダ', '8 社、独自 API キーに対応'],
    ],
    method: '方法論と残件',
  },
  author: {
    kicker: '作者',
    bio: '本ナレッジベースおよび Q&A サービスの作者です。',
    homepage: 'ホームページ',
    contact: 'GitHub',
  },
  platformsLink: 'マルチプラットフォーム展開：Claude、ChatGPT、Gemini の 4 つの方法（v1.5）',
};

export const LANDING: Record<Lang, Copy> = { zh, en, ja };
