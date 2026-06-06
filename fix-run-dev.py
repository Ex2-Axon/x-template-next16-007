#!/usr/bin/env python3
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path


def resolve_executable(name: str) -> str:
    """Resolve the executable path for a tool, with Windows fallback to .cmd."""
    path = shutil.which(name)
    if path:
        return path
    if sys.platform.startswith('win'):
        cmd_name = f"{name}.cmd"
        path = shutil.which(cmd_name)
        if path:
            return path
    raise FileNotFoundError(f"Could not find executable '{name}' in PATH")


def run_command(command, cwd):
    executable = resolve_executable(command[0])
    full_command = [executable] + command[1:]
    print(f"Running: {' '.join(full_command)}")
    result = subprocess.run(full_command, cwd=cwd)
    if result.returncode != 0:
        raise SystemExit(result.returncode)
    return result.returncode


def main() -> int:
    root = Path(__file__).resolve().parent

    try:
        run_command(['pnpm', 'install'], cwd=root)
        run_command(['pnpm', 'build'], cwd=root)
    except SystemExit as exc:
        print(f"Command failed with exit code {exc.code}. Stopping.")
        return int(exc.code or 1)

    print('Starting development server...')

    # Start pnpm dev detached so Python can exit immediately.
    pnpm_exe = resolve_executable('pnpm')
    if sys.platform.startswith('win'):
        creationflags = subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS
        subprocess.Popen([pnpm_exe, 'dev'], cwd=root, creationflags=creationflags, close_fds=True)
    else:
        subprocess.Popen([pnpm_exe, 'dev'], cwd=root, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=None, close_fds=True)

    url = 'http://localhost:3000'
    print(f'Opening browser at {url}')
    webbrowser.open(url)
    print('Done. Python process will now exit.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
