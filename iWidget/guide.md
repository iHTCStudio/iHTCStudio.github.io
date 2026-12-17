---
layout: doc
title: iWidget — Guide
app_id: iWidget
doc_kind: guide
doc_title_en: Guide
doc_title_zh_cn: 教程
doc_title_zh_tw: 教程
description: iWidget guide — full-bleed photos, notification dots, transparent widgets, the reader boss key, Shortcuts boards, and the questions that come up while editing.
last_updated: 2026-12-17
---

<section lang="en" markdown="1">

Practical steps for the questions that come up after the first widget is on the Home Screen. Every block’s own settings are listed on [Blocks](../blocks/).

<h2 class="guide-nav-heading">On this page</h2>

<table class="guide-nav-table">
<thead><tr><th>Topic</th><th>When you need it</th></tr></thead>
<tbody>
<tr><td><a href="#add">Add to the Home Screen</a></td><td>The design is saved, but the widget still looks empty</td></tr>
<tr><td><a href="#photo">Fill the widget with a photo</a></td><td>The picture has gaps, or a sticker shows a white box</td></tr>
<tr><td><a href="#dot">Notification dot</a></td><td>A launcher should light up when an app gets a notification</td></tr>
<tr><td><a href="#clear">Transparent, tint, liquid glass</a></td><td>The wallpaper should show through, or the board should be glass</td></tr>
<tr><td><a href="#tap">Intercept taps</a></td><td>A glance widget keeps opening the app</td></tr>
<tr><td><a href="#weather">Weather city</a></td><td>One board should show two cities</td></tr>
<tr><td><a href="#reader">Reading and the boss key</a></td><td>The page should become a cover in one tap</td></tr>
<tr><td><a href="#sizes">Copy to another size</a></td><td>A small design should also exist as medium or large</td></tr>
<tr><td><a href="#shortcuts">Shortcuts launch and boards</a></td><td>Icons should run Shortcuts without opening iWidget</td></tr>
<tr><td><a href="#pages">Stacks, expansion, drawers</a></td><td>Several pages share one widget</td></tr>
<tr><td><a href="#live">Reminders, events, radio</a></td><td>The block needs a permission or a stream address</td></tr>
<tr><td><a href="#lock">Lock Screen and Control Center</a></td><td>A saved design should leave the Home Screen</td></tr>
<tr><td><a href="#member">When editing access ends</a></td><td>The widget shows a lock</td></tr>
<tr><td><a href="#icloud">iCloud</a></td><td>The same designs on iPhone and Mac</td></tr>
<tr><td><a href="#stuck">When it still looks wrong</a></td><td>Refresh, corners, and a widget that did not pick up the edit</td></tr>
</tbody>
</table>

## Add to the Home Screen {#add}

Saving in the app does not replace a widget already on the Home Screen.

1. In the library, open a set and tap **Add to My Widgets**. Or start from a blank board.
2. Long-press the Home Screen, tap **+**, choose **iWidget**, and pick the size.
3. Long-press that widget, tap **Edit Widget**, and choose the saved design under **Layout**.

Small, medium, and large are three layouts of one design, not three unrelated widgets. Extra-large appears on supported devices (iPhone from iOS 27; iPad also has a wide extra-large). The library only lists sizes this device can place.

## Fill the widget with a photo {#photo}

The block is **[Photo](../blocks/#photoFrame)**. Photo mode crops to fill the cell. Sticker mode shows the whole image, including transparency, and can spill past the cell.

1. Drag the photo block until it covers the board. The inspector shows **Width** and **Height** in cells. A new photo block is large, but it does not cover the board until you resize it.
2. Set **Display** to **Photo**, and **Scale** to **Fill**. **Fit** shows the whole picture and leaves empty bands when the proportions differ.
3. Leave **Size** at 100%. Larger than 100% crops inside the mask and follows the alignment. Smaller than 100% leaves a gap inside the shape.
4. Under **Mask**, choose **Rounded**. For a rectangle, use the square-corner preset or set the image corner radius to 0. **Inset** must stay 0, or the photo shrinks away from the edges. There is no mask named “none”.
5. In Appearance, set the panel **Background** to **None**, the frame style to **None**, and both paddings to 0. Photo mode does not clear the panel by itself. Sticker mode does.
6. On the board’s Behavior page, set **Widget margin** to **None** so the grid reaches the system inset. Very small margins still lose the outer corners to the system’s widget radius.
7. If the photo should sit behind the date or weather, turn on **Allow overlap** and send the photo to the back. The block on top receives the tap.

After you change the cell’s proportions, an orange dashed frame means the crop needs to be redone for the new shape. Stickers do not need that step. Several photos advance when the widget refreshes; reorder them with the arrows in the inspector.

**White box.** Sticker mode does not cut a subject out. A JPEG, or a PNG with a white background, keeps that background. Use a PNG that already has transparency, or switch back to **Photo**.

**Washed-out photo.** On a **Clear** or **Tinted** Home Screen, open the photo’s **Clear & tint** section. **Keep original colors** is the usual choice. **Tinted** and **Silhouette** recolor the photo with the system tint. The in-app preview does not show this until you turn on the preview’s clear/tint simulation, and that simulation is only a hint. The system also fades photos slightly in the clear style.

**Corners.** Anything painted outside the widget’s rounded rectangle is clipped by the system. The sticker’s **Allow overflow** stops at that same corner.

## Notification dot {#dot}

The dot (or the number capsule) is drawn by iWidget on a launcher icon. It is not the badge on the app’s own Home Screen icon. iWidget cannot read another app’s unread count. The count lives on this device: it is not part of the design, it does not sync, and it is not included when you export a widget. The same app on several blocks shares one count. The switch itself is listed under **[Open App](../blocks/#launchApp)**.

Turn on **Notification dot** in the block’s display settings. It is off by default, including on widgets you already placed.

| Block | Where |
|-------|--------|
| **Open App** | Next to **Show icon** and **Show name** |
| **Row**, **Orbit**, **Scatter** | The same switch. Each app in a slot has its own count |
| **Expansion Center**, **Edge Drawer** | A **Notification dot** group on the container, plus **Show a summary badge on a collapsed group** |
| Any other block whose tap is **Open a specific app** | The switch appears in the tap section. The footnote says the icon itself still needs a launch block |

A custom link with no app does not get a dot. **Shortcuts Launch** and **Liquid Glass Shortcuts Launch** are a different icon grid and do not use this dot. A Shortcuts board reuses a design from My Widgets, so launchers on that design keep their dots.

1. Turn the switch on, save, and choose that design in **Edit Widget → Layout**. **Preview position** draws a sample dot for this editing session only. It is not an unread count, and it does not appear on the Home Screen. Thumbnails and shared images omit the dot.
2. Open **Shortcuts → Automation → + → Personal**.
3. Choose **Notification**, then the one app. One automation is one app.
4. Turn on **Run Immediately**. Turn off **Notify When Run**, so a notification does not also announce that Shortcuts ran, and so iWidget is not brought forward.
5. Add the **Show App Notification Dot** action. On the Home Screen this Shortcut’s name is blank — search for the action, not for an app name.
6. In **Choose App**, pick the same app. The list is titled with the apps already placed on launch blocks. Save the design first; reopen the parameter if a new app is missing.

Repeat for each app. iWidget cannot create this personal automation for you, and it cannot be shared. The switch can be edited on Mac; the automation is created in Shortcuts on the iPhone.

**When it lights.** After that automation runs, the on-device count increases by one. A badge-only push that does not post a notification does not run it. Focus modes, and reading the message on another device, do not clear it either. The system may take several seconds, longer on Low Power Mode, and does not promise an instant redraw. The first change from zero asks for a refresh immediately.

**When it goes out.** The count for that app returns to zero everywhere it is drawn:

- Tap the icon on the widget. Opening the app from its own Home Screen icon does not clear the dot.
- A second automation: when that app opens, run **Clear App Notification Dot** for the same app.
- While a dot is showing, the inspector offers **Clear dot** (or **Clear unread**, with the total, in number mode).

For about 20 seconds after a clear, another **Show** is ignored, so a late notification automation does not relight a dot you just dismissed. **Set App Notification Number** writes a number directly. Zero clears, and it is not held back by those 20 seconds.

**Dot or number.** **Appearance** is **Dot only** (the default) or **Show number**. The number is how many times the automation ran on this device, not the real system badge. Set a clear-on-open automation if you use numbers. The cap reads `9+`, `99+`, or `999+` (default `99+`). Position, color, size, and weight are on the same block. If the icon is too small for digits, iWidget falls back to a dot.

**Burst refresh.** In number mode, **Refresh interval for repeated notifications** is also under **Settings → Desktop & editor → App launch**: 5, 15, 30 (recommended), 60, or 120 seconds. The first unread and a clear refresh immediately. Steps such as 1 → 2 → 3 are merged to that interval. Dot-only mode does not refresh again just to change a number. A shorter interval tracks a busy chat more closely and spends the system’s daily widget-refresh budget faster.

On Expansion Center and Edge Drawer the container switch is off by default. The collapsed-group summary follows that switch unless you set it separately, and it adds the counts of the distinct apps in the group.

## Transparent, tint, and liquid glass {#clear}

These are three different backgrounds.

**Clear.** In the editor, set the board background to **Clear**. The system wallpaper shows through. You do not need a screenshot for that. Import a Home Screen screenshot from **Settings → My Desktop** only when you want the in-app preview to line up with a photo on the wallpaper. The screenshot never becomes the widget’s background.

**Tinted.** The Home Screen’s tinted style recolors widgets. Blocks that should keep their own color can turn on **Keep original colors** where that block offers it (photos have their own section). The editor preview needs the clear/tint simulation to approximate it.

**Liquid glass** (iOS 26 / iPadOS 26 Home Screen) is not the same as Clear.

1. In the editor background page, choose **Liquid Glass**. On an older system the choice is kept and drawn as a solid color. Glass replaces the board’s background while it is shown; it does not rewrite the saved color.
2. Add iWidget’s **Liquid Glass** widget, choose the same design, and remove the plain board.
3. If you switch the design back to a solid, a gradient, clear, or a photo, place the plain widget again. The glass widget will not show the original background.

## Intercept taps {#tap}

**Intercept taps** on the Behavior page keeps empty space from opening iWidget. A block can still follow the board, pass the tap through, or do its own job (refresh, open a day, cycle a countdown). **Open App** ignores the board-wide intercept — otherwise the icon would do nothing.

If **Edit Widget** on the Home Screen has its own open or intercept choice, that choice wins. When you add an **Open App** block and the board is intercepting, iWidget turns the board intercept off so the icon still opens.

## Weather city {#weather}

To avoid location access, turn off **Use current location** and search for a city in **Settings → Weather**. The app and widgets then use that city.

One board can show more than one city. The settings city is **Follow the app default**. On a weather block, set **Weather location** to **Custom city** and search. Tapping that block on the Home Screen refreshes that city’s cache, not the others.

Weather needs a network when it refreshes. The calendar, the almanac, and the editor do not.

## Reading and the boss key {#reader}

The block is **[Desktop reading](../blocks/#reader)**. Under **Page turns and privacy**:

1. Turn on **Show the one-tap hide button (boss key)**.
2. Optionally **Pause listening while hidden**.
3. **While hidden, show**: **Blank**, **Book cover**, **Custom image**, **Custom disguise text**, or **Symbol**.
4. A book cover can be **Crop to fill**, **Fit**, **Soft frame**, or **Standing book**, with or without progress on the cover. A custom image has no standing-book option.
5. **Preview the hidden look** stays inside the editor.
6. **Mask when the device is locked** is separate. The system masks the block on the Lock Screen. The boss key is what you tap on the Home Screen to swap in a cover.

Reading progress can be **Shared across sizes for this book**. That shares the page, not the layout.

## Copy to another size {#sizes}

In **My Widgets**, designs can be grouped by size. Long-press a Home Screen design, choose **Copy as another size**, and pick the target. The confirmation offers **Show**. The original is unchanged.

Inside one design, each size can be arranged on its own. **Copy appearance** can target the other sizes. To move blocks onto a different design, copy them to the clipboard, open the other design, and paste.

## Shortcuts launch and Shortcuts boards {#shortcuts}

**Shortcuts Launch** (iOS 27) has two looks: **Shortcuts Launch** and **Liquid Glass Shortcuts Launch**.

1. Long-press the Home Screen → **+** → iWidget → one of those two, in small, medium, or large.
2. Edit the widget and reorder the **Shortcuts** list. Small holds 9, medium 12, large 16.
3. Build an icon treatment under **Shortcuts icons**: clear, solid, gradient, or a picture; grid and margin; **Keep original icon colors** for clear and tint. Then pick it under **Icon treatment**.

Use this when the icons are Shortcuts that should run in place. For real app icons, or for a calendar mixed with weather and a clock, use **Open App** on a normal board.

**Shortcuts board** and **Liquid Glass Shortcuts board** (iOS 27) are different again. They show any design from My Widgets, including calendars, weather, clocks, Expansion Center, and Edge Drawer.

1. On **Open App**, a row, orbit, or scatter, Expansion Center, Edge Drawer, or a tap set to **Open a specific app**, choose **Shortcut** and type the name exactly. **Try** runs it.
2. Add the widget in the design’s size: small, medium, large, or extra-large.
3. Edit the widget, choose the design, and bind the Shortcut with the same name. Matching ignores surrounding spaces and case. Ordinary app icons on the same board still open their apps. An unbound shortcut falls back to the original open action.

## Stacks, expansion, and drawers {#pages}

**Menu pages**, **Stack**, **Expansion Center**, and **Edge Drawer** each show one page at a time. Together they are limited to four on a board, and a page cannot contain another of them.

- **Stack** — your own pages; tap to change. When several widgets use one design, **Edit Widget → Stack page sync** can be **Shared** or a separate group. The page index stays on this device. It does not sync, and it is not in an export. Small and medium do not share an index. This is not the month grid’s page turn, and it is not the photo slideshow.
- **Expansion Center** and **Edge Drawer** — tap a group to open, tap the same group to close. Library examples include the aurora and sunset rings, and the forecast and daily drawers.
- **Allow overlap** stacks ordinary blocks in the same cells and orders them with **Layers**. It is not the paged stack.

**Scene · two columns** appears when you browse by size. It is not a member of a set, so the by-set view does not list it as one.

## Reminders, events, and radio {#live}

All three are Home Screen only.

- **[Reminders](../blocks/#reminders)** — allow access in the inspector, then tap the circle to complete. A completed item that is still listed can be tapped back. Choose the lists again on a new device. The items are not stored in the design or in iCloud.
- **[Events](../blocks/#calendarEvents)** — allow full calendar access, then choose calendars, including subscriptions and birthdays. The month grid can show the same events. Choose again on a new device. Titles are not stored in the design or in iCloud.
- **[Radio](../blocks/#radio)** — an HTTPS stream or a station list. Tap to listen inside iWidget. Opening the widget does not start playback. A shared design leaves the addresses out unless you include them. The inspector can pause playback.

Health blocks (steps, heart rate, blood oxygen, sleep) are authorized one by one in **Settings → Health**. Each one can stay off. Without a watch, heart rate, blood oxygen, and sleep may have nothing to show. If access was denied, turn the type back on in the system Health app under Sharing. Activity energy reads the latest sample already in Health.

Countdowns are edited in **Today → Countdowns**. If a block points at a countdown you deleted, it shows a placeholder until you pick another, or switch it to the next one.

## Lock Screen and Control Center {#lock}

**Lock Screen**

1. Switch the library to **Lock Screen** and add a set to My Widgets, or create one under **My Widgets → Lock Screen**. One design has its own arrangement for circular, rectangular, and inline.
2. Long-press the Lock Screen, add a widget, and choose **Lock Screen 1–10**. That slot already is the design; you do not pick it again.
3. When the ten slots are full, or you want the same design twice, add **Custom Lock Screen widget**.

The Lock Screen keeps light and dark and then follows the lock clock’s color. The whole widget has one tap, and the device unlocks first. Steps and health are masked while locked. Blocks that cannot be drawn on the Lock Screen are absent from the list.

**Control Center** needs iOS 18.

1. Switch the library to **Control Center**, or create one under **My Widgets → Control Center**. The two lines can be the lunar date, weather, a countdown, a greeting, a motto, or the battery. The tap can open an app, a URL, or a Shortcut, or start a call, a message, or FaceTime.
2. Open Control Center, tap **+**, **Add a Control**, and choose **iWidget 1–8**. Beyond eight, use **Custom button**.
3. The symbol, the two lines, and the tap are edited back in My Widgets.

Three controls stay available after a membership lapses: **Today’s lunar date**, **Refresh widgets**, and **Recent design**.

## When editing access ends {#member}

The first launch includes 7 days (168 hours) of editing on this device. It does not renew and it does not charge. Plans are monthly, annual, and lifetime; the tools are the same. Prices come from Apple. Details: [Membership](../membership/).

You can keep browsing, adding templates, importing, exporting, and using saved designs without a membership. Widgets stay up during the free period and an active membership. When that access ends, Home Screen boards, the Lock Screen, Shortcuts Launch, and Control Center buttons you designed show a lock that opens the membership page. Today’s lunar date, refresh, and the recent design do not lock.

A monthly or annual plan that is still set to renew keeps showing for about 36 hours after it expires. If renewal is already off, it does not. A billing problem shows an active membership with a deadline to update the Apple payment method. After an App Store account change, this device keeps a local grace period; when it ends, switch back and verify again, or buy for the account that is signed in now.

## iCloud {#icloud}

**Settings → Data → iCloud sync** is off until you turn it on. It syncs designs, photos, countdowns, and custom launch targets through your Apple ID. If two devices edit one design, the later save wins. A design you still have open waits until you close it. Unsaved drafts, app settings, and the weather cache are not uploaded. **Sync custom fonts** is its own switch.

## When it still looks wrong {#stuck}

- The widget shows an old design. **Edit Widget → Layout** and choose the saved one again. Adding a copy never silently replaces a widget that is already placed. After a design is deleted, open the app and follow the banner.
- The size does not match. A small layout belongs on a small widget.
- Weather, steps, or the notification dot are late. Pull to refresh in the app, or tap a **Refresh time** block. Low Power Mode and a spent refresh budget make this slower. The dot’s own timing is in [Notification dot](#dot).
- A sticker has a white rectangle. See [Fill the widget with a photo](#photo).
- The corners of a full-bleed photo are cut. That is the system widget radius. Keep the margin at none, and don’t rely on pixels in the extreme corners.
- Library numbers are sample data. The Home Screen uses this device’s data.
- Hidden blocks stay in the editor and are not drawn on the Home Screen.

[Blocks](../blocks/) · [FAQ](../faq/) · [URL Scheme](../url-scheme/) · [Membership](../membership/)

</section>
<section lang="zh-CN" markdown="1">

桌面已经放上小组件之后，真正会碰到的步骤都在这里。每一种积木自己的开关，写在 [积木](../blocks/)。

<h2 class="guide-nav-heading">本页目录</h2>

<table class="guide-nav-table">
<thead><tr><th>想做的事</th><th>什么时候来看</th></tr></thead>
<tbody>
<tr><td><a href="#zh-add">加到主屏幕</a></td><td>设计保存了，桌面上还是空的</td></tr>
<tr><td><a href="#zh-photo">照片铺满整块小组件</a></td><td>四周留白，或贴纸带着一块白底</td></tr>
<tr><td><a href="#zh-dot">通知红点</a></td><td>某个 App 来通知时，启动图标上亮一点</td></tr>
<tr><td><a href="#zh-clear">透明、色调、液态玻璃</a></td><td>要透出壁纸，或要一块玻璃底板</td></tr>
<tr><td><a href="#zh-tap">拦截跳转</a></td><td>看一眼的小组件老是打开 App</td></tr>
<tr><td><a href="#zh-weather">天气城市</a></td><td>同一块上要两个城市</td></tr>
<tr><td><a href="#zh-reader">桌面阅读和老板键</a></td><td>点一下，正文换成封面</td></tr>
<tr><td><a href="#zh-sizes">复制成其他尺寸</a></td><td>小号还想要一份中号或大号</td></tr>
<tr><td><a href="#zh-shortcuts">快捷启动和快捷指令看板</a></td><td>图标直接跑快捷指令，不先打开爱组件</td></tr>
<tr><td><a href="#zh-pages">叠层、展开中心、侧展抽屉</a></td><td>一块小组件里放好几页</td></tr>
<tr><td><a href="#zh-live">提醒、日程、电台</a></td><td>要授权，或要填播放地址</td></tr>
<tr><td><a href="#zh-lock">锁屏和控制中心</a></td><td>设计不只要放在主屏幕</td></tr>
<tr><td><a href="#zh-member">编辑权限结束后</a></td><td>小组件上出现一把锁</td></tr>
<tr><td><a href="#zh-icloud">iCloud</a></td><td>iPhone 和 Mac 用同一批设计</td></tr>
<tr><td><a href="#zh-stuck">还是不对的时候</a></td><td>刷新慢、圆角被裁、改完桌面没变</td></tr>
</tbody>
</table>

## 加到主屏幕 {#zh-add}

在 App 里保存，不会换掉已经放在主屏幕上的那一块。

1. 在组件库打开一套，点 **添加到我的组件**。也可以从空白看板开始。
2. 长按主屏幕，点 **+**，选 **爱组件**，再选尺寸。
3. 长按这块小组件，点 **编辑小组件**，在 **版式** 里选刚才保存的那一份。

小、中、大是同一份设计的三种排法，不是三块互不相干的小组件。支持的设备还有超大（iPhone 从 iOS 27 起；iPad 另有横版超大）。组件库只列出这台设备放得上去的尺寸。

## 照片铺满整块小组件 {#zh-photo}

积木名叫 **[照片](../blocks/#photoFrame)**。选 **照片** 时，画面会裁切并填满格子。选 **贴纸** 时，整张图完整显示，透明区域留空，并且可以伸出格子。

1. 把照片积木拉到盖住看板。检查器里是 **宽** 和 **高** 的格数。新放上的照片块已经不小，但不会自动占满整块。
2. **显示方式** 选 **照片**，**缩放方式** 选 **填充**。**适应** 会把整张图放进来；比例和格子不一致时，边上会留白。
3. **大小** 保持 100%。大于 100% 会在剪切形状里裁切，并跟着对齐方式走。小于 100% 会在形状里面留出一圈空。
4. 在 **遮罩** 里选 **圆角**。要接近整幅矩形，用直角预设，或把图片圆角收到 0。**内缩** 保持 0，否则照片会从边上缩进去。没有名叫「无」的遮罩。
5. 外观里把底框 **背景** 设为 **无**，底框样式设为 **无**，左右、上下内边距都设为 0。照片模式不会自动去掉底色，贴纸模式会。
6. 看板的行为页里，**组件边距** 选 **无边**，格子才会扩到系统留白的位置。边距已经很小的时候，四角仍会被系统圆角裁掉。
7. 照片要垫在日期或天气下面时，打开 **允许积木重叠**，再把照片 **置于底层**。点按会落在上面的那一块上。

改过宽高之后，如果出现橙色虚线框，需要按新的比例重新裁剪。贴纸不用这一步。多张照片在小组件刷新时轮流出现，顺序用检查器里的上下箭头调。

**白底。** 贴纸不会自动抠图。JPEG，或本身带白底的 PNG，白底会留下来。换一张已经透明的 PNG，或改回 **照片**。

**发灰、变淡。** 主屏幕用了 **透明** 或 **色调** 时，打开照片里的 **透明与色调**。通常选 **保留原色**。**跟随系统着色** 和 **剪影** 会把照片收成系统的颜色。App 里要打开预览上的「模拟透明与色调」才看得到示意，而且那只是示意。透明外观下，系统还会让照片略微变淡。

**四角。** 画出小组件圆角以外的部分，会被系统裁掉。贴纸的 **允许伸出边界** 也停在这道圆角上。

## 通知红点 {#zh-dot}

红点或数字胶囊是爱组件画在启动图标上的，不是那个 App 自己图标上的系统角标。爱组件读不到别的 App 的未读数。计数存在这台设备上：不进设计、不同步、导出组件时也不带走。同一个 App 出现在好几块、好几个尺寸上，共用这一份计数。开关写在 **[打开 App](../blocks/#launchApp)** 上。

在积木的显示设置里打开 **通知红点**。默认是关的，已经放在桌面上的也不会自己亮。

| 积木 | 开关在哪 |
|------|----------|
| **打开 App** | 和 **显示图标**、**显示名称** 在一起 |
| **一排启动**、**环形启动**、**自由启动** | 同一个开关。每个槽位里的 App 各自计数 |
| **展开中心**、**侧展抽屉** | 容器上的 **通知红点**，以及 **折叠分组显示汇总角标** |
| 点按被设成 **打开指定 App** 的其他积木 | 开关出现在点按那一段。脚注写明：要在桌面上看到图标，还是得加一块启动积木 |

没有对应 App 的自定义链接不会出现红点。**快捷启动** 和 **液态玻璃快捷启动** 是另一套图标，不用这颗红点。**快捷指令看板** 复用「我的组件」里的设计，那份设计上已经打开红点的图标会照常画。

1. 打开开关，保存，在 **编辑小组件 → 版式** 里选中这份设计。**预览位置** 只在这次编辑里画一个样例红点，用来看大小。它不是未读，也不会出现在桌面上。版式列表的小图和分享图都不画红点。
2. 打开 **快捷指令 → 自动化 → + → 个人**。
3. 触发器选 **通知**，再选那一个 App。一条自动化只对应一个 App。
4. 打开 **立即运行**。关掉 **运行时通知**，这样来消息时不会再弹「快捷指令已运行」，也不会把爱组件拉到前台。
5. 添加动作，搜索 **显示 App 通知红点**。在主屏幕上，这个快捷指令的名字是空白的，要搜动作，不要靠 App 名来找。
6. 在 **选择 App** 里选同一个 App。列表是已经放进启动积木的那些 App。先保存设计；新放进去的 App 如果没出现，把这个参数关掉再打开。

每个要提示的 App 都单独做一条。爱组件不能替你创建这种个人自动化，也不能把它分享出去。开关可以在 Mac 上打开；自动化要在 iPhone 的「快捷指令」里建。

**什么时候亮。** 那条自动化跑过之后，这台设备上的计数加 1。只改系统角标、并不弹出通知的推送，不会触发它。专注模式，或在另一台设备上读完，也不会把它清掉。系统可能要等几秒，低电量模式更慢，也不保证马上重画。从没有未读变成有，会立刻请求刷新。

**什么时候灭。** 这个 App 的计数归零，所有画着它的积木一起灭：

- 点小组件上的这个图标。从主屏幕它自己的图标打开，不会清掉红点。
- 再做一条自动化：打开该 App 时，运行 **清除 App 通知红点**，App 仍选同一个。
- 当前有红点时，检查器里会出现 **清除红点**。数字模式下是 **清除未读**，并带上总数。

清除之后大约 20 秒内，再收到「显示」会被忽略，避免人已经打开 App、通知自动化才晚到，红点又亮起来。**设置 App 通知数字** 直接写入数字，0 就是清除，并且不受这 20 秒限制。

**红点还是数字。** **显示方式** 是 **仅红点**（默认）或 **显示数字**。数字是这台设备上自动化触发的次数，不是系统里的真实角标。要用数字，就同时做一条打开 App 时清除的自动化。封顶是 `9+`、`99+` 或 `999+`，默认 `99+`。位置、颜色、大小和字重都在这块积木上。图标小到画不下数字时，会退回圆点。

**连着来很多条。** 数字模式下，**连续通知刷新间隔** 也可以在 **设置 → 桌面与编辑器 → App 启动** 里改：5 秒、15 秒、30 秒（推荐）、60 秒或 120 秒。第一次从未读变成有，以及清零，会马上请求刷新。1 变成 2、再变成 3，按这个间隔合并。只显示红点、不显示数字时，后面的加一不会为了改数字再去刷新。间隔越短越接近实时，群聊刷屏也越容易用完系统当天给小组件的刷新次数。

展开中心和侧展抽屉的容器开关默认关着。**折叠分组显示汇总角标** 在你没有单独设置时跟着这个开关，把组里不重复的 App 的计数加在一起。

## 透明、色调、液态玻璃 {#zh-clear}

这是三种不同的背景。

**透明。** 编辑器里把看板背景选成 **透明**，系统壁纸会直接透出来。为了透出壁纸，不需要截图。只有想在 App 里把预览和壁纸上的照片对齐时，才从 **设置 → 我的桌面** 导入一张主屏幕截图。截图不会变成小组件的背景。

**色调。** 主屏幕的色调外观会给小组件重新上色。希望保住自己颜色的积木，在提供这个开关的地方打开 **保留原色**（照片有自己的一段）。编辑器要打开透明与色调的模拟，才接近桌面上的样子。

**液态玻璃**（iOS 26 / iPadOS 26 的主屏幕）和透明不是同一步。

1. 在编辑器的背景页选 **液态玻璃**。更早的系统会保留这个选择，并改用纯色来画。玻璃只替换显示时的整板背景，不改已经保存的底色。
2. 添加爱组件的 **液态玻璃** 小组件，版式选同一份设计，再去掉原来的普通看板。
3. 如果设计改回纯色、渐变、透明或照片，要换回普通看板。玻璃入口不会显示原来的背景。

## 拦截跳转 {#zh-tap}

行为页的 **拦截跳转** 让空白处不再打开爱组件。某一块仍可以跟随整页、让点按穿过去，或做自己的事（刷新、打开某一天、切换倒数）。**打开 App** 不受整页拦截影响，否则点图标没有反应。

如果主屏幕的 **编辑小组件** 里单独选了打开或拦截，以那一项为准。加入 **打开 App** 时，若整页正开着拦截，爱组件会把整页拦截关掉，好让图标仍然打得开。

## 天气城市 {#zh-weather}

不想打开定位时，关掉 **使用当前位置**，在 **设置 → 天气** 里搜索并选定城市。App 和小组件都用这座城市。

一块看板上可以有不止一座城市。设置里的是 **跟随 App 默认**。在某一块天气积木上，把 **天气位置** 设为 **自定义城市** 再搜索。在主屏幕上点这一块，刷新的是它自己的城市，不是旁边那块。

天气刷新时需要网络。日历、黄历和编辑器不需要。

## 桌面阅读和老板键 {#zh-reader}

积木名叫 **[桌面阅读](../blocks/#reader)**。在 **翻页热区与隐私** 里：

1. 打开 **显示一键隐藏按钮（老板键）**。
2. 可以再开 **隐藏时同时暂停听书**。
3. **隐藏时显示样式**：**完全空白**、**书本封面**、**自定义图片**、**自定义伪装文案** 或 **符号图标**。
4. 书本封面还可以选 **铺满裁切**、**完整显示**、**柔光装帧** 或 **立体书本**，以及封面上要不要阅读进度。自定义图片没有立体书本。
5. **预览隐藏效果** 只在编辑器里。
6. **锁定设备时打码隐藏** 是另一项。锁定时由系统打码。老板键是你在主屏幕上点一下，把正文换成封面。

阅读进度可以 **按书本跨尺寸共享**。共享的是读到哪，不是排版。

## 复制成其他尺寸 {#zh-sizes}

**我的组件** 可以按尺寸整理。长按一份主屏幕设计，选 **复制为其他尺寸**，再选目标尺寸。完成后可以 **去查看**。原来那份不动。

同一份设计里，各个尺寸可以分开排。复制外观时，也可以同步到其他尺寸。要搬到另一份设计上，先复制到剪贴板，打开那一份再粘贴。

## 快捷启动和快捷指令看板 {#zh-shortcuts}

**快捷启动**（iOS 27）有两种外观：**快捷启动** 和 **液态玻璃快捷启动**。

1. 长按主屏幕 → **+** → 爱组件 → 选其中一种，尺寸用小、中或大。
2. 编辑小组件，在 **快捷指令** 列表里增删、拖动排序。小号最多 9 个，中号 12 个，大号 16 个。
3. 在 **快捷启动图标** 里做方案：透明、纯色、渐变或图片，网格和边距，以及透明或色调下的 **保留图标原色**。再到 **图标方案** 里选用。

图标本身就是快捷指令、并且希望点了就跑的时候，用这一套。要 App 原来的图标，或要把日历、天气、时钟放在同一块上，用普通看板上的 **打开 App**。

**快捷指令看板** 和 **液态玻璃快捷指令看板**（iOS 27）是另外一对。它们显示「我的组件」里的任意一份设计，日历、天气、时钟、展开中心、侧展抽屉都可以在里面。

1. 在 **打开 App**、一排、环形、自由启动、展开中心、侧展抽屉，或点按设为 **打开指定 App** 的地方，选择 **快捷指令**，把名字填准确。可以点 **试运行**。
2. 按设计的尺寸添加小、中、大或超大。
3. 编辑小组件，选中设计，并在 **绑定的快捷指令** 里选同名的那一条。配对时忽略首尾空格，也不区分大小写。同一块上看板上的普通 App 图标仍照常打开。没有绑定的项，退回原来的打开方式。

## 叠层、展开中心、侧展抽屉 {#zh-pages}

**菜单分页**、**叠层**、**展开中心** 和 **侧展抽屉** 一次只显示当前页。这四种加起来，一块板上最多四个，页里面不能再套一层。

- **叠层** — 自己的好几页，点按切换。好几块小组件用同一份设计时，在 **编辑小组件 → 叠层翻页同步** 里选 **共享**，或各自一组。页码只在这台设备上，不同步，也不进导出的文件。小号和中号不共用页码。这和月历翻页、照片轮播不是一回事。
- **展开中心** 和 **侧展抽屉** — 点分组展开，再点同一分组收起。组件库里有极光快捷环、落霞快捷环、晴雨抽屉和日用抽屉。
- **允许积木重叠** 是普通积木叠在同一格里，再用 **图层** 排上下。它不是分页的叠层。

**随景 · 双栏** 只在按尺寸浏览时出现。它不属于任何一套，所以按套浏览不会把它当成一套。

## 提醒、日程、电台 {#zh-live}

三块都只在主屏幕。

- **[提醒事项](../blocks/#reminders)** — 在检查器里授权，点圆点即可完成。还留在列表里的已完成事项，可以点回来。换一台设备要重新选清单。事项本身不写进设计，也不进 iCloud。
- **[日程](../blocks/#calendarEvents)** — 授权「完全访问」后，选择要显示的日历，含订阅和生日。月历格子也可以显示同一批。换设备后要重选。标题不写进设计，也不进 iCloud。
- **[电台](../blocks/#radio)** — 填 HTTPS 播放地址，或一份电台列表。点按后在爱组件里收听。打开小组件时不会自动播放。分享设计时，默认不带这些地址，除非你选择带上。检查器里可以暂停。

健康类积木（步数、心率、血氧、睡眠）在 **设置 → 健康数据** 里逐项授权，每一项都可以不授权。没有手表时，心率、血氧和睡眠可能没有可读的记录。如果曾经拒绝，到系统「健康 → 共享 → App」里再打开对应项目。活动能量读的是健康 App 里已经有的最近一条。

倒数在 **今日 → 倒数日** 里改。积木如果还指着一条已经删掉的倒数，会显示占位，直到你改选另一条，或改成最近的一条。

## 锁屏和控制中心 {#zh-lock}

**锁屏**

1. 组件库顶部切到 **锁屏**，把一套加到我的；或在 **我的 → 锁屏** 里新建。同一份设计可以分别排圆形、长方形和单行。
2. 长按锁屏，添加小组件，选 **锁屏 1…10**。这个位置已经是那份设计，不用再选一次。
3. 十个位置用完了，或同一份想再放一次，添加 **自选锁屏组件**。

锁屏只取明暗，颜色跟着锁屏时钟。整块只有一个点按，点按后需要先解锁。步数和健康在锁定时打码。放不进锁屏的积木，不会出现在列表里。

**控制中心** 需要 iOS 18。

1. 组件库顶部切到 **控制中心**，或在 **我的 → 控制中心** 新建。两行字可以是农历、天气、倒数、时段问候、今日格言或电量。点按可以打开 App、网址或快捷指令，也可以打电话、发信息或 FaceTime。
2. 滑出控制中心，点 **+**，再点 **添加控制**，选 **爱组件 1…8**。超过八个，用 **自定义按钮**。
3. 图标、两行字和点按目标，回到「我的」里改。

会员结束后仍然可用的三个是：**今日农历**、**刷新组件**、**最近设计**。

## 编辑权限结束后 {#zh-member}

第一次打开起，这台设备可以编辑 7 天（168 小时）。到期不自动续期，也不会自动扣费。方案是月度、年度和永久，编辑工具相同。价格以 Apple 显示的为准。说明见 [会员](../membership/)。

没有会员也可以浏览组件库、添加模板、导入、导出，并继续使用已保存的设计。免费体验和会员有效期间，小组件保持可用。这段时间结束后，主屏幕看板、锁屏、快捷启动，以及你自己设计的控制中心按钮会盖上锁，点按打开会员页。今日农历、刷新组件和最近设计不锁。

仍会自动续订的月度或年度，过期后大约再显示 36 小时。已经关掉续订的，不再保留。付款出问题时，会员仍然有效，并给出更新 Apple 付款信息的截止时间。换过 App Store 账号后，这台设备有一段本机保护期；结束后，切回原来的账号再验证，或为当前登录的账号单独购买。

## iCloud {#zh-icloud}

**设置 → 数据 → iCloud 同步设计** 默认关着，打开才同步。通过你的 Apple ID 同步设计、照片、倒数日和自定义启动目标。两台设备改同一份时，较新的那次保存为准。正在编辑的设计，等你关掉后再采用云端的更新。未保存的草稿、App 设置和天气缓存不会上传。**同步自定义字体** 是单独的开关。

## 还是不对的时候 {#zh-stuck}

- 小组件还是旧设计。再到 **编辑小组件 → 版式** 里选一次。新添加的副本不会悄悄换掉已经放好的那一块。设计被删掉之后，打开 App，按提示重新选。
- 尺寸不一致。小号的排法要放在小号小组件上。
- 天气、步数或红点来得慢。在 App 里下拉刷新，或点一块 **刷新时间**。低电量，或当天的刷新次数用得差不多时，会更慢。红点自己的时间见 [通知红点](#zh-dot)。
- 贴纸有一块白。见 [照片铺满整块小组件](#zh-photo)。
- 铺满的照片四角被切掉。那是系统小组件的圆角。边距用无边，也不要指望最外角上的像素还在。
- 组件库里的数字有时是示例。主屏幕用的是这台设备上的数据。
- 隐藏的积木留在编辑器里，桌面上不画。

[积木](../blocks/) · [常见问题](../faq/) · [URL Scheme](../url-scheme/) · [会员](../membership/)

</section>

<section lang="zh-TW" markdown="1">

桌面已經放上小工具之後，真正會碰到的步驟都在這裡。每一種積木自己的開關，寫在 [積木](../blocks/)。

<h2 class="guide-nav-heading">本頁目錄</h2>

<table class="guide-nav-table">
<thead><tr><th>想做的事</th><th>什麼時候來看</th></tr></thead>
<tbody>
<tr><td><a href="#tw-add">加到主螢幕</a></td><td>設計儲存了，桌面上還是空的</td></tr>
<tr><td><a href="#tw-photo">照片鋪滿整塊小工具</a></td><td>四周留白，或貼紙帶著一塊白底</td></tr>
<tr><td><a href="#tw-dot">通知紅點</a></td><td>某個 App 來通知時，啟動圖示上亮一點</td></tr>
<tr><td><a href="#tw-clear">透明、色調、液態玻璃</a></td><td>要透出桌布，或要一塊玻璃底板</td></tr>
<tr><td><a href="#tw-tap">攔截跳轉</a></td><td>看一眼的小工具老是開啟 App</td></tr>
<tr><td><a href="#tw-weather">天氣城市</a></td><td>同一塊上要兩個城市</td></tr>
<tr><td><a href="#tw-reader">桌面閱讀和老闆鍵</a></td><td>點一下，正文換成封面</td></tr>
<tr><td><a href="#tw-sizes">複製成其他尺寸</a></td><td>小號還想要一份中號或大號</td></tr>
<tr><td><a href="#tw-shortcuts">快捷啟動和快捷指令看板</a></td><td>圖示直接跑快捷指令，不先開啟愛組件</td></tr>
<tr><td><a href="#tw-pages">疊層、展開中心、側展抽屜</a></td><td>一塊小工具裡放好幾頁</td></tr>
<tr><td><a href="#tw-live">提醒、日程、電台</a></td><td>要授權，或要填播放地址</td></tr>
<tr><td><a href="#tw-lock">鎖定畫面和控制中心</a></td><td>設計不只要放在主螢幕</td></tr>
<tr><td><a href="#tw-member">編輯許可權結束後</a></td><td>小工具上出現一把鎖</td></tr>
<tr><td><a href="#tw-icloud">iCloud</a></td><td>iPhone 和 Mac 用同一批設計</td></tr>
<tr><td><a href="#tw-stuck">還是不對的時候</a></td><td>重新整理慢、圓角被裁、改完桌面沒變</td></tr>
</tbody>
</table>

## 加到主螢幕 {#tw-add}

在 App 裡儲存，不會換掉已經放在主螢幕上的那一塊。

1. 在組件庫開啟一套，點 **添加到我的組件**。也可以從空白看板開始。
2. 長按主螢幕，點 **+**，選 **愛組件**，再選尺寸。
3. 長按這塊小工具，點 **編輯小工具**，在 **版式** 裡選剛才儲存的那一份。

小、中、大是同一份設計的三種排法，不是三塊互不相干的小工具。支援的裝置還有超大（iPhone 從 iOS 27 起；iPad 另有橫版超大）。組件庫只列出這臺裝置放得上去的尺寸。

## 照片鋪滿整塊小工具 {#tw-photo}

積木名叫 **[照片](../blocks/#photoFrame)**。選 **照片** 時，畫面會裁切並填滿格子。選 **貼紙** 時，整張圖完整顯示，透明區域留空，並且可以伸出格子。

1. 把照片積木拉到蓋住看板。檢查器裡是 **寬** 和 **高** 的格數。新放上的照片塊已經不小，但不會自動佔滿整塊。
2. **顯示方式** 選 **照片**，**縮放方式** 選 **填充**。**適應** 會把整張圖放進來；比例和格子不一致時，邊上會留白。
3. **大小** 保持 100%。大於 100% 會在剪下形狀裡裁切，並跟著對齊方式走。小於 100% 會在形狀裡面留出一圈空。
4. 在 **遮罩** 裡選 **圓角**。要接近整幅矩形，用直角預設，或把圖片圓角收到 0。**內縮** 保持 0，否則照片會從邊上縮排去。沒有名叫「無」的遮罩。
5. 外觀裡把底框 **背景** 設為 **無**，底框樣式設為 **無**，左右、上下內邊距都設為 0。照片模式不會自動去掉底色，貼紙模式會。
6. 看板的行為頁裡，**組件邊距** 選 **無邊**，格子才會擴到系統留白的位置。邊距已經很小的時候，四角仍會被系統圓角裁掉。
7. 照片要墊在日期或天氣下面時，開啟 **允許積木重疊**，再把照片 **置於底層**。點按會落在上面的那一塊上。

改過寬高之後，如果出現橙色虛線框，需要按新的比例重新裁剪。貼紙不用這一步。多張照片在小工具重新整理時輪流出現，順序用檢查器裡的上下箭頭調。

**白底。** 貼紙不會自動摳圖。JPEG，或本身帶白底的 PNG，白底會留下來。換一張已經透明的 PNG，或改回 **照片**。

**發灰、變淡。** 主螢幕用了 **透明** 或 **色調** 時，開啟照片裡的 **透明與色調**。通常選 **保留原色**。**跟隨系統著色** 和 **剪影** 會把照片收成系統的顏色。App 裡要開啟預覽上的「模擬透明與色調」才看得到示意，而且那只是示意。透明外觀下，系統還會讓照片略微變淡。

**四角。** 畫出小工具圓角以外的部分，會被系統裁掉。貼紙的 **允許伸出邊界** 也停在這道圓角上。

## 通知紅點 {#tw-dot}

紅點或數字膠囊是愛組件畫在啟動圖示上的，不是那個 App 自己圖示上的系統角標。愛組件讀不到別的 App 的未讀數。計數存在這臺裝置上：不進設計、不同步、匯出小工具時也不帶走。同一個 App 出現在好幾塊、好幾個尺寸上，共用這一份計數。開關寫在 **[打開 App](../blocks/#launchApp)** 上。

在積木的顯示設定裡開啟 **通知紅點**。預設是關的，已經放在桌面上的也不會自己亮。

| 積木 | 開關在哪 |
|------|----------|
| **開啟 App** | 和 **顯示圖示**、**顯示名稱** 在一起 |
| **一排啟動**、**環形啟動**、**自由啟動** | 同一個開關。每個槽位裡的 App 各自計數 |
| **展開中心**、**側展抽屜** | 容器上的 **通知紅點**，以及 **摺疊分組顯示彙總角標** |
| 點按被設成 **開啟指定 App** 的其他積木 | 開關出現在點按那一段。腳註寫明：要在桌面上看到圖示，還是得加一塊啟動積木 |

沒有對應 App 的自定義連結不會出現紅點。**快捷啟動** 和 **液態玻璃快捷啟動** 是另一套圖示，不用這顆紅點。**快捷指令看板** 複用「我的組件」裡的設計，那份設計上已經開啟紅點的圖示會照常畫。

1. 開啟開關，儲存，在 **編輯小工具 → 版式** 裡選中這份設計。**預覽位置** 只在這次編輯裡畫一個樣例紅點，用來看大小。它不是未讀，也不會出現在桌面上。版式列表的小圖和分享圖都不畫紅點。
2. 開啟 **快捷指令 → 自動化 → + → 個人**。
3. 觸發器選 **通知**，再選那一個 App。一條自動化只對應一個 App。
4. 開啟 **立即執行**。關掉 **執行時通知**，這樣來訊息時不會再彈「快捷指令已執行」，也不會把愛組件拉到前臺。
5. 新增動作，搜尋 **顯示 App 通知紅點**。在主螢幕上，這個快捷指令的名字是空白的，要搜動作，不要靠 App 名來找。
6. 在 **選擇 App** 裡選同一個 App。列表是已經放進啟動積木的那些 App。先儲存設計；新放進去的 App 如果沒出現，把這個引數關掉再開啟。

每個要提示的 App 都單獨做一條。愛組件不能替你建立這種個人自動化，也不能把它分享出去。開關可以在 Mac 上開啟；自動化要在 iPhone 的「快捷指令」裡建。

**什麼時候亮。** 那條自動化跑過之後，這臺裝置上的計數加 1。只改系統角標、並不彈出通知的推送，不會觸發它。專注模式，或在另一臺裝置上讀完，也不會把它清掉。系統可能要等幾秒，低電量模式更慢，也不保證馬上重畫。從沒有未讀變成有，會立刻請求重新整理。

**什麼時候滅。** 這個 App 的計數歸零，所有畫著它的積木一起滅：

- 點小工具上的這個圖示。從主螢幕它自己的圖示開啟，不會清掉紅點。
- 再做一條自動化：開啟該 App 時，執行 **清除 App 通知紅點**，App 仍選同一個。
- 當前有紅點時，檢查器裡會出現 **清除紅點**。數字模式下是 **清除未讀**，並帶上總數。

清除之後大約 20 秒內，再收到「顯示」會被忽略，避免人已經開啟 App、通知自動化才晚到，紅點又亮起來。**設定 App 通知數字** 直接寫入數字，0 就是清除，並且不受這 20 秒限制。

**紅點還是數字。** **顯示方式** 是 **僅紅點**（預設）或 **顯示數字**。數字是這臺裝置上自動化觸發的次數，不是系統裡的真實角標。要用數字，就同時做一條開啟 App 時清除的自動化。封頂是 `9+`、`99+` 或 `999+`，預設 `99+`。位置、顏色、大小和字重都在這塊積木上。圖示小到畫不下數字時，會退回圓點。

**連著來很多條。** 數字模式下，**連續通知重新整理間隔** 也可以在 **設定 → 桌面與編輯器 → App 啟動** 裡改：5 秒、15 秒、30 秒（推薦）、60 秒或 120 秒。第一次從未讀變成有，以及清零，會馬上請求重新整理。1 變成 2、再變成 3，按這個間隔合併。只顯示紅點、不顯示數字時，後面的加一不會為了改數字再去重新整理。間隔越短越接近實時，群聊刷屏也越容易用完系統當天給小工具的重新整理次數。

展開中心和側展抽屜的容器開關預設關著。**摺疊分組顯示彙總角標** 在你沒有單獨設定時跟著這個開關，把組裡不重複的 App 的計數加在一起。

## 透明、色調、液態玻璃 {#tw-clear}

這是三種不同的背景。

**透明。** 編輯器裡把看板背景選成 **透明**，系統桌布會直接透出來。為了透出桌布，不需要截圖。只有想在 App 裡把預覽和桌布上的照片對齊時，才從 **設定 → 我的桌面** 匯入一張主螢幕截圖。截圖不會變成小工具的背景。

**色調。** 主螢幕的色調外觀會給小工具重新上色。希望保住自己顏色的積木，在提供這個開關的地方開啟 **保留原色**（照片有自己的一段）。編輯器要開啟透明與色調的模擬，才接近桌面上的樣子。

**液態玻璃**（iOS 26 / iPadOS 26 的主螢幕）和透明不是同一步。

1. 在編輯器的背景頁選 **液態玻璃**。更早的系統會保留這個選擇，並改用純色來畫。玻璃只替換顯示時的整板背景，不改已經儲存的底色。
2. 新增愛組件的 **液態玻璃** 小工具，版式選同一份設計，再去掉原來的普通看板。
3. 如果設計改回純色、漸變、透明或照片，要換回普通看板。玻璃入口不會顯示原來的背景。

## 攔截跳轉 {#tw-tap}

行為頁的 **攔截跳轉** 讓空白處不再開啟愛組件。某一塊仍可以跟隨整頁、讓點按穿過去，或做自己的事（重新整理、開啟某一天、切換倒數）。**開啟 App** 不受整頁攔截影響，否則點圖示沒有反應。

如果主螢幕的 **編輯小工具** 裡單獨選了開啟或攔截，以那一項為準。加入 **開啟 App** 時，若整頁正開著攔截，愛組件會把整頁攔截關掉，好讓圖示仍然打得開。

## 天氣城市 {#tw-weather}

不想開啟定位時，關掉 **使用當前位置**，在 **設定 → 天氣** 裡搜尋並選定城市。App 和小工具都用這座城市。

一塊看板上可以有不止一座城市。設定裡的是 **跟隨 App 預設**。在某一塊天氣積木上，把 **天氣位置** 設為 **自定義城市** 再搜尋。在主螢幕上點這一塊，重新整理的是它自己的城市，不是旁邊那塊。

天氣重新整理時需要網路。日曆、黃曆和編輯器不需要。

## 桌面閱讀和老闆鍵 {#tw-reader}

積木名叫 **[桌面閱讀](../blocks/#reader)**。在 **翻頁熱區與隱私** 裡：

1. 開啟 **顯示一鍵隱藏按鈕（老闆鍵）**。
2. 可以再開 **隱藏時同時暫停聽書**。
3. **隱藏時顯示樣式**：**完全空白**、**書本封面**、**自定義圖片**、**自定義偽裝文案** 或 **符號圖示**。
4. 書本封面還可以選 **鋪滿裁切**、**完整顯示**、**柔光裝幀** 或 **立體書本**，以及封面上要不要閱讀進度。自定義圖片沒有立體書本。
5. **預覽隱藏效果** 只在編輯器裡。
6. **鎖定裝置時打碼隱藏** 是另一項。鎖定時由系統打碼。老闆鍵是你在主螢幕上點一下，把正文換成封面。

閱讀進度可以 **按書本跨尺寸共享**。共享的是讀到哪，不是排版。

## 複製成其他尺寸 {#tw-sizes}

**我的組件** 可以按尺寸整理。長按一份主螢幕設計，選 **複製為其他尺寸**，再選目標尺寸。完成後可以 **去檢視**。原來那份不動。

同一份設計裡，各個尺寸可以分開排。複製外觀時，也可以同步到其他尺寸。要搬到另一份設計上，先複製到剪貼簿，開啟那一份再貼上。

## 快捷啟動和快捷指令看板 {#tw-shortcuts}

**快捷啟動**（iOS 27）有兩種外觀：**快捷啟動** 和 **液態玻璃快捷啟動**。

1. 長按主螢幕 → **+** → 愛組件 → 選其中一種，尺寸用小、中或大。
2. 編輯小工具，在 **快捷指令** 列表裡增刪、拖動排序。小號最多 9 個，中號 12 個，大號 16 個。
3. 在 **快捷啟動圖示** 裡做方案：透明、純色、漸變或圖片，網格和邊距，以及透明或色調下的 **保留圖示原色**。再到 **圖示方案** 裡選用。

圖示本身就是快捷指令、並且希望點了就跑的時候，用這一套。要 App 原來的圖示，或要把日曆、天氣、時鐘放在同一塊上，用普通看板上的 **開啟 App**。

**快捷指令看板** 和 **液態玻璃快捷指令看板**（iOS 27）是另外一對。它們顯示「我的組件」裡的任意一份設計，日曆、天氣、時鐘、展開中心、側展抽屜都可以在裡面。

1. 在 **開啟 App**、一排、環形、自由啟動、展開中心、側展抽屜，或點按設為 **開啟指定 App** 的地方，選擇 **快捷指令**，把名字填準確。可以點 **試執行**。
2. 按設計的尺寸新增小、中、大或超大。
3. 編輯小工具，選中設計，並在 **繫結的快捷指令** 裡選同名的那一條。配對時忽略首尾空格，也不區分大小寫。同一塊上看板上的普通 App 圖示仍照常開啟。沒有繫結的項，退回原來的開啟方式。

## 疊層、展開中心、側展抽屜 {#tw-pages}

**選單分頁**、**疊層**、**展開中心** 和 **側展抽屜** 一次只顯示當前頁。這四種加起來，一塊板上最多四個，頁裡面不能再套一層。

- **疊層** — 自己的好幾頁，點按切換。好幾塊小工具用同一份設計時，在 **編輯小工具 → 疊層翻頁同步** 裡選 **共享**，或各自一組。頁碼只在這臺裝置上，不同步，也不進匯出的檔案。小號和中號不共用頁碼。這和月曆翻頁、照片輪播不是一回事。
- **展開中心** 和 **側展抽屜** — 點分組展開，再點同一分組收起。組件庫裡有極光快捷環、落霞快捷環、晴雨抽屜和日用抽屜。
- **允許積木重疊** 是普通積木疊在同一格里，再用 **圖層** 排上下。它不是分頁的疊層。

**隨景 · 雙欄** 只在按尺寸瀏覽時出現。它不屬於任何一套，所以按套瀏覽不會把它當成一套。

## 提醒、日程、電台 {#tw-live}

三塊都只在主螢幕。

- **[提醒事項](../blocks/#reminders)** — 在檢查器裡授權，點圓點即可完成。還留在列表裡的已完成事項，可以點回來。換一臺裝置要重新選清單。事項本身不寫進設計，也不進 iCloud。
- **[日程](../blocks/#calendarEvents)** — 授權「完全訪問」後，選擇要顯示的日曆，含訂閱和生日。月曆格子也可以顯示同一批。換裝置後要重選。標題不寫進設計，也不進 iCloud。
- **[電台](../blocks/#radio)** — 填 HTTPS 播放地址，或一份電台列表。點按後在愛組件裡收聽。開啟小工具時不會自動播放。分享設計時，預設不帶這些地址，除非你選擇帶上。檢查器裡可以暫停。

健康類積木（步數、心率、血氧、睡眠）在 **設定 → 健康資料** 裡逐項授權，每一項都可以不授權。沒有手錶時，心率、血氧和睡眠可能沒有可讀的記錄。如果曾經拒絕，到系統「健康 → 共享 → App」裡再開啟對應專案。活動能量讀的是健康 App 裡已經有的最近一條。

倒數在 **今日 → 倒數日** 裡改。積木如果還指著一條已經刪掉的倒數，會顯示佔位，直到你改選另一條，或改成最近的一條。

## 鎖定畫面和控制中心 {#tw-lock}

**鎖定畫面**

1. 組件庫頂部切到 **鎖定畫面**，把一套加到我的；或在 **我的 → 鎖定畫面** 裡新建。同一份設計可以分別排圓形、長方形和單行。
2. 長按鎖定畫面，新增小工具，選 **鎖定畫面 1…10**。這個位置已經是那份設計，不用再選一次。
3. 十個位置用完了，或同一份想再放一次，新增 **自選鎖定畫面組件**。

鎖定畫面只取明暗，顏色跟著鎖定畫面時鐘。整塊只有一個點按，點按後需要先解鎖。步數和健康在鎖定時打碼。放不進鎖定畫面的積木，不會出現在列表裡。

**控制中心** 需要 iOS 18。

1. 組件庫頂部切到 **控制中心**，或在 **我的 → 控制中心** 新建。兩行字可以是農曆、天氣、倒數、時段問候、今日格言或電量。點按可以開啟 App、網址或快捷指令，也可以打電話、發資訊或 FaceTime。
2. 滑出控制中心，點 **+**，再點 **新增控制**，選 **愛組件 1…8**。超過八個，用 **自定義按鈕**。
3. 圖示、兩行字和點按目標，回到「我的」裡改。

會員結束後仍然可用的三個是：**今日農曆**、**刷新工具**、**最近設計**。

## 編輯許可權結束後 {#tw-member}

第一次開啟起，這臺裝置可以編輯 7 天（168 小時）。到期不自動續期，也不會自動扣費。方案是月度、年度和永久，編輯工具相同。價格以 Apple 顯示的為準。說明見 [會員](../membership/)。

沒有會員也可以瀏覽組件庫、新增模板、匯入、匯出，並繼續使用已儲存的設計。免費體驗和會員有效期間，小工具保持可用。這段時間結束後，主螢幕看板、鎖定畫面、快捷啟動，以及你自己設計的控制中心按鈕會蓋上鎖，點按開啟會員頁。今日農曆、刷新工具和最近設計不鎖。

仍會自動續訂的月度或年度，過期後大約再顯示 36 小時。已經關掉續訂的，不再保留。付款出問題時，會員仍然有效，並給出更新 Apple 付款資訊的截止時間。換過 App Store 賬號後，這臺裝置有一段本機保護期；結束後，切回原來的賬號再驗證，或為當前登入的賬號單獨購買。

## iCloud {#tw-icloud}

**設定 → 資料 → iCloud 同步設計** 預設關著，開啟才同步。透過你的 Apple ID 同步設計、照片、倒數日和自定義啟動目標。兩臺裝置改同一份時，較新的那次儲存為準。正在編輯的設計，等你關掉後再採用雲端的更新。未儲存的草稿、App 設定和天氣快取不會上傳。**同步自定義字型** 是單獨的開關。

## 還是不對的時候 {#tw-stuck}

- 小工具還是舊設計。再到 **編輯小工具 → 版式** 裡選一次。新添加的副本不會悄悄換掉已經放好的那一塊。設計被刪掉之後，開啟 App，按提示重新選。
- 尺寸不一致。小號的排法要放在小號小工具上。
- 天氣、步數或紅點來得慢。在 App 裡下拉重新整理，或點一塊 **重新整理時間**。低電量，或當天的重新整理次數用得差不多時，會更慢。紅點自己的時間見 [通知紅點](#tw-dot)。
- 貼紙有一塊白。見 [照片鋪滿整塊小工具](#tw-photo)。
- 鋪滿的照片四角被切掉。那是系統小工具的圓角。邊距用無邊，也不要指望最外角上的畫素還在。
- 組件庫裡的數字有時是示例。主螢幕用的是這臺裝置上的資料。
- 隱藏的積木留在編輯器裡，桌面上不畫。

[積木](../blocks/) · [常見問題](../faq/) · [URL Scheme](../url-scheme/) · [會員](../membership/)

</section>
