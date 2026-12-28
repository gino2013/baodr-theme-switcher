"""python3 test_themes.py: apply then reset leaves the layout as it was."""
import json, os, tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    os.environ["HERDR_APP_HOME"] = tmp
    import importlib.util
    spec = importlib.util.spec_from_file_location("t", Path(__file__).parent / "mods/theme-switcher/themes.py")
    t = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t)
    before = {"id": "root", "children": [{"id": "sidebar"}, {"id": "sheet", "background": "background", "children": [
        {"id": "main", "background": "border", "content": {"pane": {"background": "background", "border": {"color": "background"}}}}]}]}
    path = Path(tmp) / "layouts/x.json"
    t.save(path, before)
    for _ in range(2):
        t.apply("doomsday", "x")
    after = json.loads(path.read_text())
    assert after["theme"] == "doomsday" and t.find(after, "sidebar")["background"]["image"].startswith("backgrounds/doomsday-side-")
    assert (Path(tmp) / t.find(after, "main")["background"]["image"]).exists()
    t.apply(None, "x")
    assert json.loads(path.read_text()) == before
    print("ok")
