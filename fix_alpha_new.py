#!/usr/bin/env python3
from __future__ import annotations

import shutil
from pathlib import Path
import sys


def remove_path(path: Path) -> None:
    if not path.exists():
        print(f'Skipping missing item: {path}')
        return

    if path.is_dir():
        print(f'Removing directory: {path}')
        shutil.rmtree(path)
    else:
        print(f'Removing file: {path}')
        path.unlink()


def copy_item(source: Path, destination: Path) -> None:
    if source.is_dir():
        print(f'Copying directory: {source} -> {destination}')
        shutil.copytree(source, destination)
    else:
        print(f'Copying file: {source} -> {destination}')
        shutil.copy2(source, destination)


def main() -> int:
    target_root = Path(__file__).resolve().parent
    source_root = Path(r'C:\Users\User\Documents\GitHub\Axon\Next.js\next16-P0')

    if not source_root.exists():
        print(f'Source directory does not exist: {source_root}')
        return 1

    delete_targets = [
        target_root / 'app',
        target_root / '.gitignore',
        target_root / 'pnpm-lock.yaml',
        target_root / 'README.md',
        target_root / 'src',
    ]

    for item in delete_targets:
        remove_path(item)

    source_app = source_root / 'app'
    dest_app = target_root / 'app'
    if dest_app.exists():
        remove_path(dest_app)
    copy_item(source_app, dest_app)

    copy_files = [
        '.gitignore',
        'fix_env.py',
        'fix_package_name.py',
        'fix_screenshot.py',
        'github_create.py',
        'github_pull.py',
        'github_push.py',
        'github_sync.py',
        'github_ui.py',
        'github_update.py',
        'package.json',
        'screenshot.js',
        'setup_env_ui.py',
        'fix-run-dev.py',
        '.env',
    ]

    for filename in copy_files:
        source_path = source_root / filename
        dest_path = target_root / filename
        if dest_path.exists():
            remove_path(dest_path)
        if not source_path.exists():
            print(f'Warning: source file not found, skipping: {source_path}')
            continue
        copy_item(source_path, dest_path)

    print('Completed sync from next16-P0 to x-template-next16-007')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
