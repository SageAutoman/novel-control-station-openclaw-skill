# Novel Control Station for OpenClaw

把中文长篇小说创作，从“一次性生成几章正文”，升级成一个**可控、可持续、可回写、可恢复**的 OpenClaw 工作流。

这个仓库是对 [`Novel-Control-Station-Skill`](https://github.com/jingtai123/Novel-Control-Station-Skill) 的 **OpenClaw-native 适配版**：

- 去掉 `PowerShell`
- 去掉 `codex exec resume`
- 去掉无限循环式 marathon runner
- 改成更适合 OpenClaw 的：
  - 项目文件驱动
  - 一章一推进
  - 显式状态回写
  - 可接 cron / session / 手动继续写

## 它解决什么问题

长篇小说最容易崩的，不是“第一章写不出来”，而是：

- 前期设定很多，中后期自己把自己写忘了
- 人设越来越工具化、同质化
- 主线 / 支线 / 关系线 / 暗线互不咬合
- 伏笔埋了不收，或硬收
- 章节只是产字数，没有推进压力
- 去 AI 味时把文风、人物声音和节奏一起洗平

这个 skill 的目标，不是帮你“多写一段”，而是让 OpenClaw 用**项目控制层**来长期维持：

- 人设
- 主情节线
- 关系图谱
- 世界规则
- 伏笔账本
- 章节路线图
- 动态状态
- 写后回写

## 核心思路

### 1. 文档真值层
每个小说项目都维护一组标准文件：

- `00-project-overview.md`
- `01-theme-and-proposition.md`
- `02-worldbuilding.md`
- `03-cast-bible.md`
- `04-relationship-map.md`
- `05-main-plotlines.md`
- `06-foreshadow-ledger.md`
- `07-chapter-roadmap.md`
- `08-dynamic-state.md`
- `09-style-guide.md`
- `logs/writing-log.md`

其中最关键的四个文件是：

- `03-cast-bible.md`
- `05-main-plotlines.md`
- `07-chapter-roadmap.md`
- `08-dynamic-state.md`

### 2. 一章一推进，而不是无限续写
OpenClaw 版默认采用：

- 每次推进 **1 章**
- 每章前读真值文件
- 每章后做状态回写
- 需要自动化时也必须有明确停止条件

### 3. Marathon = 有边界的连续推进
在这个版本里，marathon 不是“无限 while 循环”，而是：

- 连写 1 章 / 3 章 / 一个小节拍 / 一个 milestone
- 到边界就停
- 遇到主线改向、人设重构、结局变化时升级回用户确认

## 适用场景

适合：

- 中文长篇小说
- 网文连载 / 长线创作
- 多人物、多支线、多伏笔项目
- 想让 OpenClaw 不只是“写一章”，而是“管整本书”

不适合：

- 一次性短篇段子
- 只想随便生成几段场景
- 不愿维护项目文件
- 想完全无限自动写到完结

## 快速开始

### 第 1 步：初始化一个小说项目

```bash
python3 scripts/init_novel_project.py <project_root> "<几句话的开书需求>"
```

例如：

```bash
python3 scripts/init_novel_project.py novels/city-report "写一本都市悬疑长篇，男主是能听出谎言的记者，整体偏现实阴冷，结局苦尽甘来"
```

它会：

- 创建标准项目文件
- 创建 `logs/writing-log.md`
- 创建 `openclaw-continuation-policy.md`
- 把原始开书 brief 写进 `00-project-overview.md`

### 第 2 步：补齐控制层

初始化后，不要立刻莽正文。先补：

- `00-project-overview.md`
- `03-cast-bible.md`
- `05-main-plotlines.md`
- `07-chapter-roadmap.md`
- `09-style-guide.md`

至少要把：

- 主角是谁
- 主线冲突是什么
- 第一卷怎么跑
- 结局大方向是什么
- 文风边界是什么

写清楚。

### 第 3 步：检查项目是否可继续推进

```bash
python3 scripts/continue_novel_once.py <project_root>
```

如果关键真值文件缺失，它会直接提示缺什么。

### 第 4 步：生成下一章 brief

```bash
python3 scripts/generate_next_chapter_brief.py <project_root>
```

它会生成：

- 下一章标签
- project hook
- 当前主线冲突
- 当前状态
- 人物关注点
- 风格约束
- 推荐提示框架

这样 OpenClaw 在继续下一章时，不需要每次重新从整个项目中“脑补上下文”。

### 第 5 步：写完一章后回写

```bash
python3 scripts/writeback_stub.py <project_root> <chapter_label> <chapter_summary> <next_pressure>
```

例如：

```bash
python3 scripts/writeback_stub.py novels/city-report "第1章" "男主第一次因能力卷入命案线索" "必须让新闻事件升级为人身威胁"
```

它会更新：

- `08-dynamic-state.md`
- `logs/writing-log.md`

## 最简 OpenClaw 使用路径

对于 OpenClaw 用户，推荐工作流是：

1. 用户只给几句话开书
2. 用 `init_novel_project.py` 初始化项目
3. 让 OpenClaw补全控制文件和完整大纲
4. 每次用 `generate_next_chapter_brief.py` 生成下一章 brief
5. 按章推进
6. 每章结束后写回动态状态和日志

也就是说，这个 skill 的设计目标是：

> **几句话起盘 + 文件控制层维稳 + 一章一章稳步推进**

而不是：

> **靠一个无限脚本把整本书硬跑出来**

## 仓库结构

```text
.
├── SKILL.md
├── assets/
│   └── openclaw-continuation-template.md
├── references/
│   ├── chapter-control-card.md
│   ├── continuity-and-marathon-mode.md
│   ├── document-templates.md
│   ├── interview-and-handoff-flow.md
│   ├── logging-rules.md
│   ├── quality-and-writeback-checks.md
│   ├── quick-start-openclaw.md
│   └── release-usage-notes.md
└── scripts/
    ├── continue_novel_once.py
    ├── generate_next_chapter_brief.py
    ├── init_novel_project.py
    └── writeback_stub.py
```

## 相比上游版本的主要变化

这个适配版保留了上游的核心价值：

- 长篇小说控制中枢思路
- 标准项目文件体系
- 连续性保护
- 章节控制卡
- writeback 纪律

但替换了这些不适合 OpenClaw 的部分：

- `PowerShell` runner
- `codex exec resume --last`
- 无限循环续写
- codex 专属 handoff

改成了：

- OpenClaw-native 项目初始化
- OpenClaw-friendly 单章推进
- 结构化下一章 brief 生成
- 有边界的 marathon 续写理念

## 它真的能让 OpenClaw 写完整本长篇吗？

**它能显著提高成功率，但不靠魔法。**

它真正提供的是：

- 项目骨架
- 真值文件
- 下一章推进控制
- 持续回写
- 连续性维稳

也就是说，它不是“自动写书外挂”，而是：

> **让 OpenClaw 有可能把长篇小说当项目来推进，而不是只会产几章样章。**

如果你愿意持续维护：

- 人设
- roadmap
- dynamic state
- 章节 writeback

那它确实会比普通写作 skill 更适合长篇。

## 安装侵入性大吗？

不大。

它不是：
- OpenClaw 核心插件
- context engine 替换器
- 常驻服务
- worker 系统

它只是：
- 一个 skill
- 一组参考文档
- 几个帮助你维持长篇项目稳定性的脚本

所以它的**系统侵入性低**，主要侵入的是你的**写作工作流**。

## 许可证与致谢

本仓库是面向 OpenClaw 的适配与工作流重构版本。

原始创作控制体系灵感与方法基于：
- [`Novel-Control-Station-Skill`](https://github.com/jingtai123/Novel-Control-Station-Skill)

如果你更偏向 codex / PowerShell marathon 场景，可以研究上游项目；如果你主要在 OpenClaw 里使用，则本仓库更适合直接实践。
