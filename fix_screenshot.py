from __future__ import annotations

import re
from pathlib import Path


def fix_screenshot_url(script_path: Path) -> None:
    """Update the screenshot URL in screenshot.js to use the current folder name."""
    if not script_path.exists():
        raise FileNotFoundError(f"screenshot.js not found: {script_path}")

    folder_name = script_path.parent.name
    new_url = f'https://{folder_name}.vercel.app'
    content = script_path.read_text(encoding="utf-8")

    pattern = re.compile(r'^(const url = process\.argv\[2\] \|\| process\.env\.SCREENSHOT_URL \|\| ").*(";)$', re.MULTILINE)
    if pattern.search(content):
        updated = pattern.sub(rf"\1{new_url}\2", content)
    else:
        raise ValueError("Could not find the screenshot URL line in screenshot.js")

    script_path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    screenshot_file = Path(__file__).resolve().parent / "screenshot.js"
    fix_screenshot_url(screenshot_file)
    print(f"Updated {screenshot_file} to use {screenshot_file.parent.name}.vercel.app")
