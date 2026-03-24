#!/usr/bin/env python3
from pathlib import Path
import re
import sys
import json
from datetime import datetime

CORE_FILES = {
    'overview': '00-project-overview.md',
    'cast': '03-cast-bible.md',
    'plotlines': '05-main-plotlines.md',
    'roadmap': '07-chapter-roadmap.md',
    'state': '08-dynamic-state.md',
    'style': '09-style-guide.md',
}


def read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8') if path.exists() else ''


def compact(text: str, max_len: int = 900) -> str:
    text = re.sub(r'\s+', ' ', text).strip()
    return text[:max_len]


def first_nonempty(*values):
    for v in values:
        if v and str(v).strip():
            return str(v).strip()
    return ''


def extract_original_brief(overview: str) -> str:
    m = re.search(r'原始需求[:：]\s*(.+)', overview)
    return compact(m.group(1), 240) if m else ''


def build_fallback_brief(overview: str, style: str) -> dict:
    original = extract_original_brief(overview)
    style_hint = extract_section_hint(style, ['主风格', '叙述气质', '禁止项'], '')
    return {
        'projectHook': first_nonempty(original, '请根据项目总览提炼一句话卖点'),
        'mainConflict': first_nonempty(original, '请从用户简述中提炼主角核心矛盾与主线冲突'),
        'currentState': '项目刚初始化或控制文件尚未填充，默认先完成完整大纲与人物档案，再进入正文。',
        'castFocus': first_nonempty(original, '请先明确主角、关键对手与主要关系压力'),
        'styleConstraints': first_nonempty(style_hint, '保持中文可读性，避免口水化、空设定和无压力过场'),
    }


def extract_next_chapter_label(roadmap: str, state: str) -> str:
    m = re.search(r'当前章[:：]\s*(.+)', state)
    current = m.group(1).strip() if m else None
    labels = re.findall(r'^(###\s+第[^\n]+章.*)$', roadmap, re.M)
    if not labels:
        labels = re.findall(r'^(##\s+第[^\n]+章.*)$', roadmap, re.M)
    cleaned = [re.sub(r'^#+\s*', '', x).strip() for x in labels]
    if not cleaned:
        return '下一章（需人工确认）'
    if current and current in cleaned:
        idx = cleaned.index(current)
        if idx + 1 < len(cleaned):
            return cleaned[idx + 1]
    return cleaned[0]


def extract_section_hint(text: str, heading_keywords, fallback=''):
    for kw in heading_keywords:
        pat = rf'(^#+\s*.*{re.escape(kw)}.*$)(.*?)(?=^#|\Z)'
        m = re.search(pat, text, re.M | re.S)
        if m:
            return compact(m.group(2))
    return compact(text) if text else fallback


def main():
    if len(sys.argv) < 2:
        print('Usage: generate_next_chapter_brief.py <project_root>')
        sys.exit(1)

    root = Path(sys.argv[1]).expanduser().resolve()
    missing = [v for v in CORE_FILES.values() if not (root / v).exists()]
    if missing:
        print(json.dumps({'ok': False, 'error': 'missing required files', 'missingFiles': missing}, ensure_ascii=False, indent=2))
        sys.exit(2)

    texts = {k: read_text(root / v) for k, v in CORE_FILES.items()}
    next_chapter = extract_next_chapter_label(texts['roadmap'], texts['state'])

    brief = {
        'projectHook': extract_section_hint(texts['overview'], ['一句话卖点', '原始需求', '项目总览']),
        'mainConflict': extract_section_hint(texts['plotlines'], ['主线', '核心矛盾'], ''),
        'currentState': extract_section_hint(texts['state'], ['当前推进位置', '人物状态变化', '情节线推进'], ''),
        'castFocus': extract_section_hint(texts['cast'], ['主角', '关键配角'], ''),
        'styleConstraints': extract_section_hint(texts['style'], ['主风格', '禁止项', '叙述气质'], ''),
    }
    fallback = build_fallback_brief(texts['overview'], texts['style'])
    for k, v in fallback.items():
        if not brief.get(k):
            brief[k] = v

    payload = {
        'ok': True,
        'projectRoot': str(root),
        'generatedAt': datetime.now().isoformat(timespec='seconds'),
        'nextChapter': next_chapter,
        'brief': brief,
        'recommendedPromptFrame': [
            '先读取并遵守项目真值文件，不要凭空改主线。',
            f'本次只推进：{next_chapter}。',
            '先给出本章控制卡，再起草正文。',
            '正文完成后，必须更新 08-dynamic-state.md 和 logs/writing-log.md。',
            '如需改主线/人设/结局方向，停止并回到用户确认。'
        ]
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
