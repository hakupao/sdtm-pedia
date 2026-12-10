<a id="top"></a>

<div align="center">

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=700&size=40&pause=1000&color=36BCF7&center=true&vCenter=true&random=false&width=600&height=80&lines=SDTM+Pedia" alt="SDTM Pedia" />
</a>

<p><strong>面向 CDISC SDTM 标准的多语言知识库与可溯源问答。</strong></p>

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![SDTM IG](https://img.shields.io/badge/SDTM_IG-v3.4-blue.svg)](https://www.cdisc.org/standards/foundational/sdtmig)
[![SDTM](https://img.shields.io/badge/SDTM-v2.0-blue.svg)](https://www.cdisc.org/standards/foundational/sdtm)
[![Domains](https://img.shields.io/badge/Domains-63-green.svg)](knowledge_base/domains/)
[![Files](https://img.shields.io/badge/Files-293-green.svg)](knowledge_base/)
[![Codelists](https://img.shields.io/badge/Codelists-1%2C005-orange.svg)](knowledge_base/terminology/)
[![Terms](https://img.shields.io/badge/Terms-37%2C939-orange.svg)](knowledge_base/terminology/)
[![知识库站](https://img.shields.io/badge/Knowledge_base-sdtm.bojiangz.com-4f46e5.svg)](https://sdtm.bojiangz.com/)
[![问答站](https://img.shields.io/badge/Q%26A-sdtm.bojiang.org-0891b2.svg)](https://sdtm.bojiang.org)
[![问答服务](https://img.shields.io/badge/Q%26A_service-sdtm--rag-8a2be2.svg)](https://github.com/hakupao/sdtm-rag)

[English](README.md) | [中文](README_CN.md)

</div>

---

## 关于本项目

CDISC SDTM 官方文档篇幅浩繁且仅有英文版本。**SDTM Pedia** 将其整理为结构化知识库；**[sdtm-rag](https://github.com/hakupao/sdtm-rag)** 支持以任意语言提问，并以同一语言给出逐条标注出处的回答，帮助使用者高效理解与应用标准。

**问题背景。** SDTMIG v3.4 与 SDTM v2.0 合计 535 页 PDF，CDISC 受控术语另含 1,005 个码表、37,939 个术语。确认一个变量所属的域及其适用码表，通常需要在 PDF 与多份规格表之间交叉查阅；对非英语母语的使用者而言，查阅成本更高。

| 组成部分 | 说明 | 访问方式 |
|---|---|---|
| **sdtm-pedia**（本仓库） | 结构化知识库：**293 个 Markdown 内容文件**（另含 `INDEX.md` / `ROUTING.md` / `VARIABLE_INDEX.md` 3 个导航索引），覆盖 63 个域、受控术语、SDTM 模型及实施指南章节。内容经原文核验（PDF 内容原子级逐字对账覆盖率 99.02%，详见 [METHODOLOGY.md](METHODOLOGY.md)）。 | 知识库站 **[sdtm.bojiangz.com](https://sdtm.bojiangz.com/)**（主入口）· [`knowledge_base/`](knowledge_base/) |
| **[sdtm-rag](https://github.com/hakupao/sdtm-rag)** | 基于本知识库的可溯源问答：混合检索与知识图谱。支持以任意语言提问，以同一语言作答，并标注所引用的知识库文件。 | 问答站 **[sdtm.bojiang.org](https://sdtm.bojiang.org)** — 每日 10 次免费提问，亦可使用自有 API key；界面提供中文、日文与英文 |

知识库由普通文件构成，可直接阅读，也可供任意 AI 工具使用，无需向量数据库。问答站的回答由大模型生成，请以 CDISC 原文为准。本项目为个人开源项目，并非 CDISC 产品。

> **如何确认 AI 抽取的知识库可信？** 详见 [METHODOLOGY.md](METHODOLOGY.md) — 数据来源、可追溯性、校验阶段发现并关闭的两项不合格，以及如何对照 PDF 原文核验任一回答。

## 核心特性

| 特性 | 说明 |
|------|------|
| **PDF → Markdown** | 将 535+ 页 SDTM PDF 规范转化为结构化、可检索的 Markdown |
| **63 个 Domain** | 完整覆盖 SDTM IG v3.4 全部 domain，每个含 `spec.md` + `assumptions.md` + `examples.md` |
| **37,939 个术语** | 完整的 CDISC Controlled Terminology——1,005 个 codelist，全部索引 |
| **AI 友好** | 专为 LLM 设计的知识库结构——可直接用于 Claude Projects、Cursor 等 |
| **零基础设施** | 无需向量数据库、无需嵌入管道——仅靠文件和目录结构即可工作 |
| **独立验证** | 逐 atom 对照源 PDF 审计——覆盖率 99.02%，0 个幻觉 atom |

## 架构设计

```mermaid
graph LR
    subgraph 源文件
        A[SDTMIG v3.4 PDF<br/>461 页]
        B[SDTM v2.0 PDF<br/>74 页]
        C[SDTMIG v3.4 xlsx<br/>63 个 domain]
        D[Terminology xlsx<br/>1,005 个 codelist]
    end

    subgraph 处理流程
        E[Python 脚本<br/>自动生成与校验]
        F[AI 辅助提取<br/>assumptions 与 examples]
    end

    subgraph 知识库
        G[model/<br/>6 个文件]
        H[chapters/<br/>6 个文件]
        I[domains/<br/>63 × 3 个文件]
        J[terminology/<br/>91 个文件]
        K[INDEX.md]
    end

    subgraph 使用方
        L[Claude Project]
        M[Claude Code]
        N[其他 LLM]
        O[sdtm-rag<br/>RAG + 知识图谱问答]
    end

    A --> E
    B --> F
    C --> E
    D --> E
    A --> F
    E --> G
    E --> J
    F --> H
    F --> I
    E --> I
    G --> K
    H --> K
    I --> K
    J --> K
    K --> L
    K --> M
    K --> N
    K -.git submodule.-> O
```

## 生态

| 组成 | 位置 | 说明 |
|------|------|------|
| **知识库** | [`knowledge_base/`](knowledge_base/)（本仓） | 293 个内容文件 + 3 个导航索引——本项目的成果本体 |
| **知识库站** | [sdtm.bojiangz.com](https://sdtm.bojiangz.com/)（亦可用 [sdtm-pedia.pages.dev](https://sdtm-pedia.pages.dev/)） | 主入口：项目概述、63 个域、评测、使用文档及已存档的四平台部署包（中文 / 英文 / 日文，默认按浏览器语言显示），由 [`web/`](web/) 构建 |
| **发布包** | [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases)——v1.0、v1.1、v1.4 | 按平台打包的 zip（Claude Projects、ChatGPT GPTs、Gemini Gems、NotebookLM）；源文件在 [`releases/`](releases/) |
| **问答服务** | [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag) | 基于本知识库的 RAG + 知识图谱问答服务（以 git submodule 方式引用本仓）。问答站：[sdtm.bojiang.org](https://sdtm.bojiang.org) — 支持以任意语言提问，并以同一语言给出标注出处的回答。 |

**两个仓库如何保持同步**

```mermaid
graph LR
    P[sdtm-pedia<br/>knowledge_base/] -- "git submodule<br/>vendor/sdtm-pedia" --> R[sdtm-rag<br/>索引 + 知识图谱 + API]
    R -- "答错 / 答不出<br/>根因在 KB 内容" --> P
```

- SDTM 内容的修正**先在本仓完成**（可溯源到 PDF、通过链接检查），并打上 `kb-YYYY.MM.DD` tag（首个为 `kb-2026.11.25`）。sdtm-rag 把 submodule 钉到这类 tag 再重建索引，每次部署都能对应到一个有名字的 KB 版本。
- 检索、排序、答案生成的问题请提到 [sdtm-rag 的 issues](https://github.com/hakupao/sdtm-rag/issues)；内容本身的问题请提到[本仓 issues](https://github.com/hakupao/sdtm-pedia/issues)。

## 如何使用知识库

- **在 AI 平台上用**——直接用在线实例，或自部署发布包，见[快速开始](#快速开始)。
- **当作纯 Markdown 用**——让 Claude Code、Cursor 或任何支持读文件的 LLM 指向 `knowledge_base/`。从 `INDEX.md` 进入，再用 `ROUTING.md`（问题 → 文件）和 `VARIABLE_INDEX.md`（变量 → domain）定位。
- **人工阅读**——每个 domain 目录都有 `spec.md`（变量）、`assumptions.md`（业务规则）和 `examples.md`（数据示例）。

## 质量与验证

知识库怎么构建、怎么检查，写在 [METHODOLOGY.md](METHODOLOGY.md)：权威来源、构建流程、如何拿单条回答对照源 PDF 核查，以及发现并关闭的不符合项。

另有一轮字面级审计，把知识库与源 PDF 逐个 atom 对照。最终数字出自 [`archive/deep_verification/RETROSPECTIVE.md`](archive/deep_verification/RETROSPECTIVE.md)：

| 指标 | 值 |
|------|----|
| PDF atom 数 | 12,487 |
| 知识库 atom 数 | 10,435 |
| 覆盖率（调整分母） | 99.02% |
| 判定为 HALLUCINATED 的 atom | 0 |
| 发现并修复的 Issue | 12 个（Issue 5–16） |
| 最终抽检的内容误判率 | 3.3%（2/60） |

逐批证据在 [`archive/deep_verification/evidence/checkpoints/`](archive/deep_verification/evidence/checkpoints/)。

## 项目结构

```
sdtm-pedia/
├── knowledge_base/              # 知识库（293 个内容文件 + 3 个索引）
│   ├── INDEX.md                 # 全局索引——导航入口
│   ├── model/                   # SDTM v2.0 概念模型（6 个文件）
│   │   ├── concepts_and_terms.md
│   │   ├── observation_classes.md
│   │   ├── special_purpose_domains.md
│   │   ├── associated_persons.md
│   │   ├── study_level_data.md
│   │   └── relationship_datasets.md
│   ├── chapters/                # SDTMIG v3.4 通用章节（6 个文件）
│   │   ├── ch01_introduction.md
│   │   ├── ch02_fundamentals.md
│   │   ├── ch03_submitting_data.md
│   │   ├── ch04_general_assumptions.md
│   │   ├── ch08_relationships.md
│   │   └── ch10_appendices.md
│   ├── domains/                 # 63 个 domain × 每个 3 个文件
│   │   ├── AE/
│   │   │   ├── spec.md          # 变量规格表
│   │   │   ├── assumptions.md   # Domain 特有业务规则
│   │   │   └── examples.md      # 实现示例与数据表
│   │   ├── CM/
│   │   ├── DM/
│   │   ├── LB/
│   │   └── ...                  # 共 63 个 domain
│   ├── terminology/             # CDISC 受控术语（91 个文件）
│   │   ├── core/                # 核心 codelist（42 个文件）
│   │   ├── questionnaires/      # 问卷 codelist（43 个文件）
│   │   └── supplementary/       # 补充 codelist（6 个文件）
│   ├── ROUTING.md               # 问题路由索引（Phase 6.1）
│   └── VARIABLE_INDEX.md        # 变量级反向索引（Phase 6.3）
│
├── releases/v1.{0,1,2,3,4}/     # 各平台自包含发布包（最新: v1.4, 2026-05-22）
├── web/                         # Astro 网站（prod: sdtm.bojiangz.com）
├── tools/                       # build_release.sh（发布包 + 清单）、check_links.py
├── docs/                        # PROGRESS.md、TRACEABILITY.md、PATH_MAP.md（新旧路径对照）
│
├── archive/                     # 已收口的工作线（只读）
│   ├── deep_verification/       # PDF→KB 字面级审计——已完成（覆盖率 99.02%）
│   ├── ai_platforms/            # 4 平台 AI 部署工作区（CLOSED）
│   ├── jp_delivery/             # 日语交付文档（CLOSED）
│   └── legacy/                  # 废弃的 v0 知识库 + 旧日志
│
├── .work/                       # 过程记录：计划、验证、工作日志、变更链
│
├── METHODOLOGY.md · DISCLAIMER.md · LICENSE（CC BY 4.0）
└── source/                      # CDISC 源 PDF/xlsx——仅本地保存，不随仓分发
```

## Domain 覆盖范围

<details>
<summary><b>特殊用途域（5 个）</b></summary>

| Domain | 名称 |
|--------|------|
| CO | Comments（注释） |
| DM | Demographics（人口统计学） |
| SE | Subject Elements（受试者阶段） |
| SM | Subject Disease Milestones（受试者疾病里程碑） |
| SV | Subject Visits（受试者访视） |

</details>

<details>
<summary><b>干预域（7 个）</b></summary>

| Domain | 名称 |
|--------|------|
| AG | Procedure Agents（手术用药） |
| CM | Concomitant/Prior Medications（合并/既往用药） |
| EC | Exposure as Collected（暴露-采集态） |
| EX | Exposure（暴露） |
| ML | Meal Data（饮食数据） |
| PR | Procedures（手术/操作） |
| SU | Substance Use（物质使用） |

</details>

<details>
<summary><b>事件域（7 个）</b></summary>

| Domain | 名称 |
|--------|------|
| AE | Adverse Events（不良事件） |
| BE | Biospecimen Events（生物标本事件） |
| CE | Clinical Events（临床事件） |
| DS | Disposition（受试者处置） |
| DV | Protocol Deviations（方案偏离） |
| HO | Healthcare Encounters（医疗接触） |
| MH | Medical History（既往病史） |

</details>

<details>
<summary><b>发现域（32 个）</b></summary>

| Domain | 名称 |
|--------|------|
| BS | Biospecimen Findings（生物标本发现） |
| CP | Cell Phenotype Findings（细胞表型发现） |
| CV | Cardiovascular System Findings（心血管系统发现） |
| DA | Product Accountability（产品清点） |
| DD | Death Details（死亡详情） |
| EG | ECG Test Results（心电图检查结果） |
| FA | Findings About Events or Interventions（事件/干预相关发现） |
| FT | Functional Tests（功能检查） |
| GF | Genomics Findings（基因组发现） |
| IE | Inclusion/Exclusion Criteria Not Met（未满足的入排标准） |
| IS | Immunogenicity Specimen Assessments（免疫原性标本评估） |
| LB | Laboratory Test Results（实验室检查结果） |
| MB | Microbiology Specimen（微生物学标本） |
| MI | Microscopic Findings（显微镜发现） |
| MK | Musculoskeletal System Findings（肌肉骨骼系统发现） |
| MS | Microbiology Susceptibility（微生物药敏） |
| NV | Nervous System Findings（神经系统发现） |
| OE | Ophthalmic Examinations（眼科检查） |
| PC | Pharmacokinetics Concentrations（药代动力学浓度） |
| PE | Physical Examination（体格检查） |
| PP | Pharmacokinetics Parameters（药代动力学参数） |
| QS | Questionnaires（问卷） |
| RE | Respiratory System Findings（呼吸系统发现） |
| RP | Reproductive System Findings（生殖系统发现） |
| RS | Disease Response and Clin Classification（疾病应答与临床分类） |
| SC | Subject Characteristics（受试者特征） |
| SR | Skin Response（皮肤反应） |
| SS | Subject Status（受试者状态） |
| TR | Tumor/Lesion Results（肿瘤/病灶结果） |
| TU | Tumor/Lesion Identification（肿瘤/病灶识别） |
| UR | Urinary System Findings（泌尿系统发现） |
| VS | Vital Signs（生命体征） |

</details>

<details>
<summary><b>试验设计域（7 个）</b></summary>

| Domain | 名称 |
|--------|------|
| TA | Trial Arms（试验组别） |
| TD | Trial Disease Assessments（试验疾病评估） |
| TE | Trial Elements（试验阶段） |
| TI | Trial Inclusion/Exclusion Criteria（试验入排标准） |
| TM | Trial Disease Milestones（试验疾病里程碑） |
| TS | Trial Summary（试验概要） |
| TV | Trial Visits（试验访视） |

</details>

<details>
<summary><b>关系与研究参考域（5 个）</b></summary>

| Domain | 名称 |
|--------|------|
| OI | Non-host Organism Identifiers（非宿主生物标识符） |
| RELREC | Related Records（关联记录） |
| RELSPEC | Related Specimens（关联标本） |
| RELSUB | Related Subjects（关联受试者） |
| SUPPQUAL | Supplemental Qualifiers（补充限定符） |

</details>

## 快速开始

### 直接提问（无需部署）

访问问答站 **[sdtm.bojiang.org](https://sdtm.bojiang.org)**，以任意语言提问，例如「AESER 与 AESEV 有何区别？」或 *"What is the difference between AESER and AESEV?"*。回答以同一语言给出，并列出所引用的知识库文件。如需直接查阅知识库，请访问 **[sdtm.bojiangz.com](https://sdtm.bojiangz.com/)**。

### 使用四平台在线实例（已存档，无需部署）

以下四平台部署线已于 2026-06-15 冻结，实例与部署包原样保留。

已经建好的在线实例，打开即用——无需安装、无需 API key（可能需要登录对应平台账号）。

| 平台 | 直达链接 |
|------|---------|
| **ChatGPT GPT** | [打开 ↗](https://chatgpt.com/g/g-69e635b99e848191a2818cd8e8e7e9cc-sdtm-knowledge-base) |
| **Gemini Gem** | [打开 ↗](https://gemini.google.com/gem/10HcbqLoT3UxTj0O63M8qgPHpMxGNkHay?usp=sharing) |
| **NotebookLM** | [打开 ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> Claude Projects 无法通过链接分享——如需使用，请用下方"方式 A"自行部署。

### 方式 A — 在主流 AI 平台自部署（推荐）

[`releases/v1.4/`](releases/v1.4/)（最新版, 2026-05-22）提供 **4 个平台**（Claude Projects / ChatGPT GPTs / Gemini Gems / NotebookLM）的开箱即用部署包。每个平台子目录自成一体：system prompt + 上传文件 + 三语教程（zh/en/ja）；同样的包也可以从 [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) 下载 zip。早期 release（`releases/v1.{0,1,2,3}/`）作为不可变历史保留。注意: **v1.4 起 Gemini 切换到 MAINTAINED_NO_SANITY_TEST 模式** — 仍交付 bundle, 但停 sanity 测试, 用户自验。

1. **克隆仓库**（或从 GitHub Releases 下载对应平台的 zip）
   ```bash
   git clone https://github.com/hakupao/sdtm-pedia.git
   cd sdtm-pedia/releases/v1.4
   ```

2. **挑一个平台** — 阅读 `README.zh.md` 和 `PLATFORM_COMPARISON.zh.md`（容量、分享方式、Audio Overview 等）

3. **跟着教程走** — `self_deploy/<平台>/tutorial.zh.md`，所需上传文件和 prompt 都在同一目录

4. **用演示题验证** — `DEMO_QUESTIONS.md` 含 10 题 × 三语 + 期望答案

> 消费者侧总览见 `USER_GUIDE.zh.md`，已知限制见 `KNOWN_LIMITATIONS.en.md`，发布历史见 `CHANGELOG.md`。

### 方式 B — 搭配 Claude Code 使用

将 Claude Code 指向 `knowledge_base/` 目录，它会通过 `INDEX.md` + `ROUTING.md` + `VARIABLE_INDEX.md` 自动导航并按需读取相关文件。

```
AE domain 有哪些 Required 变量？
DM 的 RFSTDTC 怎么填？
SEX 绑定哪个 codelist？
```

### 方式 C — 搭配其他 LLM 使用

知识库是纯 Markdown 格式，可用于任何支持文件上下文的 LLM（Cursor、Windsurf、GitHub Copilot 等）。

## 源文件

| 文档 | 版本 | 内容 |
|------|------|------|
| SDTM Implementation Guide | v3.4 | 461 页——domain 规范、假设、示例 |
| SDTM（Study Data Tabulation Model） | v2.0 Final（2021-11-29） | 74 页——概念模型 |
| SDTMIG v3.4 xlsx | — | 63 个 domain，1,917 个变量 |
| SDTM Terminology xlsx | — | 1,005 个 codelist / 37,939 个术语 |

## 路线图

- [x] Phase 1 — xlsx 自动生成（spec.md + terminology）
- [x] Phase 2 — PDF 页码索引
- [x] Phase 3 — PDF 逐批提取（assumptions + examples）
- [x] Phase 4 — 补充内容（model + chapters）
- [x] Phase 5 — 验证与 INDEX.md
- [x] Phase 6.1 — 问题路由索引（`knowledge_base/ROUTING.md`）
- [x] Phase 6.2 — Domain 交叉引用（写入各 domain 的 `spec.md` 末尾）
- [x] Phase 6.3 — 变量级反向索引（`knowledge_base/VARIABLE_INDEX.md`，1,523 个变量）
- [x] Phase 6.5 — 多平台 AI 部署 + Release v1.0 → v1.4（4 平台，最新 `releases/v1.4/`；v1.4 起 Gemini 转 MAINTAINED_NO_SANITY_TEST）
- [x] Deep Verification — PDF→KB 字面级 atom 逐条审计（已完成：P1–P7，覆盖率 99.02%，详见[质量与验证](#质量与验证)）
- [x] Phase 7 — RAG 问答 + 知识图谱服务：已拆到 [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag)（见上文[生态](#生态)）

## 作者

**Bojiang Zhang** — Clinical Data Engineer, Oncology · [bojiang.org](https://bojiang.org) · GitHub [@hakupao](https://github.com/hakupao)

## 免责声明

知识库内容源自 CDISC 发布的标准。**CDISC** 是 Clinical Data Interchange Standards Consortium 的注册商标。本项目与 CDISC **没有**任何隶属、背书或赞助关系。

- 由于版权限制，原始 CDISC 源文件（PDF/xlsx）**未包含**在本仓库中
- 本知识库**不应**被视为 CDISC 官方出版物的替代品
- 用于监管提交时，请始终参考 CDISC 官方标准

完整免责声明请参阅 [DISCLAIMER.md](DISCLAIMER.md)。

## 许可协议

本项目采用 [知识共享署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 进行许可。该许可仅适用于知识库的原创结构化和格式化工作——底层标准定义的知识产权仍归 CDISC 所有。

## 致谢

- [CDISC](https://www.cdisc.org/) — 制定并发布 SDTM 标准
- [Claude](https://claude.ai/) — AI 辅助提取与校验流程

---

<div align="center">

[![Star History Chart](https://api.star-history.com/svg?repos=hakupao/sdtm-pedia&type=Date)](https://star-history.com/#hakupao/sdtm-pedia)

<a href="https://github.com/hakupao/sdtm-pedia/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=hakupao/sdtm-pedia" alt="Contributors" />
</a>

<br/>

**如本项目对您的 SDTM 工作有所帮助，欢迎 Star。**

</div>

<p align="right">(<a href="#top">back to top</a>)</p>
