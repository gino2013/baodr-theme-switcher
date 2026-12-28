#!/usr/bin/env python3
"""themes.py list | apply <theme> | reset   [--layout NAME]"""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

HOME = Path(os.environ.get("HERDR_APP_HOME") or Path.home() / ".config/herdr-app")
THEMES = Path(__file__).resolve().parent / "themes"
SHIPPED = {"main", "terminals", "win98"}  # replaced at start, so never edited in place
# (node id or None for the root, path inside it)
FIELDS = [(None, ["theme"]), (None, ["terminal_opacity"]), ("sidebar", ["background"]),
          ("sheet", ["background"]), ("main", ["background"]),
          ("main", ["content", "pane", "background"]), ("main", ["content", "pane", "border", "color"])]


def load(path, default=None):
    return json.loads(path.read_text()) if path.exists() else default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    tmp.replace(path)


def find(node, ident):
    if node.get("id") == ident:
        return node
    for child in node.get("children", []):
        hit = find(child, ident)
        if hit:
            return hit


def holder(tree, ident, keys):
    node = tree if ident is None else find(tree, ident)
    for key in keys[:-1]:
        node = node.get(key) if isinstance(node, dict) else None
    return node if isinstance(node, dict) else None


def snapshot(tree):
    out = []
    for ident, keys in FIELDS:
        node = holder(tree, ident, keys)
        out.append({"had": True, "value": node[keys[-1]]} if node and keys[-1] in node else {"had": False})
    return out


def restore(tree, saved):
    for (ident, keys), old in zip(FIELDS, saved):
        node = holder(tree, ident, keys)
        if node is None:
            continue
        if old["had"]:
            node[keys[-1]] = old["value"]
        else:
            node.pop(keys[-1], None)


def put(tree, ident, keys, value):
    node = holder(tree, ident, keys)
    if node is not None:
        node[keys[-1]] = value


def current_layout():
    out = subprocess.run(["herdr-app", "status"], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["layout"]


def personal(name):
    """A layout we may edit. Shipped ones are copied to `themed` first."""
    if name not in SHIPPED:
        return name, False
    target = HOME / "layouts/themed.json"
    if not target.exists():
        shutil.copy(HOME / f"layouts/{name}.json", target)
    return "themed", True


def apply(theme, layout):
    path = HOME / f"layouts/{layout}.json"
    tree = load(path)
    backup = HOME / f"theme-backups/{layout}.json"
    saved = load(backup)
    if theme is None:
        if saved:
            restore(tree, saved)
            save(path, tree)
            backup.unlink()
        return
    src = THEMES / theme
    colors = load(src / "theme.json")
    if colors is None:
        sys.exit(f"no such theme: {theme}")
    if saved is None:
        save(backup, snapshot(tree))
    else:
        restore(tree, saved)
    save(HOME / f"themes/{theme}.json", colors)
    images = {}
    for part in ("main", "side"):
        for file in sorted(src.glob(f"{part}.*")):
            # The app caches images by path, so the content goes in the name. Paths are relative to HOME.
            digest = hashlib.sha1(file.read_bytes()).hexdigest()[:8]
            rel = f"backgrounds/{theme}-{part}-{digest}{file.suffix}"
            (HOME / "backgrounds").mkdir(exist_ok=True)
            shutil.copy(file, HOME / rel)
            images[part] = {"image": rel, "fit": "cover"}
    put(tree, None, ["theme"], theme)
    if "side" in images:
        put(tree, "sidebar", ["background"], images["side"])
    if "main" in images:
        put(tree, None, ["terminal_opacity"], 0.6)
        put(tree, "sheet", ["background"], images["main"])
        put(tree, "main", ["background"], images["main"])
        put(tree, "main", ["content", "pane", "background"], "#00000000")
        put(tree, "main", ["content", "pane", "border", "color"], "border")
    save(path, tree)


def main(argv):
    layout = None
    if "--layout" in argv:
        i = argv.index("--layout")
        layout = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if argv == ["list"]:
        print(json.dumps(sorted(p.parent.name for p in THEMES.glob("*/theme.json"))))
        return
    if not (argv == ["reset"] or (len(argv) == 2 and argv[0] == "apply")):
        sys.exit(__doc__)
    layout, switched = personal(layout or current_layout())
    apply(argv[1] if argv[0] == "apply" else None, layout)
    # A theme picked in the app overrides the layout's, so pick it there too.
    if argv[0] == "apply" and "theme" in load(HOME / "settings.json", {}):
        subprocess.run(["herdr-app", "do", "app.theme", "--name", argv[1]], check=True)
    if switched:
        subprocess.run(["herdr-app", "do", "layout.switch", "--name", layout], check=True)


if __name__ == "__main__":
    main(sys.argv[1:])
