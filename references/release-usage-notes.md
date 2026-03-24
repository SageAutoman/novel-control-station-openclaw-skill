# Release Usage Notes

## 适用对象

这个 skill 适合：
- 想用 OpenClaw 写中文长篇小说
- 不满足于“一次性写几章”，而是想维持完整项目控制
- 愿意使用项目真值文件来稳定人物、主线、关系、伏笔和风格

## 最简使用路径

### 开书

```bash
python3 scripts/init_novel_project.py <project_root> "<几句话的开书需求>"
```

### 准备继续写下一章

```bash
python3 scripts/continue_novel_once.py <project_root>
python3 scripts/generate_next_chapter_brief.py <project_root>
```

### 写完一章后回写

```bash
python3 scripts/writeback_stub.py <project_root> <chapter_label> <chapter_summary> <next_pressure>
```

## 设计原则

- 少量输入即可开书
- 默认一章一推进
- 强制状态回写
- 不使用无限循环 runner
- 不依赖 PowerShell 或 codex resume

## 不适合的用法

- 不适合短篇灵感片段
- 不适合“不要项目文件、只想直接生成几十章”
- 不适合无限自动续写
