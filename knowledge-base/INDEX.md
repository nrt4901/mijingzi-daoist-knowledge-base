# 米晶子道学知识库

本知识库由用户提供的四份 PDF 整理而成，目标是支持检索、学习、辨析与来源回溯，而不是替代原书、师承指导或医疗诊疗。

## 使用顺序

1. 先读 [sources.md](sources.md)，确认资料覆盖范围与版本限制。
2. 按问题读取对应主题文件。
3. 重要结论必须回查本地 `corpus/*/pages.jsonl` 中的 PDF 页码原文。
4. 扫描书 OCR 文本可在本地放入 `ocr-corpus/*/pages.jsonl`，仅用于定位原页。
5. 使用 `scripts/query_corpus.py` 搜索关键词，例如：

   `python scripts/query_corpus.py "回光守中" --limit 10`

   `python scripts/query_corpus.py "处方" --corpus knowledge-base/ocr-corpus --limit 10`

公开仓库不包含原始 PDF、OCR PDF 或整本页级全文语料。使用者须自行确认资料来源和使用权限。

## 主题入口

- [practice.md](topics/practice.md)：八部金刚功、长寿功、练习原则与安全边界
- [medicine.md](topics/medicine.md)：《济世良方》、道医观念、方药资料使用边界
- [cultivation.md](topics/cultivation.md)：《炁體源流》《太乙金华宗旨》《清静经》及修学框架
- [person-and-ethics.md](topics/person-and-ethics.md)：张至顺生平、道风、济世伦理与传承
- [evidence-and-safety.md](evidence-and-safety.md)：证据分层、医疗与练功风险规则

## 回答规范

- 明确区分“资料记载”“编者/后人解释”“个案自述”“现代科学证据”。
- 不把经络、炁、元神、回光等传统术语直接等同于现代解剖或生理概念。
- 不把个案、口述疗效或传统经验写成已证实的治疗效果。
- 涉及药方、疾病、孕产、术后、出血、晕厥、胸痛、持续失眠等问题时，优先建议合格医疗专业人员评估。
- 引用格式：`[《张真人传世学习资料汇总（完整版）》，PDF p.页码]`。
