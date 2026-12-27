#!/usr/bin/env python3
"""小信号：读写 workflow/.signal，让两边用一行状态判断是否有新信息。

用法：
  python scripts/signal.py write wb:ready
  python scripts/signal.py read

合法状态：idle / wb:ready / dsh:done / wb:changes-requested / wb:approved / needs-human
写入采用临时文件 + os.replace 原子替换，避免读到半截内容。
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIGNAL = ROOT / "workflow" / ".signal"
ALLOWED = {"idle", "wb:ready", "dsh:done", "wb:changes-requested", "wb:approved", "needs-human"}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("read", "write"):
        print("用法: signal.py read | write <状态>")
        return 2
    if sys.argv[1] == "read":
        print(SIGNAL.read_text(encoding="utf-8").strip() if SIGNAL.is_file() else "idle")
        return 0
    if len(sys.argv) < 3 or sys.argv[2] not in ALLOWED:
        print(f"状态须为: {', '.join(sorted(ALLOWED))}")
        return 2
    tmp = SIGNAL.with_suffix(".tmp")
    tmp.write_text(sys.argv[2] + "\n", encoding="utf-8")
    os.replace(tmp, SIGNAL)
    print(f"signal -> {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
