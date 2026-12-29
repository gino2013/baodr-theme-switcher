import { View, div } from "gpui-kit";
import { h_flex } from "gpui-base";
import { exec, appHome, theme, checking, shared } from "herdr";

// [Chinese, English]; the language is the one picked on the quota bar.
const LABELS = { doomsday: ["末日毛孩隊", "DoomsDay"] };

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

  // Fixed widths, so nothing moves when the language changes. They add up to the 226 px of the layout.
  row(t, label, args, width) {
    return h_flex().id(label).w(width).flex_shrink_0().justify_center().rounded(4).border(1).border_color(t.border)
      .on_click((_e, cx) => this.run(cx, args))
      .child(label);
  }

  render() {
    const t = theme(), zh = shared("lang") !== "en";
    return h_flex().size_full().pl(10).gap(8).items_center().bg(t.chrome).border_t(1).border_color(t.border).text_color(t.foreground).text_size(13)
      .child(h_flex().w(40).flex_shrink_0().justify_end().text_color(t.muted).child(zh ? "主題" : "Theme"))
      .children((this.themes ?? []).map(name => this.row(t, LABELS[name]?.[zh ? 0 : 1] ?? name, ["apply", name], 84)))
      .child(this.row(t, zh ? "原版" : "Original", ["reset"], 68))
      .when(Boolean(this.error), el => el.child(div().text_color(t.blocked).child(this.error)));
  }
}
