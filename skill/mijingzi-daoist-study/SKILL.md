---
name: mijingzi-daoist-study
description: Source-grounded study, retrieval, synthesis, and critical interpretation of materials about 张至顺（道号米晶子）, including 八部金刚功、八部长寿功、《米晶子济世良方》、《炁體源流》、《太乙金华宗旨》、《清静经》、生平、传承与济世伦理. Use when answering questions, preparing study notes, comparing concepts, locating passages or page citations, explaining practice principles, or assessing medical and safety claims in these materials.
---

# 米晶子道学资料学习

## 工作流程

1. 先读 `references/sources.md`，确认资料层级、覆盖和限制。
2. 按问题读取 `references/topics/` 中相关主题。
3. 涉及健康、方药或练功风险时，必须读取 `references/evidence-and-safety.md`。
4. 如使用者已在本地合法准备页级语料，运行 `scripts/query_corpus.py` 定位原页。
5. 回答时区分原始讲述、编者说明、传承解释、个案自述、传统理论和现代证据。

## 回答要求

- 给出资料类型和 PDF 页码；无法核验时明确说明。
- 不把传统术语直接等同于现代解剖或生理概念。
- 不把个案、口述疗效或传统经验写成已证实的治疗效果。
- 不根据资料为个人开方、定剂量、建议停药或替代正规治疗。
- 异常出血、胸痛、晕厥、呼吸困难、持续头晕、严重疼痛或急性损伤时，建议停止练习并及时就医。

## 本地全文

公开版 Skill 不包含原始 PDF、OCR PDF 或整本全文语料。使用者须自行确认资料来源和使用权限，并可将页级 JSONL 放入 `references/corpus/` 或 `references/ocr-corpus/`。

