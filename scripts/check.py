#!/usr/bin/env python3
"""机械守卫：按 workflow/约定.md 第五节第 3 条检查一轮实现产物。

用法：python scripts/check.py --dir sandbox/markdown-editor [--refs refs/doocs-md.md]
退出码：0 全通过，1 有失败项。不修改任何文件。
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATES = None


def check(ok, name, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    return ok


def find_git():
    """优先用 PATH 里的 git；找不到时回退到 GitHub Desktop 自带 git。

    为什么要兜底：本机默认 git 可能不在某些会话的 PATH 中，而 GitHub Desktop
    自带一份可用的 git；找不到时给出可读提示，不让守卫崩在 FileNotFoundError。
    """
    found = shutil.which("git")
    if found:
        return found
    local = os.environ.get("LOCALAPPDATA", "")
    if local:
        pattern = os.path.join(
            local, "GitHubDesktop", "app-*", "resources", "app", "git", "cmd", "git.exe"
        )
        candidates = sorted(glob.glob(pattern), reverse=True)
        if candidates:
            return candidates[0]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="实现目录，相对仓库根，如 sandbox/markdown-editor")
    args = ap.parse_args()

    target = (ROOT / args.dir).resolve()
    if not str(target).startswith(str(ROOT / "sandbox")):
        print("[FAIL] 路径边界: 目标必须在 sandbox/ 下")
        return 1

    results = []
    html_path = target / "index.html"
    ok = html_path.is_file()
    results.append(check(ok, "1 文件齐备", f"{args.dir}/index.html" if ok else "缺少 index.html"))

    if not ok:
        return 1

    text = html_path.read_text(encoding="utf-8")
    no_comment = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    external = re.findall(
        r"""(?:src|href)\s*=\s*["']https?://|url\(\s*["']?https?://|@import\s+["']?https?://|fetch\s*\(|XMLHttpRequest|npm\s+install|pnpm\s+add|yarn\s+add""",
        no_comment,
        flags=re.I,
    )
    results.append(check(not external, "2 单文件零外部依赖", "无外链与安装命令" if not external else f"发现 {len(external)} 处: {external[:3]}"))

    cites = re.findall(r"<!--\s*借鉴出处[:：]\s*(.+?)\s*-->", text, flags=re.S)
    cite_ok = bool(cites)
    cite_msg = "；".join(c.strip() for c in cites) if cites else "缺少 <!-- 借鉴出处：... --> 注释"
    for c in cites:
        for item in re.split(r"[,，;；]", c):
            m = re.match(r"^\s*([\w./\-]+\.md)(?::(\d+))?\s*$", item)
            if not m:
                cite_ok = False
                cite_msg += f" | 格式不合法: {item}"
                continue
            p = ROOT / m.group(1)
            if not p.is_file():
                cite_ok = False
                cite_msg += f" | 文件不存在: {m.group(1)}"
            elif m.group(2) and int(m.group(2)) > len(p.read_text(encoding="utf-8").splitlines()):
                cite_ok = False
                cite_msg += f" | 行号越界: {item}"
    results.append(check(cite_ok, "3 借鉴出处可追溯", cite_msg))

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", text, flags=re.S)
    js_ok = bool(scripts)
    js_msg = f"{len(scripts)} 段内联脚本"
    if scripts:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write("\n".join(scripts))
            tmp = tf.name
        try:
            p = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
            js_ok = p.returncode == 0
            if not js_ok:
                js_msg = p.stderr.strip()[:300]
        finally:
            os.unlink(tmp)
    else:
        js_msg = "未找到内联脚本"
    results.append(check(js_ok, "4 脚本语法", js_msg))

    git_exe = find_git()
    if not git_exe:
        results.append(check(False, "5 无越界改动", "未找到 git；请保证 git 在 PATH，或安装 GitHub Desktop 提供自带 git"))
    else:
        try:
            git = subprocess.run(
                [git_exe, "-C", str(ROOT), "status", "--porcelain", "--", "workflow/约定.md", "refs/"],
                capture_output=True, text=True,
            )
            if git.returncode != 0:
                results.append(check(False, "5 无越界改动", f"git status 失败: {git.stderr.strip()[:200]}"))
            else:
                dirty = [line for line in git.stdout.splitlines() if line.strip()]
                results.append(check(not dirty, "5 无越界改动", "约定.md 与 refs/ 未改" if not dirty else f"发现改动: {dirty[:3]}"))
        except OSError as exc:
            results.append(check(False, "5 无越界改动", f"无法执行 git: {exc}"))

    passed = sum(results)
    print(f"\n结果: {passed}/{len(results)} 通过")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
