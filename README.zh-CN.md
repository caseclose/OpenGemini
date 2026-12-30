# OpenGemini

[English](README.md) · [事件时间线](reports/incident.md) · [代码与权重索引](reports/resources.md) · [GGUF 核验报告](reports/gguf.md) · [提交线索](https://github.com/caseclose/OpenGemini/issues/new/choose)

独立整理 Gemini 模型泄露事件、代码线索和权重传闻。默认使用英文，以下是截至 2026 年 12 月 30 日（UTC）的核验摘要。

**已确认代码被复制，权重是否被取走仍未知。** [Google 公告](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)和 [Alphabet 8-K 第 1.05 项](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)披露，12 月 24 至 25 日，有人从独立云测试环境复制了 Gemini 4 Carbon 和 Hydrogen 部分版本的代码。两份披露均未说明具体组件或权重情况。目前尚未找到能验证来源的涉事代码或模型权重公开副本。

## 公开文件核验

- 两份各约 16 GB 的 GGUF 都声明使用 `llama` 架构，长度为 2,048 的上下文和 25 个模型块。两份文件的词表全部由 `token_0` 至 `token_31999` 组成，228 个张量的名称、维度、类型和偏移完全相同。我们判断两份文件很可能是人为构造的样本。
- 每个文件仅读取开头 611,264 字节。我们没有下载或运行张量数据，也无法据此判断两份文件的张量数值是否相同。网传 4.23 TiB 截图属于另一条未证实线索。
- 两个同名评测仓库没有列出权重。[资源索引](reports/resources.md)另列出官方 SDK、社区整理的系统提示词，以及用于对照的 Gemma 4 开放权重。Gemma 和 Gemini 是两个模型系列。

## 复核

仅需 Python 3.9 及以上版本，无需密钥和 GPU。在仓库根目录运行以下命令。

```sh
python3 -m unittest discover -s tests
python3 tools/recheck.py --headers
```

第一条命令运行离线测试，第二条联网核对 [6 份文件清单](data/inventory.json)和 2 份 GGUF 文件头。原创建档内容和代码采用 [MIT 许可](LICENSE)，外部材料遵循各自的许可条款。
