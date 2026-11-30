"""Explorer (file tree) and workspace file actions for IDEApp.

The tree is a flat list model: one row per visible entry with its depth,
so QML draws it with a plain ListView (indent = depth). Folders load
lazily when expanded. Git badges come from `git status` (M = modified,
C = created/untracked), folders inheriting what they contain.
"""
import os
import subprocess
import sys

from . import core
from .core import SKIP_DIRS, FRIDAY_TRASH_DIR

_INVALID_NAME_CHARS = set('<>:"|?*') | {"\0"}
MAX_TREE_ROWS = 5000


class ExplorerMixin:
    def _init_explorer(self):
        self._expanded = set()
        self._agent_marks = set()
        self._git_badges = {}
        self.fs_clip = None
        self.search_scope = None

    # ------------------------------------------------------------------
    # workspace
    # ------------------------------------------------------------------
    def set_root(self, d):
        self._workspace_label = None
        self.root_dir = os.path.abspath(d)
        self.term_cwd = self.root_dir
        self.workspace_files = []
        self._expanded = set()
        self._set(rootDir=self.root_dir, termCwd=self.term_cwd)
        refresh_branch = getattr(self, "_refresh_branch", None)
        if callable(refresh_branch):
            refresh_branch()
        self.show_sidebar_mode("explorer") if self._st.get("sidebarMode") == "explorer" \
            else self.refresh_explorer()
        self._refresh_title()
        hook = getattr(self, "_on_root_changed", None)
        if callable(hook):
            hook()

    def _index_workspace(self):
        files = []
        for dirpath, dirs, fns in os.walk(self.root_dir):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and d != FRIDAY_TRASH_DIR]
            for fn in fns:
                files.append(os.path.join(dirpath, fn))
                if len(files) >= 3000:
                    break
            if len(files) >= 3000:
                break
        self.workspace_files = files
        return files

    # ------------------------------------------------------------------
    # git badges
    # ------------------------------------------------------------------
    def _raw_git_status(self):
        if not os.path.isdir(os.path.join(self.root_dir, ".git")):
            return {}
        try:
            out = subprocess.run(
                ["git", "status", "--porcelain=v1", "--untracked-files=all"],
                cwd=self.root_dir, capture_output=True, text=True, timeout=5,
                **_no_window())
        except Exception:  # noqa: BLE001
            return {}
        if out.returncode != 0:
            return {}
        status = {}
        for line in out.stdout.splitlines():
            if len(line) < 4:
                continue
            code, rel = line[:2], line[3:]
            if " -> " in rel:
                rel = rel.split(" -> ", 1)[1]
            rel = rel.strip('"')
            abspath = os.path.normpath(os.path.join(self.root_dir, rel))
            status[abspath] = "C" if code.strip() == "??" or "A" in code else "M"
        return status

    def git_status_map(self):
        files = self._raw_git_status()
        if not files:
            return {}
        combined = dict(files)
        for path, code in files.items():
            d = os.path.dirname(path)
            while d and (d == self.root_dir or d.startswith(self.root_dir + os.sep)):
                if combined.get(d) != "M":
                    combined[d] = "M" if code == "M" else combined.get(d, "C")
                if d == self.root_dir:
                    break
                d = os.path.dirname(d)
        return combined

    # ------------------------------------------------------------------
    # tree
    # ------------------------------------------------------------------
    def _list_dir(self, path):
        try:
            names = os.listdir(path)
        except OSError:
            return []
        dirs, files = [], []
        for n in names:
            if n in SKIP_DIRS or n == FRIDAY_TRASH_DIR:
                continue
            full = os.path.join(path, n)
            (dirs if os.path.isdir(full) else files).append(n)
        key = str.lower
        return ([(n, True) for n in sorted(dirs, key=key)] +
                [(n, False) for n in sorted(files, key=key)])

    def _guide_chain(self):
        """Folders above the active file (below the root): their indent
        guides are highlighted, like VS Code's active-guide."""
        cur = self._current_path() if hasattr(self, "_current_path") else None
        chain = set()
        if cur:
            root = os.path.normpath(self.root_dir)
            d = os.path.dirname(os.path.normpath(cur))
            while d.startswith(root + os.sep):
                chain.add(d)
                d = os.path.dirname(d)
        return chain

    def _tree_rows(self):
        rows = []
        badges = self._git_badges
        chain = self._guide_chain()

        def walk(path, depth, hi):
            for name, is_dir in self._list_dir(path):
                if len(rows) >= MAX_TREE_ROWS:
                    return
                full = os.path.normpath(os.path.join(path, name))
                color, mono = core.file_icon(name, is_dir)
                expanded = is_dir and full in self._expanded
                rows.append({"name": name, "path": full, "depth": depth,
                             "isDir": is_dir, "expanded": expanded,
                             "tint": color, "mono": mono,
                             "badge": badges.get(full, ""),
                             "agent": full in self._agent_marks,
                             "guideHi": hi})
                if expanded:
                    walk(full, depth + 1, hi + 1 if full in chain else hi)
        walk(self.root_dir, 0, 0)
        return rows

    def _update_guides(self):
        """Re-highlight the guides after the active tab changed (cheap: only
        rows whose value changes are touched)."""
        rows = self.tree.rows
        if not rows:
            return
        chain = self._guide_chain()
        stack = []                       # [(depth, highlighted?)] of open ancestors
        for i, r in enumerate(rows):
            while stack and stack[-1][0] >= r["depth"]:
                stack.pop()
            hi = sum(1 for _, on in stack if on)
            if r.get("guideHi") != hi:
                self.tree.update(i, guideHi=hi)
            if r["isDir"] and r["expanded"]:
                stack.append((r["depth"], r["path"] in chain))

    def refresh_explorer(self):
        """Re-read the workspace folder, keeping open folders open."""
        self._expanded = {p for p in self._expanded if os.path.isdir(p)}
        self._git_badges = self.git_status_map()
        no_folder = self._placeholder_workspace_is_empty()
        self._set(noFolder=no_folder, workspaceName=self.workspace_display_name())
        rows = [] if no_folder else self._tree_rows()
        if rows != self.tree.rows:
            self.tree.set_rows(rows)
        if self._st.get("sidebarMode") == "git" and hasattr(self, "refresh_git_view"):
            self.refresh_git_view()

    def _tree_node_for_path(self, path):
        """Row index of `path` in the Explorer tree (None if not shown)."""
        path = os.path.normpath(path)
        for i, row in enumerate(self.tree.rows):
            if row.get("path") == path:
                return i
        return None

    def toggle_folder(self, path):
        path = os.path.normpath(path)
        if path in self._expanded:
            self._expanded.discard(path)
        else:
            self._expanded.add(path)
        self.refresh_explorer()

    def tree_activate(self, path):
        """Single click: folders toggle, files open."""
        if os.path.isdir(path):
            self.toggle_folder(path)
        else:
            self.open_file(path)

    def collapse_all(self):
        self._expanded.clear()
        self.refresh_explorer()

    def reveal_in_tree(self, path, agent=False):
        """Expand the folders above `path` (and optionally flag it)."""
        path = os.path.normpath(os.path.abspath(path))
        d = os.path.dirname(path)
        root = os.path.normpath(self.root_dir)
        while d.startswith(root) and d != root:
            self._expanded.add(d)
            d = os.path.dirname(d)
        if agent:
            self._agent_marks.add(path)
        self.refresh_explorer()
        i = self.tree.find("path", path)
        if i >= 0:
            self.editorCommand.emit("revealTreeRow", [i])
        return i

    def tree_agent_mark(self, path, on=True):
        path = os.path.normpath(os.path.abspath(path))
        (self._agent_marks.add if on else self._agent_marks.discard)(path)
        i = self.tree.find("path", path)
        if i >= 0:
            self.tree.update(i, agent=bool(on))

    # ------------------------------------------------------------------
    # file actions (Explorer context menu)
    # ------------------------------------------------------------------
    def _fs_error(self, ex):
        self.message("File operation failed", str(ex), "error")

    @staticmethod
    def _valid_name(name):
        name = (name or "").strip()
        if not name or name in (".", "..") or any(ch in _INVALID_NAME_CHARS for ch in name):
            return None
        return name

    def _prompt_text(self, title, label, initial, callback):
        def answer(value):
            name = self._valid_name(value)
            if value and not name:
                self.message(title, "That name isn't valid.", "error")
                return
            if name:
                callback(name)
        self._ask("prompt", answer, title=title, label=label, text=initial or "",
                  fileName=True)

    def _base_dir(self, base):
        base = base or self.root_dir
        return base if os.path.isdir(base) else os.path.dirname(base)

    def fs_new_file(self, base=None):
        base = self._base_dir(base)

        def make(name):
            try:
                self.open_file(self.fs.create_file(os.path.join(base, name)))
            except Exception as ex:  # noqa: BLE001
                self._fs_error(ex)
        self._prompt_text("New File", "File name", "", make)

    def fs_new_folder(self, base=None):
        base = self._base_dir(base)

        def make(name):
            try:
                self.fs.create_folder(os.path.join(base, name))
                self._expanded.add(os.path.normpath(base))
                self.refresh_explorer()
            except Exception as ex:  # noqa: BLE001
                self._fs_error(ex)
        self._prompt_text("New Folder", "Folder name", "", make)

    def fs_rename(self, path):
        old = os.path.basename(path)

        def rename(name):
            if name == old:
                return
            try:
                self.fs.rename(path, name)
            except Exception as ex:  # noqa: BLE001
                self._fs_error(ex)
        self._prompt_text("Rename", f"New name for “{old}”", old, rename)

    def rename_current(self, index=None):
        """Rename the file in the active tab (or tab `index`): the tab menu's
        Rename…. Unsaved scratch buffers must be saved first."""
        buf = self.current_buffer() if index is None else \
            (self.buffers[int(index)] if 0 <= int(index) < len(self.buffers) else None)
        if not buf:
            return None
        if not buf.get("path"):
            hook = getattr(self, "panel_error", None)
            if callable(hook):
                hook("Save the file before renaming it.")
            return None
        return self.fs_rename(buf["path"])

    def fs_delete(self, path, confirm=True):
        name = os.path.basename(path)
        kind = "folder and everything in it" if os.path.isdir(path) else "file"

        def go(ok=True):
            if not ok:
                return
            try:
                self.fs.delete(path)
            except Exception as ex:  # noqa: BLE001
                self._fs_error(ex)
        if not confirm:
            go()
            return
        self._ask("confirm", go, title="Delete",
                  text=f"Delete the {kind}?\n\n{name}\n\nThis cannot be undone.",
                  accept="Delete")

    def fs_duplicate(self, path):
        try:
            self.fs.copy(path, dst_dir=os.path.dirname(path))
        except Exception as ex:  # noqa: BLE001
            self._fs_error(ex)

    def fs_clip_set(self, path, op):
        self.fs_clip = (path, op)
        self.toast(f"{op.title()}: {os.path.basename(path)}")

    def fs_paste(self, base=None):
        if not self.fs_clip:
            return
        base = self._base_dir(base)
        src, op = self.fs_clip
        try:
            if op == "cut":
                self.fs.move(src, base)
                self.fs_clip = None
            else:
                self.fs.copy(src, dst_dir=base)
        except Exception as ex:  # noqa: BLE001
            self._fs_error(ex)

    def set_clipboard(self, text):
        from PySide6.QtGui import QGuiApplication
        QGuiApplication.clipboard().setText(text)

    def clipboard_get(self):
        from PySide6.QtGui import QGuiApplication
        return QGuiApplication.clipboard().text()

    def copy_path(self, path=None, relative=False):
        path = path or self._current_path()
        if not path:
            return ""
        val = (os.path.relpath(path, self.root_dir) if relative
               else os.path.abspath(path))
        self.set_clipboard(val)
        self.toast(f"Copied: {val}")
        return val

    def reveal_in_file_manager(self, path=None):
        path = os.path.abspath(path or self._current_path() or self.root_dir)
        try:
            if sys.platform.startswith("win"):
                subprocess.Popen(["explorer", "/select,", path.replace("/", "\\")])
            elif sys.platform == "darwin":
                subprocess.Popen(["open", "-R", path])
            else:
                subprocess.Popen(["xdg-open", path if os.path.isdir(path)
                                  else os.path.dirname(path)])
        except Exception as ex:  # noqa: BLE001
            self.message("Reveal", f"Could not open the file manager: {ex}", "error")

    def open_in_terminal(self, base=None):
        base = base or self.root_dir
        self.term_cwd = base if os.path.isdir(base) else os.path.dirname(base)
        self.show_panel("terminal")
        hook = getattr(self, "terminal_note", None)
        if callable(hook):
            hook(f"[cwd] {self.term_cwd}")

    def find_in_folder(self, base=None):
        self.search_scope = self._base_dir(base)
        self.show_sidebar_mode("search")


def _no_window():
    """subprocess kwargs that keep a console window from flashing (Windows)."""
    if sys.platform.startswith("win"):
        return {"creationflags": 0x08000000}
    return {}
