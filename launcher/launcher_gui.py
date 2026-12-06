"""Houdini Shot Launcher (simple version).

Pick PROJ / SEQ / SHOT in a GUI, then launch Houdini through launch_shot.bat
with those values passed as environment variables.
Works with Houdini Apprentice / Indie / FX.
"""

import json
import os
import re
import subprocess
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
CONFIG_PATH = HERE / "config.json"
BAT_PATH = HERE / "launch_shot.bat"
KEYS = ("PROJ", "SEQ", "SHOT")
NAME_RE = re.compile(r"^[A-Za-z0-9_\-]+$")


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def list_subdirs(path):
    path = Path(path)
    if not path.is_dir():
        return []
    return sorted(
        d.name for d in path.iterdir()
        if d.is_dir() and not d.name.startswith((".", "_"))
    )


class LauncherApp(tk.Tk):
    def __init__(self, config):
        super().__init__()
        self.config_data = config
        proj_root = Path(config["proj_root"])
        # A relative path is resolved from the repository root
        self.proj_root = proj_root if proj_root.is_absolute() else (REPO_ROOT / proj_root).resolve()
        self.houdini_version = config["houdini_version"]

        self.title("Houdini Shot Launcher")
        self.resizable(False, False)

        frame = ttk.Frame(self, padding=12)
        frame.grid()

        self.vars = {}
        self.boxes = {}
        for row, key in enumerate(KEYS):
            ttk.Label(frame, text=key, width=6).grid(row=row, column=0, sticky="w", pady=4)
            var = tk.StringVar()
            box = ttk.Combobox(frame, textvariable=var, width=32)
            box.grid(row=row, column=1, pady=4)
            var.trace_add("write", lambda *_: self.update_preview())
            self.vars[key] = var
            self.boxes[key] = box

        self.boxes["PROJ"].bind("<<ComboboxSelected>>", lambda _e: self.refresh_seq())
        self.boxes["PROJ"].bind("<FocusOut>", lambda _e: self.refresh_seq(keep=True))
        self.boxes["SEQ"].bind("<<ComboboxSelected>>", lambda _e: self.refresh_shot())
        self.boxes["SEQ"].bind("<FocusOut>", lambda _e: self.refresh_shot(keep=True))

        self.preview = tk.StringVar()
        ttk.Label(frame, textvariable=self.preview, foreground="#666666", wraplength=340).grid(
            row=3, column=0, columnspan=2, sticky="w", pady=(8, 4)
        )
        ttk.Button(frame, text="Launch Houdini", command=self.launch).grid(
            row=4, column=0, columnspan=2, sticky="ew", pady=(4, 0)
        )

        self.boxes["PROJ"]["values"] = list_subdirs(self.proj_root)
        self.update_preview()

    # --- folder lists -------------------------------------------------
    def refresh_seq(self, keep=False):
        proj = self.vars["PROJ"].get().strip()
        self.boxes["SEQ"]["values"] = list_subdirs(self.proj_root / proj / "work") if proj else []
        if not keep:
            self.vars["SEQ"].set("")
            self.vars["SHOT"].set("")
            self.boxes["SHOT"]["values"] = []

    def refresh_shot(self, keep=False):
        proj = self.vars["PROJ"].get().strip()
        seq = self.vars["SEQ"].get().strip()
        if proj and seq:
            self.boxes["SHOT"]["values"] = list_subdirs(self.proj_root / proj / "work" / seq)
        else:
            self.boxes["SHOT"]["values"] = []
        if not keep:
            self.vars["SHOT"].set("")

    # --- preview / launch ---------------------------------------------
    def values(self):
        return [self.vars[k].get().strip() for k in KEYS]

    def update_preview(self):
        proj, seq, shot = self.values()
        if proj and seq and shot:
            scene_dir = self.proj_root / proj / "work" / seq / shot / "scenefiles" / "houdini"
            self.preview.set(f"$HIP: {scene_dir.as_posix()}\nFile: {proj}_{seq}_{shot}_v001.hip")
        else:
            self.preview.set("PROJ / SEQ / SHOT を選択または入力してください")

    def launch(self):
        values = self.values()
        for key, value in zip(KEYS, values):
            if not NAME_RE.match(value):
                messagebox.showerror("Error", f"{key} は英数字・_・- で入力してください: '{value}'")
                return

        exe = Path(
            rf"C:\Program Files\Side Effects Software\Houdini {self.houdini_version}\bin\houdini.exe"
        )
        if not exe.exists():
            messagebox.showerror("Error", f"Houdini が見つかりません:\n{exe}")
            return

        env = os.environ.copy()
        env["PROJ_ROOT"] = str(self.proj_root)
        env["HOUDINI_VERSION"] = self.houdini_version
        env["LAUNCHER_NO_PAUSE"] = "1"

        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        subprocess.Popen(["cmd", "/c", str(BAT_PATH), *values], env=env, creationflags=flags)

        for box in self.boxes.values():
            box.event_generate("<FocusOut>")
        self.boxes["PROJ"]["values"] = list_subdirs(self.proj_root)


def main():
    app = LauncherApp(load_config())
    app.mainloop()


if __name__ == "__main__":
    main()
