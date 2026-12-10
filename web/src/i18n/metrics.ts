// Copy for the quantified platform comparison (PlatformMetrics.astro, platform cards).
// Numbers live in src/data/platform-metrics.ts; this file holds words only.
import type { Lang } from './helpers';

interface MetricsCopy {
  kicker: string;
  h2: string;
  lead: string;
  scoreH: string;
  retestMark: string;
  best: string;
  tableH: string;
  srHeader: string;
  rows: { core: string; premise: string; extended: string; check: string; bundle: string };
  rowHints: { core: string; premise: string; extended: string; check: string; bundle: string };
  staleCheck: string;
  files: (n: number, notebook: boolean) => string;
  cardScore: string;
  cardBundle: string;
  notes: string[];
}

export const METRICS: Record<Lang, MetricsCopy> = {
  zh: {
    kicker: '量化比较',
    h2: '标准测试集得分与部署规模',
    lead: '以下数据均取自本项目的测试与发布记录，未经估算。得分反映部署当时的表现，不代表各平台当前的通用能力。',
    scoreH: '17 题标准测试集得分',
    retestMark: '复测',
    best: '最高',
    tableH: '分项得分与部署规模',
    srHeader: '项目',
    rows: {
      core: '核心问题',
      premise: '错误前提识别',
      extended: '扩展主题',
      check: 'v1.4 改版后复查',
      bundle: '部署资料（v1.4）',
    },
    rowHints: {
      core: '10 题：新增域、域边界、时间变量、受控术语、补充限定符等',
      premise: '3 题：题目含有不存在的变量、表或已废止的域',
      extended: '4 题：Dataset-JSON、受控术语版本、真实世界数据、跨域时间对齐',
      check: '4 题：v1.4 重写各平台指令后的针对性复查',
      bundle: '上传至平台的文件数与总体积',
    },
    staleCheck: '其后调整指令，未复测',
    files: (n, nb) => (nb ? `${n} 个来源` : `${n} 个文件`),
    cardScore: '测试集得分',
    cardBundle: '部署资料',
    notes: [
      '测试集：本项目自建的 17 题 SDTM 问答测试集；每题回答完全正确计 1 分，部分正确计 0.5 分，错误计 0 分。',
      'Claude、ChatGPT、NotebookLM 为首轮成绩（2026-04-22）。Gemini 首轮得分为 12/17，其中 3 道错误前提题全部答错；修订后的指令针对这 3 道题加入了专门规则，2026-04-23 复测得分为 16/17。因此 Gemini 的复测结果并非独立测试；错误前提识别一行四个平台得分相同，均不标示最高。',
      '测试时 Claude、ChatGPT、Gemini 可使用联网检索和模型自身知识；NotebookLM 仅依据已上传资料作答，对资料范围以外的问题会说明无法回答，因此在 1 道核心问题和 2 道扩展主题上失分。',
      'v1.4（2026-05）重写了各平台指令，此后未重新进行 17 题全量测试，仅于 2026-05-20 做 4 题针对性复查；复查后资料包又重新生成过一次，未再复查。Gemini 复查得分为 3/4，其后指令再次调整，未再复测。',
      '部署资料取自 v1.4 发布包，体积为四舍五入后的约数。平台套餐、团队共享、联网与上传条件为部署时（2026-04 至 2026-05）的情况，请以各平台现行说明为准。',
    ],
  },
  en: {
    kicker: 'By the numbers',
    h2: 'Test-set scores and deployment size',
    lead: 'All figures come from this project’s own test and release records; none are estimated. Scores reflect each deployment at the time it was tested, not the general capability of the platform today.',
    scoreH: 'Score on the 17-question test set',
    retestMark: 're-test',
    best: 'Top',
    tableH: 'Score breakdown and deployment size',
    srHeader: 'Item',
    rows: {
      core: 'Core questions',
      premise: 'False-premise detection',
      extended: 'Extended topics',
      check: 'Post-v1.4 follow-up check',
      bundle: 'Deployed material (v1.4)',
    },
    rowHints: {
      core: '10 questions: new domains, domain boundaries, timing variables, controlled terminology, supplemental qualifiers',
      premise: '3 questions containing a variable or table that does not exist, or a retired domain',
      extended: '4 questions: Dataset-JSON, terminology versions, real-world data, cross-domain date alignment',
      check: '4 targeted questions after the v1.4 rewrite of each platform’s instructions',
      bundle: 'Number and total size of files uploaded to the platform',
    },
    staleCheck: 'instructions changed afterwards; not re-tested',
    files: (n, nb) => (nb ? `${n} sources` : `${n} files`),
    cardScore: 'Test-set score',
    cardBundle: 'Deployed material',
    notes: [
      'Test set: the project’s own 17-question SDTM test set. A fully correct answer scores 1, a partly correct answer 0.5, and an incorrect answer 0.',
      'Claude, ChatGPT and NotebookLM scores are from the first round (2026-04-22). Gemini scored 12/17 in the first round, answering all three false-premise questions incorrectly; its revised instructions added rules aimed at those three questions, and it scored 16/17 when re-tested on 2026-04-23. Gemini’s re-test is therefore not an independent result. All four platforms score the same on false-premise detection, so no top score is marked in that row.',
      'During testing, Claude, ChatGPT and Gemini could use web search and the model’s own knowledge. NotebookLM answers only from the uploaded material and states when a question falls outside it, which cost it points on one core question and two extended topics.',
      'Release v1.4 (2026-05) rewrote the instructions for every platform. The full 17-question test was not repeated; a 4-question follow-up check was run on 2026-05-20, and the bundles were regenerated once more afterwards without a further check. Gemini scored 3/4 in that check; its instructions were then changed again and it was not re-tested.',
      'Deployed material is taken from the v1.4 release bundles; sizes are rounded approximations. Plan, team-sharing, web-access and upload conditions are as they stood at deployment (April–May 2026); consult each platform’s current documentation.',
    ],
  },
  ja: {
    kicker: '定量比較',
    h2: '標準テストセットの得点とデプロイ規模',
    lead: '以下の数値はすべて本プロジェクトのテスト記録およびリリース記録に基づくもので、推計値は含みません。得点は各デプロイをテストした時点の結果であり、各プラットフォームの現在の一般的な性能を示すものではありません。',
    scoreH: '17 問の標準テストセットの得点',
    retestMark: '再テスト',
    best: '最高',
    tableH: '項目別得点とデプロイ規模',
    srHeader: '項目',
    rows: {
      core: '基本問題',
      premise: '誤った前提の検出',
      extended: '発展テーマ',
      check: 'v1.4 改版後の確認',
      bundle: 'デプロイ資料（v1.4）',
    },
    rowHints: {
      core: '10 問：新規ドメイン、ドメインの境界、時間変数、統制用語、補足修飾子など',
      premise: '3 問：存在しない変数・テーブル、または廃止されたドメインを含む設問',
      extended: '4 問：Dataset-JSON、統制用語のバージョン、リアルワールドデータ、ドメイン間の日付整合',
      check: '4 問：v1.4 で各プラットフォームの指示文を書き直した後の重点確認',
      bundle: 'プラットフォームにアップロードしたファイル数と合計サイズ',
    },
    staleCheck: 'その後指示文を変更、再テストなし',
    files: (n, nb) => (nb ? `${n} ソース` : `${n} ファイル`),
    cardScore: 'テストセット得点',
    cardBundle: 'デプロイ資料',
    notes: [
      'テストセット：本プロジェクトで作成した 17 問の SDTM 質問セットです。回答が完全に正しい場合は 1 点、部分的に正しい場合は 0.5 点、誤りの場合は 0 点としています。',
      'Claude、ChatGPT、NotebookLM は初回の得点です（2026-04-22）。Gemini は初回 12/17 で、誤った前提を含む 3 問はすべて誤答でした。改訂した指示文にはこの 3 問を対象とする規則を加えており、2026-04-23 の再テストで 16/17 となりました。したがって Gemini の再テスト結果は独立したテスト結果ではありません。誤った前提の検出は 4 プラットフォームとも同点のため、最高点の表示はしていません。',
      'テスト時、Claude、ChatGPT、Gemini は Web 検索とモデル自身の知識を利用できました。NotebookLM はアップロード済みの資料のみに基づいて回答し、資料の範囲外の質問には回答できない旨を示すため、基本問題 1 問と発展テーマ 2 問で失点しています。',
      'v1.4（2026-05）で各プラットフォームの指示文を書き直しました。その後 17 問の全数テストは実施しておらず、2026-05-20 に 4 問の重点確認のみを行いました。確認後に資料パッケージを再生成しましたが、再確認は行っていません。Gemini はこの確認で 3/4 となり、その後指示文を再度変更したため、再テストは行っていません。',
      'デプロイ資料は v1.4 リリースパッケージに基づき、サイズは四捨五入した概数です。プランの条件、チーム共有、Web 検索、アップロード上限はデプロイ時（2026 年 4～5 月）の状況です。最新の条件は各プラットフォームの公式説明をご確認ください。',
    ],
  },
};
