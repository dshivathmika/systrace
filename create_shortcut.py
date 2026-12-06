"""Create Windows Desktop and project-root shortcuts for SysTrace."""

from pathlib import Path
import ctypes
from ctypes import wintypes

import win32com.client


def get_desktop_dir() -> Path:
    """Resolve the current user's Windows Desktop directory."""
    csidl_desktopdirectory = 0x0010
    buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
    ctypes.windll.shell32.SHGetFolderPathW(None, csidl_desktopdirectory, None, 0, buf)
    return Path(buf.value) if buf.value else Path.home() / "Desktop"


def create_shortcut(
    shortcut_path: Path,
    target_path: Path,
    working_dir: Path,
    icon_path: Path,
    arguments: str = "",
) -> None:
    """Create or overwrite a Windows .lnk shortcut using WScript.Shell."""
    shell = win32com.client.Dispatch("WScript.Shell")
    shortcut = shell.CreateShortcut(str(shortcut_path))
    shortcut.TargetPath = str(target_path)
    shortcut.WorkingDirectory = str(working_dir)
    shortcut.IconLocation = f"{icon_path},0"
    if arguments:
        shortcut.Arguments = arguments
    shortcut.Description = "SysTrace - Windows Activity Tracker"
    shortcut.Save()


def main() -> None:
    project_root = Path(__file__).resolve().parent
    exe_path = project_root / "dist" / "SysTrace" / "SysTrace.exe"
    target_path = exe_path if exe_path.exists() else project_root / ".venv" / "Scripts" / "pythonw.exe"
    working_dir = exe_path.parent if exe_path.exists() else project_root
    icon_path = exe_path if exe_path.exists() else project_root / "app_icon.ico"
    arguments = "" if exe_path.exists() else f'"{project_root / "main.py"}"'

    desktop_shortcut = get_desktop_dir() / "SysTrace.lnk"
    root_shortcut = project_root / "SysTrace.lnk"

    for path in (desktop_shortcut, root_shortcut):
        create_shortcut(path, target_path, working_dir, icon_path, arguments)

    print("Shortcuts created successfully on Desktop and Project Root.")


if __name__ == "__main__":
    main()
