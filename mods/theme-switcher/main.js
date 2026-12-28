import { View, div } from "gpui-kit";
import { h_flex } from "gpui-base";
import { exec, appHome, theme, checking, shared } from "herdr";

const LABELS = { doomsday: "DoomsDay" };

// Click a theme to apply it to the shown layout; "Original" puts the old look back.
export default class ThemeSwitcher extends View {
  init(props, cx) {
    if (checking()) return;
    this.run(cx, ["list"]);
  }

  run(cx, args) {
    cx.spawn(async cx => {
      const layout = args[0] === "list" ? [] : ["--layout", shared("layout")];
      const r = await exec("python3", [`${appHome()}/mods/theme-switcher/themes.py`, ...args, ...layout]);
      this.error = r.code === 0 ? null : r.stderr.trim().split("\n").pop() || "python3 failed";
      if (args[0] === "list" && r.code === 0) this.themes = JSON.parse(r.stdout);
      cx.notify();
    });
  }

  row(t, label, args) {
    return div().id(label).px(8).rounded(4).border(1).border_color(t.border)
      .on_click((_e, cx) => this.run(cx, args))
      .child(label);
  }

  render() {
    const t = theme();
    return h_flex().size_full().px(10).gap(8).items_center().bg(t.chrome).border_t(1).border_color(t.border).text_color(t.foreground).text_size(13)
      .child(div().text_color(t.muted).child("主題"))
      .children((this.themes ?? []).map(name => this.row(t, LABELS[name] ?? name, ["apply", name])))
      .child(this.row(t, "Original", ["reset"]))
      .when(Boolean(this.error), el => el.child(div().text_color(t.blocked).child(this.error)));
  }
}
