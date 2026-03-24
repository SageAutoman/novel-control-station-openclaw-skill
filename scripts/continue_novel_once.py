#!/usr/bin/env python3
from pathlib import Path
import json
import sys
from datetime import datetime

REQUIRED_FILES = [
    '00-project-overview.md',
    '03-cast-bible.md',
    '05-main-plotlines.md',
    '07-chapter-roadmap.md',
    '08-dynamic-state.md',
    '09-style-guide.md',
]


def main():
    if len(sys.argv) < 2:
        print('Usage: continue_novel_once.py <project_root>')
        sys.exit(1)

    root = Path(sys.argv[1]).expanduser().resolve()
    if not root.exists():
        print(json.dumps({'ok': False, 'error': f'project root not found: {root}'}, ensure_ascii=False))
        sys.exit(2)

    missing = [name for name in REQUIRED_FILES if not (root / name).exists()]
    log_path = root / 'logs' / 'writing-log.md'
    log_path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        'ok': len(missing) == 0,
        'projectRoot': str(root),
        'checkedAt': datetime.now().isoformat(timespec='seconds'),
        'requiredFiles': REQUIRED_FILES,
        'missingFiles': missing,
        'nextAction': None,
    }

    if missing:
        payload['nextAction'] = 'restore_required_project_files_before_drafting'
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        sys.exit(3)

    payload['nextAction'] = 'safe_to_read_project_files_and_draft_one_chapter'
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
