# 米晶子道学知识库

围绕张至顺道长（道号米晶子）相关资料建立的来源导向型学习知识库，覆盖：

- 八部金刚功、八部长寿功及练习安全边界
- 《米晶子济世良方》及传统医学资料的审慎使用
- 《炁體源流》《太乙金华宗旨》《清静经》等修学材料
- 生平、传承、济世伦理与资料来源辨析

本仓库的目标是支持检索、学习、辨析和来源回溯，不替代原书、师承指导或医疗诊疗。

## 内容入口

- [知识库索引](knowledge-base/INDEX.md)
- [来源与覆盖情况](knowledge-base/sources.md)
- [证据与安全规则](knowledge-base/evidence-and-safety.md)
- [主题提炼](knowledge-base/topics)
- [Codex Skill](skill/mijingzi-daoist-study/SKILL.md)

## 使用方式

公开仓库不包含原始 PDF、OCR PDF、整本 OCR 文本或页级全文语料。请在确认拥有合法使用权限后，在本地自行准备资料并运行：

```powershell
python -m pip install -r requirements.txt
python scripts/extract_pdfs.py "资料.pdf" --output knowledge-base/corpus
python scripts/query_corpus.py "关键词" --corpus knowledge-base/corpus --limit 10
```

OCR 文本只适合定位原页。药名、剂量、穴位、动作细节和精确引文必须回看清晰原页并人工核验。

将 `skill/mijingzi-daoist-study` 复制到个人 Codex Skills 目录后，可作为来源导向型学习 Skill 使用。公开版 Skill 不附带原书全文。

## 医疗与练习声明

本仓库记录传统资料中的说法，不代表现代医学证据或医疗建议。不得依据本知识库自行开方、调整剂量、停药或替代正规治疗。出现异常出血、胸痛、晕厥、呼吸困难、持续头晕、严重疼痛或急性损伤时，应停止练习并及时就医。

## 版权边界

本仓库仅公开原创整理、主题提炼和工具脚本。原始资料及其文字、图像的权利归相应权利人所有。引用和学习相关资料时，请遵守所在地法律并使用合法来源。
