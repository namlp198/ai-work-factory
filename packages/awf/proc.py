"""Child processes without a console window.

`awf start` runs windowless on Windows (pythonw, a scheduled task, a service). A console program it starts (git,
dotnet, vswhere, an engine CLI) would then get a console window of its own, which flashes on the desktop.
CREATE_NO_WINDOW gives it a console that has no window, and its own children share that hidden console.
"""

from __future__ import annotations

import subprocess
import sys

# Pass as **NO_WINDOW to subprocess.run / Popen.
NO_WINDOW: dict = {"creationflags": subprocess.CREATE_NO_WINDOW} if sys.platform == "win32" else {}
