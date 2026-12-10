<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/banner-zh-dark.svg">
  <img src="docs/assets/brand/banner-zh-light.svg" width="100%" alt="sdtm-pedia：面向 CDISC SDTM 标准的多语言知识库与可溯源问答">
</picture>

<br>

[![知识库站](https://img.shields.io/badge/Knowledge_base-sdtm.bojiangz.com-4f46e5?style=flat-square)](https://sdtm.bojiangz.com/zh/)
[![问答站](https://img.shields.io/badge/Q%26A_site-sdtm.bojiang.org-0891b2?style=flat-square)](https://sdtm.bojiang.org)
[![知识库版本](https://img.shields.io/badge/KB-kb--2026.11.28-0f172a?style=flat-square)](https://github.com/hakupao/sdtm-pedia/tree/kb-2026.11.28)
[![SDTMIG v3.4](https://img.shields.io/badge/SDTM_IG-v3.4-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtmig)
[![SDTM v2.0](https://img.shields.io/badge/SDTM-v2.0-0f172a?style=flat-square)](https://www.cdisc.org/standards/foundational/sdtm)
[![技术栈](https://img.shields.io/badge/Stack-Markdown_%C2%B7_Astro_6-0f172a?style=flat-square&logo=astro&logoColor=white)](web/)
[![界面语言](https://img.shields.io/badge/UI-%E4%B8%AD%E6%96%87_%7C_English_%7C_%E6%97%A5%E6%9C%AC%E8%AA%9E-0f172a?style=flat-square)](https://sdtm.bojiangz.com/zh/)
[![许可证: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-475569?style=flat-square)](LICENSE)

**[浏览知识库](https://sdtm.bojiangz.com/zh/)** · **[在线问答](https://sdtm.bojiang.org)** · [构建方法](METHODOLOGY.md) · [English](README.md)

</div>

---

## 概述

**SDTM Pedia** 将以英文长篇 PDF 与规格表形式发布的 CDISC SDTM（Study Data Tabulation Model，研究数据制表模型）标准，整理为结构化、可导航的 Markdown 知识库：涵盖 63 个域、完整的受控术语、SDTM 模型及实施指南各章，每个文件均可追溯至 CDISC 官方原文。

知识库可直接阅读，可作为普通文件交给任意 AI 工具使用，也可在知识库站按观察类检索 63 个域，并跳转至 GitHub 查看对应文件。它同时是可溯源问答服务 [sdtm-rag](https://github.com/hakupao/sdtm-rag) 的语料：sdtm-rag 以提问所用的语言作答，并列出所检索的知识库来源，可打开对应知识库文件核对。内容变更以 `kb-YYYY.MM.DD` 标签发布（当前为 `kb-2026.11.28`），sdtm-rag 的每次部署都固定在其中一个标签上。

## 解决的问题

SDTMIG v3.4 与 SDTM v2.0 模型合计 535 页 PDF，CDISC 受控术语另含 1,005 个码表、37,939 个术语。日常的问题——某个变量属于哪个域、是否必填、适用哪个码表——通常需要在多份 PDF 与表格之间交叉查阅；对非英语母语的使用者而言，查阅成本更高。

SDTM Pedia 把标准整理成一套结构统一的文件：每个问题都能落到具体文件上查到答案，并可对照原文核实。

## 亮点

| | 数据 | 说明 |
|---|---|---|
| **覆盖范围** | **63** 个域 · **1,917** 条变量定义（按域计；去重后 **1,523** 个） · **1,005** 个码表 · **37,939** 个术语 | SDTMIG v3.4 全部域，每个域含 `spec.md`（变量）、`assumptions.md`（业务规则）与 `examples.md`（数据示例），另含完整的 CDISC 受控术语 |
| **对照原文核验** | **12,487** 个 PDF 原子的原子级覆盖率 **99.02%** · 判定为凭空生成（HALLUCINATED）的原子为 **0** | 独立审计（2026-05）将知识库与 PDF 逐个原子对账；分母已剔除有意不纳入的内容，另有 437 个在 PDF 中未定位到的知识库原子尚未逐条裁定（见 [METHODOLOGY.md](METHODOLOGY.md)） |
| **纯文件** | **293** 个 Markdown 内容文件 + **3** 个导航索引 | `INDEX.md`、`ROUTING.md`（问题 → 文件）与 `VARIABLE_INDEX.md`（变量 → 域）；无需向量数据库或嵌入流水线 |
| **版本化发布** | `kb-YYYY.MM.DD` 标签（当前为 `kb-2026.11.28`） | 内容修正先在本仓库完成；sdtm-rag 随后将子模块更新到新标签，每次部署都对应一个明确的知识库版本 |
| **多语言** | 站点提供中文、英文、日文界面；提问语言不限 | 知识库站跟随浏览器语言；问答站以提问所用的语言作答 |

以上数据于 2026-12-10 对照仓库核对：`find knowledge_base -name '*.md'` 得 296 = 293 个内容文件 + 3 个索引（63 个域 × 3 个文件、`DI` 研究参考数据集的 assumptions 文件、91 个术语文件、6 个模型文件与 6 个章节文件）；`knowledge_base/terminology/` 下的码表标题与术语行；`knowledge_base/VARIABLE_INDEX.md` 文件头。审计数据见 [archive/deep_verification/RETROSPECTIVE.md](archive/deep_verification/RETROSPECTIVE.md)。

## 在线体验

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-site-zh-dark.png">
  <img src="docs/assets/screenshots/kb-site-zh-light.png" width="100%" alt="知识库站 sdtm.bojiangz.com：项目概览与一则示例回答及其所检索的知识库来源">
</picture>

- **知识库站：[sdtm.bojiangz.com](https://sdtm.bojiangz.com/zh/)**，包含项目概览、按观察类浏览的 63 个域、构建方法、评测结果与文档。
- **问答站：[sdtm.bojiang.org](https://sdtm.bojiang.org)**，提问语言不限；每日 10 次免费提问，亦可使用自有 API key。

<table>
  <tr>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/kb-domains-zh-dark.png">
        <img src="docs/assets/screenshots/kb-domains-zh-light.png" width="100%" alt="知识库站上的 63 个域，可按观察类筛选">
      </picture>
      <p align="center"><sub>63 个域，可按观察类筛选</sub></p>
    </td>
    <td width="50%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="docs/assets/screenshots/qa-site-zh-dark.png">
        <img src="docs/assets/screenshots/qa-site-zh-light.png" width="100%" alt="问答站 sdtm.bojiang.org：任意语言提问，回答列出所检索的知识库来源">
      </picture>
      <p align="center"><sub>基于本知识库的可溯源问答</sub></p>
    </td>
  </tr>
</table>

问答站的回答由模型生成，可能有误，请以 CDISC 发布的原文为准。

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

**直接提问，无需部署。** 打开 [sdtm.bojiang.org](https://sdtm.bojiang.org)，以任意语言提问，例如「AE 域中 AESER 与 AESEV 的区别是什么？」。回答以同一语言给出，并列出所检索的知识库来源，可打开对应知识库文件核对。

**交给 AI 工具使用。** 克隆仓库，让 Claude Code、Cursor 或任意可读文件的模型读取 `knowledge_base/`：

```bash
git clone https://github.com/hakupao/sdtm-pedia.git
cd sdtm-pedia/knowledge_base
# 从 INDEX.md 开始，再看 ROUTING.md（问题 → 文件）与 VARIABLE_INDEX.md（变量 → 域）。
```

**自行阅读。** 每个域目录（例如 [`knowledge_base/domains/AE/`](knowledge_base/domains/AE/)）都包含 `spec.md`、`assumptions.md` 与 `examples.md`。

面向 Claude Projects、Claude Skills、ChatGPT Projects、Gemini Skills 与 Gemini Notebook 的部署包（[`releases/v1.5/`](releases/v1.5/)，ChatGPT GPT 与 Gemini Gem 下线后于 2026-12-10 更新），见 [docs/REFERENCE_CN.md](docs/REFERENCE_CN.md#快速开始)。

## 相关项目

| 仓库 | 定位 | 站点 |
|---|---|---|
| **hakupao/sdtm-pedia**（本仓库） | 知识库：将 SDTM 与 SDTMIG 转换为结构化 Markdown，并与原始文档核对 | [sdtm.bojiangz.com](https://sdtm.bojiangz.com/zh/) |
| **[hakupao/sdtm-rag](https://github.com/hakupao/sdtm-rag)** | 基于本知识库的问答服务（以 git 子模块引用本仓库） | [sdtm.bojiang.org](https://sdtm.bojiang.org) |

知识库内容方面的问题请提交到 [sdtm-pedia issues](https://github.com/hakupao/sdtm-pedia/issues)；检索、排序或回答生成方面的问题请提交到 [sdtm-rag issues](https://github.com/hakupao/sdtm-rag/issues)。

## 文档

- [构建方法](METHODOLOGY.md)（英文）：数据来源、构建流程、可追溯性，以及如何对照 PDF 原文核验回答
- [参考资料](docs/REFERENCE_CN.md)：两仓同步方式、使用方式、核验数据、仓库结构、域清单、已存档的平台部署、源文件、路线图
- [免责声明](DISCLAIMER.md)（英文）：与 CDISC 的关系及使用限制
- [Releases](https://github.com/hakupao/sdtm-pedia/releases) 与 [标签](https://github.com/hakupao/sdtm-pedia/tags)：已存档的平台发布包（v1.0、v1.1、v1.4）与知识库版本（`kb-*`）

## 作者与许可证

作者：**Bojiang Zhang**，Clinical Data Engineer, Oncology · [bojiang.org](https://bojiang.org) · [GitHub @hakupao](https://github.com/hakupao)

内容以 [知识共享署名 4.0 国际许可协议（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/) 发布（[LICENSE](LICENSE)）。该许可仅适用于原创的结构化与排版工作；标准定义本身的知识产权仍归 CDISC 所有。构建过程使用 AI（Claude）辅助抽取与校验，并按 [METHODOLOGY.md](METHODOLOGY.md) 所述对照原文核验。

内容源自 [CDISC](https://www.cdisc.org/) 发布的标准；CDISC 是 Clinical Data Interchange Standards Consortium 的注册商标。本项目为个人开源项目，与 CDISC 无隶属、赞助或背书关系。仓库不包含 CDISC 原始文件；用于监管申报时，请始终以 CDISC 官方出版物为准（见 [DISCLAIMER.md](DISCLAIMER.md)）。

<div align="right"><a href="#top">返回顶部 ↑</a></div>
