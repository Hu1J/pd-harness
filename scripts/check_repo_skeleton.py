#!/usr/bin/env python3
from pathlib import Path
import sys

REQUIRED = [
    'AGENTS.md',
    'README.md',
    'prd',
    '项目决策.md',
]
OPTIONAL_HINTS = [
    'proto',
    'frontend/src/pb_gen',
    'backend/pb_gen',
]


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    print(f'检查仓库：{root}')
    missing = []
    for item in REQUIRED:
        path = root / item
        if not path.exists():
            missing.append(item)
    if missing:
        print('缺失的必需骨架：')
        for item in missing:
            print(f'- {item}')
    else:
        print('必需骨架齐全。')

    print('\n建议检查项：')
    for item in OPTIONAL_HINTS:
        path = root / item
        print(f'- {item}: {'存在' if path.exists() else '缺失'}')

    if (root / 'docs').exists():
        print('\n提示：发现 docs/ 目录，请确认是否还有冗余内容未收拢到 prd/。')

    return 1 if missing else 0


if __name__ == '__main__':
    raise SystemExit(main())
