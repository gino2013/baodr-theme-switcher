[English](README.md) | **繁體中文**

# baodr-theme-switcher

在 [Herdr](https://herdr.dev) 底部點一下，就能換整體主題（配色和背景圖）。

![末日毛孩隊](mods/theme-switcher/themes/doomsday/main.jpg)

## 安裝

把這段貼給你在 Herdr 裡的 agent：

```
安裝這個 Herdr mod：https://github.com/gino2013/baodr-theme-switcher（mods/theme-switcher），先讀程式碼。
```

或手動安裝：

```sh
git clone https://github.com/gino2013/baodr-theme-switcher
cp -R baodr-theme-switcher/mods/theme-switcher ~/.config/herdr-app/mods/
```

需要 `python3`。目前只在 macOS 測過。

## 使用

- 點主題名稱就套用，要等幾秒。
- **Original** 會換回你原來的樣子。
- 有裝 [baodr-quota-bar](https://github.com/gino2013/baodr-quota-bar) 時，按它的「中／EN」，這裡的按鈕也會跟著換語言；沒裝就固定顯示中文（**末日毛孩隊** 是 DoomsDay，**原版** 是 Original）。
- 用的是 Herdr 內建版面時，會先複製一份 `themed`（內建版面每次啟動都會被蓋掉）。

## 新增自己的主題

建立 `themes/<名稱>/`，放：

- `theme.json`（必要）：Herdr 主題檔，可複製 `themes/doomsday/theme.json`。
- `main.jpg` 或 `main.png`（選用）：終端機後面的背景。
- `side.jpg` 或 `side.png`（選用）：側欄背景。

## 授權

程式碼：MIT。`themes/doomsday/` 裡的圖片來自遊戲《末日毛孩隊》，保留所有權利：可以拿來當自己的 Herdr 背景，請勿轉散布或另作他用。
