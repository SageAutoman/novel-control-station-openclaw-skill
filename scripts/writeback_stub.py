#!/usr/bin/env python3
from pathlib import Path
import sys
import json
from datetime import datetime


def append_section(path: Path, title: str, body: str):
    text = path.read_text(encoding='utf-8') if path.exists() else ''
    if text and not text.endswith('\n'):
        text += '\n'
    text += f"\n## {title}\n\n{body.strip()}\n"
    path.write_text(text, encoding='utf-8')


def main():
    if len(sys.argv) < 5:
        print('Usage: writeback_stub.py <project_root> <chapter_label> <chapter_summary> <next_pressure>')
        sys.exit(1)

    root = Path(sys.argv[1]).expanduser().resolve()
    chapter_label = sys.argv[2].strip()
    chapter_summary = sys.argv[3].strip()
    next_pressure = sys.argv[4].strip()

    dynamic = root / '08-dynamic-state.md'
    log = root / 'logs' / 'writing-log.md'
    log.parent.mkdir(parents=True, exist_ok=True)
    if not dynamic.exists():
        dynamic.write_text('# 动态状态\n', encoding='utf-8')
    if not log.exists():
        log.write_text('# 写作日志\n', encoding='utf-8')

    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    append_section(dynamic, f'{chapter_label} 后状态更新', f'- 时间：{ts}\n- 本章摘要：{chapter_summary}\n- 下一步压力：{next_pressure}')
    append_section(log, f'{chapter_label} 写作记录', f'- 时间：{ts}\n- 本章完成摘要：{chapter_summary}\n- 下一章承接压力：{next_pressure}')

    print(json.dumps({
        'ok': True,
        'projectRoot': str(root),
        'updatedFiles': [str(dynamic), str(log)],
        'chapterLabel': chapter_label,
        'timestamp': ts,
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
