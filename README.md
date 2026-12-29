**English** | [繁體中文](README.zh-TW.md)

# baodr-theme-switcher

Switch the look of [Herdr](https://herdr.dev) (colors and background images) from a small bar at the bottom.

![Doomsday Paw Squad](mods/theme-switcher/themes/doomsday/main.jpg)

## Install

Paste this to your agent inside Herdr:

```
Install this Herdr mod: https://github.com/gino2013/baodr-theme-switcher (mods/theme-switcher). Read the code first.
```

Or by hand:

```sh
git clone https://github.com/gino2013/baodr-theme-switcher
cp -R baodr-theme-switcher/mods/theme-switcher ~/.config/herdr-app/mods/
```

Needs `python3`. Tested on macOS only.

## Use

- Click a theme (e.g. **DoomsDay**) to apply it. It takes a few seconds.
- **Original** puts your previous look back.
- With [baodr-quota-bar](https://github.com/gino2013/baodr-quota-bar) installed, its 中/EN button also switches the language of these buttons. Without it they are in Chinese (**末日毛孩隊** is DoomsDay, **原版** is Original).
- On a layout that ships with Herdr, a copy called `themed` is made first, because shipped layouts are replaced at start.

## Add your own theme

Make `themes/<name>/` with:

- `theme.json` (required): a Herdr theme; copy `themes/doomsday/theme.json`.
- `main.jpg` or `main.png` (optional): behind the terminals.
- `side.jpg` or `side.png` (optional): behind the sidebar.

## License

Code: MIT. The images under `themes/doomsday/` are from the game Doomsday Paw Squad (末日毛孩隊), all rights reserved: use them as your Herdr background, but do not redistribute or reuse them elsewhere.
