"""Python launcher for SysTrace."""

from pathlib import Path
import subprocess
import sys


def main() -> int:
    project_root = Path(__file__).resolve().parent
    exe_path = project_root / "dist" / "SysTrace" / "SysTrace.exe"
    if exe_path.exists():
        subprocess.Popen([str(exe_path)], cwd=str(exe_path.parent))
        return 0

    venv_python = project_root / ".venv" / "Scripts" / "pythonw.exe"
    if not venv_python.exists():
        venv_python = project_root / ".venv" / "Scripts" / "python.exe"
    python_exe = venv_python if venv_python.exists() else Path(sys.executable)

    subprocess.Popen([str(python_exe), str(project_root / "main.py")], cwd=str(project_root))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
