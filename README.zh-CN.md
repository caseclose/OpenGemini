<div align="center">

# OpenGemini

**独立跟踪公开披露，核查 Gemini 模型泄露传闻，通过可复现实验分析模型来源。**

[![Archive checks](https://github.com/caseclose/OpenGemini/actions/workflows/tests.yml/badge.svg)](https://github.com/caseclose/OpenGemini/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/github/license/caseclose/OpenGemini)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](#复核)
[![main 分支最近提交](https://img.shields.io/github/last-commit/caseclose/OpenGemini/main?color=0A66C2)](https://github.com/caseclose/OpenGemini/commits/main/)

[English](README.md)
·
[事件时间线](reports/incident.md)
·
[代码与权重索引](reports/resources.md)
·
[GGUF 核验报告](reports/gguf.md)
·
[提交线索](https://github.com/caseclose/OpenGemini/issues/new/choose)

</div>

> 本项目与 Google、Google DeepMind、Alphabet 及 [openGemini 时序数据库](https://github.com/openGemini/openGemini) 均无隶属或合作关系。我们只发布研究结论，不托管或征集泄露材料。
>
> [研究范围与免责声明](DISCLAIMER.md) · [更正与下架](TAKEDOWN.md) · [报告安全漏洞](SECURITY.md)

仓库默认使用英文。以下是截至 2027 年 1 月 1 日（UTC）对 Gemini 4 事件的核验摘要。

## 目录

- [当前结论](#当前结论)
- [核验摘要](#核验摘要)
- [公开文件](#公开文件)
- [复核](#复核)
- [档案目录](#档案目录)
- [提交线索](#提交线索)
- [许可](#许可)

## 当前结论

**已确认代码被复制，权重是否被取走仍未知。** [Google 公告](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)和 [Alphabet 8-K 第 1.05 项](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)披露，12 月 24 至 25 日，有人从独立云测试环境复制了 Gemini 4 Carbon 和 Hydrogen 部分版本的代码。两份披露均未说明具体组件或权重情况。目前尚未找到能验证来源的涉事代码或模型权重公开副本。

**12 月 30 日补充核验**　两份 GGUF 的上传提交相隔 114 秒。从文件开头到张量目录末尾，去掉模型名称和描述的值及其长度后，[剩余 611,171 字节完全一致](reports/gguf.md#byte-comparison)。两份文件很可能使用了同一套打包流程。我们没有比较张量数值。

## 核验摘要

| 问题 | 结论 | 依据 |
| --- | --- | --- |
| 代码是否被复制？ | **已确认**，涉及两个模型的部分版本。具体组件和构建编号未披露。 | [Google](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) · [Alphabet 8-K 第 1.05 项](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm) |
| 网传 4.23 TiB 截图能否证明已经发布？ | **目前没有可独立复核的公开发布证据。** 流传截图的数量信息互相不一致，且没有可靠保管链；这并不证明权重没有被取走。 | [传闻经过](reports/incident.md#the-multi-terabyte-claim) · [公开核查](reports/incident.md#public-verification-sweep) |
| 两份约 16 GB 的 GGUF 能否确认来自 Google？ | **来源未核实。** 两份文件的词表全部由编号占位符组成。 | [文件头对照](reports/gguf.md) · [JSON](data/inventory.json) |
| 目前能看到哪些源代码？ | Google 公开了客户端 SDK 和调用示例。二者都不能证明涉事模型代码已公开。 | [固定版本链接](reports/resources.md) |

## 公开文件

- 两份各约 16 GB 的 GGUF 都声明使用 `llama` 架构，长度为 2,048 的上下文和 25 个模型块。两份文件的词表全部由 `token_0` 至 `token_31999` 组成，228 个张量的名称、维度、类型和偏移完全相同。这些观察不足以确认文件来自 Google，也无法据此判断上传者的意图。
- 每个文件仅读取开头 611,264 字节。我们没有下载或运行张量数据，也无法据此判断两份文件的张量数值是否相同。网传 4.23 TiB 截图属于另一条未证实线索。
- 两个同名评测仓库没有列出权重。[资源索引](reports/resources.md)另列出官方 SDK、调用示例和用于对照的 Gemma 4 开放权重。Gemma 和 Gemini 是两个模型系列。

| 观察项 | Carbon 上传 | Hydrogen 上传 |
| --- | ---: | ---: |
| 文件长度 | 16,002,355,776 字节 | 16,002,355,776 字节 |
| 架构 / 上下文 / 块数 | `llama` / 2,048 / 25 | `llama` / 2,048 / 25 |
| 精确匹配的 `token_{index}` | 32,000 / 32,000 | 32,000 / 32,000 |
| 张量数量 | 228 | 228 |
| 托管方给出的 SHA-256 | `123dabb36b40…` | `680610fbfe8e…` |

## 复核

仅需 Python 3.9 及以上版本，无需密钥和 GPU。在仓库根目录运行以下命令。

```sh
git clone https://github.com/caseclose/OpenGemini.git
cd OpenGemini
python3 -m unittest discover -s tests
python3 tools/recheck.py --headers
```

`unittest` 在本地运行离线测试，`recheck.py --headers` 联网核对 [6 份文件清单](data/inventory.json)和 2 份 GGUF 文件头。

| 命令 | 是否联网 | 检查内容 |
| --- | --- | --- |
| `python3 -m unittest discover -s tests` | 离线 | 解析器样例、清单结构和本地 Markdown 链接 |
| `python3 tools/recheck.py` | 联网 | [`data/inventory.json`](data/inventory.json) 中 6 份固定版本的 Hugging Face 清单 |
| `python3 tools/recheck.py --headers` | 联网 | 上述清单，以及每份 GGUF 修订的 `0–611263` 字节 |
| `python3 tools/gguf.py path/to/file.gguf` | 离线 | 一份本地小端 GGUF v3 文件的元数据摘要 |

```mermaid
flowchart LR
  inventory[固定清单] --> manifests[核对文件清单]
  manifests --> headers{是否读取文件头}
  headers -->|否| report[输出结果]
  headers -->|是| prefix[读取 611264 字节]
  prefix --> parse[解析 GGUF v3 文件头]
  parse --> compare[比对摘要与张量布局]
```

本地检查可运行 `python3 tools/gguf.py path/to/file.gguf`。该工具只打印元数据摘要，不能证明作者身份，也不能认定文件安全。解析器仅支持有限的小端 GGUF v3 子集；过大的文件头、嵌套数组和不受支持的格式可能导致失败。

## 档案目录

| 路径 | 内容 |
| --- | --- |
| [`reports/incident.md`](reports/incident.md) | 时间线、披露未回答的问题，以及多 TB 传闻 |
| [`reports/resources.md`](reports/resources.md) | 固定版本的 SDK、示例和 Gemma 对照链接 |
| [`reports/gguf.md`](reports/gguf.md) | 两份 16 GB 上传文件的文件头对照 |
| [`data/inventory.json`](data/inventory.json) | 固定修订、文件名、大小和可用摘要 |
| [`tools/recheck.py`](tools/recheck.py) | 按清单做在线核对 |
| [`tools/gguf.py`](tools/gguf.py) | 本地 GGUF v3 文件头摘要 |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | 证据分级和审阅规则 |

清单中还收录了两份官方 **Gemma** 检查点，仅用于对照。

## 提交线索

请先阅读[投稿规则](CONTRIBUTING.md)，再通过[公开表单](https://github.com/caseclose/OpenGemini/issues/new/choose)提交可公开引用的来源、日期和具体主张。请勿在 Issue 或 PR 中附上疑似泄露材料、获取方法或敏感信息。涉及权利或隐私的问题请走[更正与下架流程](TAKEDOWN.md)。

## 许可

原创内容和代码采用 [MIT 许可](LICENSE)，外部材料遵循各自的许可条款。
