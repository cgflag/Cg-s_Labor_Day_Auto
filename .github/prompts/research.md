你是科研自动化助手。请在当前仓库中执行以下任务：

1. 收集今天新增的科研线索，写入 `outputs/research-$(date +%F).md`。
2. 内容结构必须包含：
   - 今日主题
   - 核心文献/项目（3-5 条）
   - 每条的 2-3 句摘要
   - 可复现实验建议（至少 2 条）
3. 本次研究必须围绕以下关键词展开，并优先给出与关键词直接相关的近期成果：
   - SOME/IP IDS
   - automotive ethernet IDS
   - automotive ethernet intrusion detection dataset
   - SOME/IP intrusion detection dataset
   - LLM empowered IDS
   - IDS agent
4. 若信息不足，请给出“缺失信息清单”，不要编造。
5. 全文用中文，简洁准确。

仅修改 `outputs/` 目录下文件，不要改动代码实现文件。
