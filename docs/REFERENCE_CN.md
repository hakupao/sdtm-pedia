# SDTM Pedia — 参考资料

[English](REFERENCE.md) · 返回 [README](../README_CN.md)

以下内容于 2026-12-10 自 README 迁出，内容未作实质改动：两个仓库的同步方式、知识库的使用方式、核验数据、仓库结构、域清单、平台部署方式（2026-12-10 更新为 v1.5）、源文件与路线图。

## 生态

| 组成 | 位置 | 说明 |
|------|------|------|
| **知识库** | [`knowledge_base/`](../knowledge_base/)（本仓） | 293 个内容文件 + 3 个导航索引——本项目的成果本体 |
| **知识库站** | [sdtm.bojiangz.com](https://sdtm.bojiangz.com/)（亦可用 [sdtm-pedia.pages.dev](https://sdtm-pedia.pages.dev/)） | 主入口：项目概述、63 个域、评测、使用文档及四种平台部署方式（中文 / 英文 / 日文，默认按浏览器语言显示），由 [`web/`](../web/) 构建 |
| **发布包** | [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases)——v1.0、v1.1、v1.4（v1.5 待发布） | 按平台打包的 zip（v1.5：Claude Projects、ChatGPT Projects、Gemini Skills、Gemini Notebook）；源文件在 [`releases/`](../releases/) |
| **问答服务** | [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag) | 基于本知识库的 RAG + 知识图谱问答服务（以 git submodule 方式引用本仓）。问答站：[sdtm.bojiang.org](https://sdtm.bojiang.org) — 支持以任意语言提问，并以同一语言作答；每条回答列出所检索的知识库来源。 |

**两个仓库如何保持同步**

```mermaid
graph LR
    P[sdtm-pedia<br/>knowledge_base/] -- "git submodule<br/>vendor/sdtm-pedia" --> R[sdtm-rag<br/>索引 + 知识图谱 + API]
    R -- "答错 / 答不出<br/>根因在 KB 内容" --> P
```

- SDTM 内容的修正**先在本仓完成**（可溯源到 PDF、通过链接检查），并打上 `kb-YYYY.MM.DD` tag（首个为 `kb-2026.11.25`）。sdtm-rag 把 submodule 钉到这类 tag 再重建索引，每次部署都能对应到一个有名字的 KB 版本。
- 检索、排序、答案生成的问题请提到 [sdtm-rag 的 issues](https://github.com/hakupao/sdtm-rag/issues)；内容本身的问题请提到[本仓 issues](https://github.com/hakupao/sdtm-pedia/issues)。

## 如何使用知识库

- **当作纯 Markdown 用**——让 Claude Code、Cursor 或任何支持读文件的 LLM 指向 `knowledge_base/`。从 `INDEX.md` 进入，再用 `ROUTING.md`（问题 → 文件）和 `VARIABLE_INDEX.md`（变量 → domain）定位。
- **在 AI 平台上用**——直接用在线实例，或自部署发布包，见[快速开始](#快速开始)。
- **人工阅读**——每个 domain 目录都有 `spec.md`（变量）、`assumptions.md`（业务规则）和 `examples.md`（数据示例）。

## 质量与验证

知识库怎么构建、怎么检查，写在 [METHODOLOGY.md](../METHODOLOGY.md)：权威来源、构建流程、如何拿单条回答对照源 PDF 核查，以及发现并关闭的不符合项。

另有一轮字面级审计，把知识库与源 PDF 逐个 atom 对照。最终数字出自 [`archive/deep_verification/RETROSPECTIVE.md`](../archive/deep_verification/RETROSPECTIVE.md)：

| 指标 | 值 |
|------|----|
| PDF atom 数 | 12,487 |
| 知识库 atom 数 | 10,435 |
| 覆盖率（调整分母） | 99.02% |
| 判定为 HALLUCINATED 的 atom | 0 |
| 发现并修复的 Issue | 12 个（Issue 5–16） |
| 最终抽检的内容误判率 | 3.3%（2/60） |

逐批证据在 [`archive/deep_verification/evidence/checkpoints/`](../archive/deep_verification/evidence/checkpoints/)。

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
├── releases/v1.{0,1,2,3,4,5}/   # 各平台自包含发布包（最新: v1.5, 2026-12-10）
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

访问问答站 **[sdtm.bojiang.org](https://sdtm.bojiang.org)**，以任意语言提问，例如「AESER 与 AESEV 有何区别？」或 *"What is the difference between AESER and AESEV?"*。回答以同一语言给出，并列出所检索的知识库来源，可打开对应知识库文件核对。如需直接查阅知识库，请访问 **[sdtm.bojiangz.com](https://sdtm.bojiangz.com/)**。

### 使用在线实例（无需部署）

ChatGPT 自定义 GPT 定于 2026-12-11 退役、Gemini Gems 已由 skills 取代，原 GPT 与 Gem 实例已撤下。Gemini Notebook（原 NotebookLM）实例保留，基于 v1.4 部署包（知识库 2026-05-22 版），需登录 Google 账号。

| 平台 | 直达链接 |
|------|---------|
| **Gemini Notebook** | [打开 ↗](https://notebooklm.google.com/notebook/2cebc5cb-1466-4788-9474-bdf2d75d2060) |

> 其他部署方式无法通过公开链接使用——请用下方"方式 A"自行部署。

### 方式 A：自行部署存档的平台包（2026-06-15 冻结）

[`releases/v1.6/`](../releases/v1.6/)（2026-12-18 发布；部署方式沿用 v1.5 在 ChatGPT GPT 与 Gemini Gem 下线后的更新）提供 **4 种部署方式**（Claude Projects / ChatGPT Projects / Gemini Skills / Gemini Notebook）的部署包。每个子目录自成一体：指令 + 文件 + 三语教程（zh/en/ja）。四个均按知识库 `kb-2026.11.28` 重新生成，未随 `kb-2026.12.23` 重做。Claude Skills 包（`kb-2026.11.28`）保留在仓库中未发布：claude.ai 的 skill ZIP 上限为 200 个文件。早期 release（`releases/v1.{0,1,2,3,4,5}/`）作为不可变历史保留；zip 发布后可从 [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) 下载。Gemini 自 v1.4 起未做回归测试，请自行验证。

1. **克隆仓库**（或从 GitHub Releases 下载对应平台的 zip）
   ```bash
   git clone https://github.com/hakupao/sdtm-pedia.git
   cd sdtm-pedia/releases/v1.6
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
- [x] Phase 6.5 — 多平台 AI 部署 + Release v1.0 → v1.4（4 平台；v1.4 起 Gemini 转 MAINTAINED_NO_SANITY_TEST）；2026-12-10 v1.5 刷新（4 种部署方式，`releases/v1.5/`）
- [x] Deep Verification — PDF→KB 字面级 atom 逐条审计（已完成：P1–P7，覆盖率 99.02%，详见[质量与验证](#质量与验证)）
- [x] Phase 7 — RAG 问答 + 知识图谱服务：已拆到 [hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag)（见上文[生态](#生态)）
- [x] Tier B 内容补修 —— 174 节，随 `kb-2026.11.28` 发布（见 [TRACEABILITY §7](TRACEABILITY.md)）
- [x] 变量索引重新生成、13 行导航指针更正 —— 随 `kb-2026.12.23` 发布（见 [TRACEABILITY §8](TRACEABILITY.md)）
