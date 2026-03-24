#!/usr/bin/env python3
from pathlib import Path
import sys
import json
from datetime import datetime

STANDARD_FILES = {
    '00-project-overview.md': '# 项目总览\n\n- 书名（暂定）：\n- 一句话卖点：\n- 题材：\n- 目标读者：\n- 规模：\n- 结局方向：\n\n## 当前显式假设\n\n- \n',
    '01-theme-and-proposition.md': '# 主题与命题\n\n## 核心命题\n\n- \n\n## 作品真正想回答的问题\n\n- \n',
    '02-worldbuilding.md': '# 世界观\n\n## 基础规则\n\n- \n\n## 会影响剧情推进的规则\n\n- \n',
    '03-cast-bible.md': '# 人物圣经\n\n## 主角\n\n- 姓名：\n- 核心性格：\n- 核心欲望：\n- 核心矛盾：\n\n## 关键配角\n\n- \n',
    '04-relationship-map.md': '# 关系图谱\n\n- A ↔ B：\n',
    '05-main-plotlines.md': '# 主情节线\n\n## 主线\n- \n\n## 支线\n- \n\n## 暗线 / 伏线\n- \n',
    '06-foreshadow-ledger.md': '# 伏笔账本\n\n- 伏笔：\n  - 埋入位置：\n  - 预期回收：\n',
    '07-chapter-roadmap.md': '# 章节路线图\n\n## 第一卷\n\n### 第 1 章\n- 目标：\n- 必须改变什么：\n\n### 第 2 章\n- 目标：\n- 必须改变什么：\n',
    '08-dynamic-state.md': '# 动态状态\n\n## 当前推进位置\n- 当前卷：\n- 当前章：\n\n## 人物状态变化\n- \n\n## 关系变化\n- \n\n## 情节线推进\n- \n\n## 假设记录\n- \n',
    '09-style-guide.md': '# 风格指南\n\n- 主风格：\n- 禁止项：\n- 句法倾向：\n- 叙述气质：\n',
}

CONT_TEMPLATE = """# OpenClaw Continuation Policy\n\n- 默认推进单位：1 章\n- 默认停止条件：每次只推进 1 章\n- 需要升级回用户确认的情况：主线改向 / 结局改向 / 关键人物弧线重构\n"""


def main():
    if len(sys.argv) < 3:
        print('Usage: init_novel_project.py <project_root> <brief>')
        sys.exit(1)

    root = Path(sys.argv[1]).expanduser().resolve()
    brief = sys.argv[2].strip()
    root.mkdir(parents=True, exist_ok=True)
    (root / 'logs').mkdir(exist_ok=True)

    created = []
    for name, content in STANDARD_FILES.items():
        p = root / name
        if not p.exists():
            p.write_text(content, encoding='utf-8')
            created.append(name)

    log_path = root / 'logs' / 'writing-log.md'
    if not log_path.exists():
        log_path.write_text('# 写作日志\n\n', encoding='utf-8')
        created.append('logs/writing-log.md')

    cont = root / 'openclaw-continuation-policy.md'
    if not cont.exists():
        cont.write_text(CONT_TEMPLATE, encoding='utf-8')
        created.append('openclaw-continuation-policy.md')

    overview = root / '00-project-overview.md'
    txt = overview.read_text(encoding='utf-8')
    if '原始需求：' not in txt:
        txt += f"\n## 原始需求\n\n原始需求：{brief}\n"
        overview.write_text(txt, encoding='utf-8')

    print(json.dumps({
        'ok': True,
        'projectRoot': str(root),
        'createdFiles': created,
        'nextAction': 'fill_control_files_then_outline_before_chapter_1',
        'brief': brief,
        'initializedAt': datetime.now().isoformat(timespec='seconds')
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
