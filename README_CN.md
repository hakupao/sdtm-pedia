<a id="top"></a>

<div align="center">
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/banner-zh-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/banner-zh-light.svg">
    <img alt="sdtm-pedia — 面向 CDISC SDTM 标准的多语言知识库与可溯源问答" src="docs/assets/brand/banner-zh-light.svg" width="100%">
  </picture>
</p>

[![知识库站](https://img.shields.io/badge/site-sdtm.bojiangz.com-4f46e5?style=flat-square)](https://sdtm.bojiangz.com/zh/)
[![问答站](https://img.shields.io/badge/Q%26A-sdtm.bojiang.org-0891b2?style=flat-square)](https://sdtm.bojiang.org)
[![SDTMIG v3.4](https://img.shields.io/badge/SDTM_IG-v3.4-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtmig)
[![SDTM v2.0](https://img.shields.io/badge/SDTM-v2.0-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtm)
[![知识库版本](https://img.shields.io/badge/KB-kb--2026.11.28-0f172a?style=flat-square)](https://github.com/hakupao/sdtm-pedia/releases/tag/kb-2026.11.28)
[![站点: Astro](https://img.shields.io/badge/built_with-Astro_6-0f172a?style=flat-square)](web/)
[![关联仓库: sdtm-rag](https://img.shields.io/badge/related-sdtm--rag-0891b2?style=flat-square)](https://github.com/hakupao/sdtm-rag)
[![许可证: CC BY 4.0](https://img.shields.io/badge/license-CC_BY_4.0-475569?style=flat-square)](LICENSE)

[English](README.md) · **中文**

</div>

SDTM Pedia 将以英文长篇 PDF 与规格表形式发布的 CDISC SDTM 标准，整理为结构化、可导航的 Markdown 知识库：涵盖 63 个域、完整的受控术语、SDTM 模型及实施指南各章，每个文件均可追溯至 CDISC 官方原文。它是可溯源问答服务 [sdtm-rag](https://github.com/hakupao/sdtm-rag) 的语料来源，也可直接阅读，或以普通文件的形式交给任意 AI 工具使用。

## 解决的问题

SDTMIG v3.4 与 SDTM v2.0 模型合计 535 页 PDF，CDISC 受控术语另含 1,005 个码表、37,939 个术语。日常的问题——某个变量属于哪个域、是否必填、适用哪个码表——通常需要在多份 PDF 与表格之间交叉查阅；对非英语母语的使用者而言，查阅成本更高。

## 亮点

| 亮点 | 说明 |
|---|---|
| **完整覆盖** | SDTMIG v3.4 全部 63 个域，每个域含 `spec.md`（变量）、`assumptions.md`（业务规则）与 `examples.md`（数据示例）；共 1,917 条变量记录、1,523 个不重复变量名。 |
| **完整受控术语** | 1,005 个码表、37,939 个术语，分布于 91 个文件，可按码表编码及引用该码表的变量检索。 |
| **对照原文核验** | 独立的原子级审计将 12,487 个 PDF 原子与知识库逐一对账：覆盖率 99.02%（分母已剔除有意不纳入的内容），判定为幻觉的原子为 0；另有 437 个在 PDF 中未定位到的知识库原子尚未逐条裁定。详见 [METHODOLOGY.md](METHODOLOGY.md)。 |
| **纯文件，零基础设施** | 293 个 Markdown 内容文件，另有 3 个导航索引（`INDEX.md`、`ROUTING.md`、`VARIABLE_INDEX.md`）。无需向量数据库或嵌入流水线。 |
| **版本化发布** | 内容变更以 `kb-YYYY.MM.DD` 打标签（当前为 `kb-2026.11.28`）；sdtm-rag 的每次部署都钉在某个标签上。 |
| **多语言访问** | 知识库站提供中文、英文、日文三种界面；问答站接受任意语言提问，以同一语言作答，并标注所引用的文件。 |

<sub>数字取自仓库本身：<code>find knowledge_base -name '*.md'</code>（296 = 293 + 3 个索引；293 = 63 个域 × 3 个文件、<code>DI</code> 研究参考数据集的 assumptions 文件、91 个术语文件、6 个模型文件与 6 个章节文件）、<code>knowledge_base/terminology/</code> 下的码表标题与术语行、<code>knowledge_base/VARIABLE_INDEX.md</code> 文件头。审计数据见 <a href="archive/deep_verification/RETROSPECTIVE.md">archive/deep_verification/RETROSPECTIVE.md</a>。</sub>

## 在线体验

| 站点 | 内容 |
|---|---|
| **知识库站** — [sdtm.bojiangz.com](https://sdtm.bojiangz.com/zh/) | 项目概览、按观察类浏览的 63 个域、构建方法、评测结果与文档。 |
| **问答站** — [sdtm.bojiang.org](https://sdtm.bojiang.org) | 支持任意语言提问；每日 10 次免费提问，亦可使用自有 API key。 |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-site-zh-dark.png">
    <img alt="知识库站 sdtm.bojiangz.com：项目概览与一则附出处的示例回答" src="docs/assets/screenshots/kb-site-zh-light.png" width="100%">
  </picture>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-domains-zh-dark.png">
        <img alt="知识库站上的 63 个域，可按观察类筛选" src="docs/assets/screenshots/kb-domains-zh-light.png" width="100%">
      </picture>
      <p align="center"><sub>63 个域，可按观察类筛选</sub></p>
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/qa-site-zh-dark.png">
        <img alt="问答站 sdtm.bojiang.org：任意语言提问，回答附出处" src="docs/assets/screenshots/qa-site-zh-light.png" width="100%">
      </picture>
      <p align="center"><sub>基于本知识库的可溯源问答</sub></p>
    </td>
  </tr>
</table>

问答站的回答由大模型生成，请以 CDISC 原文为准。

## 架构

```mermaid
flowchart LR
    subgraph S["CDISC 源文件（不随仓库分发）"]
        A["SDTMIG v3.4 PDF<br/>461 页"]
        B["SDTM v2.0 PDF<br/>74 页"]
        C["SDTMIG v3.4 xlsx<br/>1,917 个变量"]
        D["受控术语 xlsx<br/>1,005 个码表"]
    end
    subgraph P["构建流程"]
        E["Python 脚本<br/>生成与校验"]
        F["AI 辅助抽取<br/>假设与示例"]
    end
    subgraph K["knowledge_base/（293 个文件 + 3 个索引）"]
        G["domains/ 63"]
        H["terminology/ 91"]
        I["model/ 6 · chapters/ 6"]
    end
    A --> F
    B --> F
    C --> E
    D --> E
    E --> K
    F --> K
    V["原子级审计<br/>覆盖率 99.02%"] -. "核验" .-> K
    K --> W["知识库站<br/>sdtm.bojiangz.com"]
    K -- "以 kb-* 标签作为 git 子模块" --> R["sdtm-rag<br/>sdtm.bojiang.org"]
    K --> L["任意 AI 工具<br/>Claude Code、Cursor 等"]
```

## 快速开始

**直接提问，无需部署。** 打开 [sdtm.bojiang.org](https://sdtm.bojiang.org)，以任意语言提问，例如「AE 域中 AESER 与 AESEV 的区别是什么？」。回答以同一语言给出，并附所引用的知识库文件。

**交给 AI 工具使用。** 克隆仓库，让 Claude Code、Cursor 或任意可读文件的模型读取 `knowledge_base/`：

```bash
git clone https://github.com/hakupao/sdtm-pedia.git
cd sdtm-pedia/knowledge_base
# 从 INDEX.md 开始，再看 ROUTING.md（问题 → 文件）与 VARIABLE_INDEX.md（变量 → 域）。
```

**自行阅读。** 每个域目录（例如 [`knowledge_base/domains/AE/`](knowledge_base/domains/AE/)）都包含 `spec.md`、`assumptions.md` 与 `examples.md`。

面向 Claude Projects、ChatGPT GPTs、Gemini Gems 与 NotebookLM 的已存档发布包（[`releases/v1.4/`](releases/v1.4/)，2026-05-22 发布；该平台线于 2026-06-15 冻结）及其在线实例，见 [docs/REFERENCE_CN.md](docs/REFERENCE_CN.md#快速开始)。

## 相关项目

| 仓库 | 角色 |
|---|---|
| **sdtm-pedia**（本仓库） | 知识库本体：内容、核验与知识库站。 |
| **[sdtm-rag](https://github.com/hakupao/sdtm-rag)** | 问答服务：混合检索、知识图谱与附出处的回答，基于本知识库构建（以 git 子模块引用）。 |

SDTM 内容的修正先在本仓库完成，并以 `kb-*` 标签发布；sdtm-rag 随后将子模块更新到该标签。内容问题请提交至[本仓库 issues](https://github.com/hakupao/sdtm-pedia/issues)，检索或回答问题请提交至 [sdtm-rag issues](https://github.com/hakupao/sdtm-rag/issues)。

## 文档

| 文档 | 内容 |
|---|---|
| [METHODOLOGY.md](METHODOLOGY.md) | 数据来源、构建流程、可追溯性，以及如何对照 PDF 原文核验回答。 |
| [docs/REFERENCE_CN.md](docs/REFERENCE_CN.md) | 两仓同步方式、使用方式、核验数据、仓库结构、域清单、已存档的平台部署、源文件、路线图。 |
| [docs/TRACEABILITY.md](docs/TRACEABILITY.md) | 知识库内容的变更溯源。 |
| [DISCLAIMER.md](DISCLAIMER.md) | 与 CDISC 的关系及使用限制。 |
| [GitHub Releases](https://github.com/hakupao/sdtm-pedia/releases) · [Tags](https://github.com/hakupao/sdtm-pedia/tags) | 已存档的平台发布包（v1.0、v1.1、v1.4）；知识库版本以 `kb-*` 标签发布。 |

## 作者与许可证

**Bojiang Zhang** — Clinical Data Engineer, Oncology · [bojiang.org](https://bojiang.org) · GitHub [@hakupao](https://github.com/hakupao)

本作品采用 [知识共享署名 4.0 国际许可协议（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/)（[LICENSE](LICENSE)）。该许可仅适用于原创的结构化与排版工作；标准定义本身的知识产权仍归 CDISC 所有。

构建过程使用 AI（Claude）辅助抽取与校验，并按 [METHODOLOGY.md](METHODOLOGY.md) 所述对照原文核验。

内容源自 [CDISC](https://www.cdisc.org/) 发布的标准。CDISC 是 Clinical Data Interchange Standards Consortium 的注册商标。本项目为独立的个人开源项目，与 CDISC **无任何隶属、认可或赞助关系**。仓库不包含 CDISC 原始文件；用于监管申报时，请始终以 CDISC 官方出版物为准。详见 [DISCLAIMER.md](DISCLAIMER.md)。

<p align="right"><a href="#top">回到顶部 ↑</a></p>
