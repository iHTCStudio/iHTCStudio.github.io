---
layout: doc
title: iWidget — FAQ
app_id: iWidget
doc_title_en: Frequently Asked Questions
doc_title_zh_cn: 常见问题
doc_title_zh_tw: 常見問題
description: FAQ for iWidget — 107 design sets, 107 blocks, editor, transparent widgets, photos, launchers, membership, iCloud, weather, and Siri.
---

<section lang="en" markdown="1">

### Is iWidget a calendar app?

No. iWidget is a **DIY widget studio**. Calendar, weather, photos, and launchers are **blocks** you place on a grid. **Today** is a convenient dashboard; Home Screen widgets use **saved designs** from **My Widgets**.

### How is iWidget different from iCalendar?

Different product, interface, and widget style. iWidget focuses on **layout**, **wallpaper tint**, **transparent slots**, and **tap shield**. Calendar tables share lineage for lunar accuracy, but the apps are separate on the App Store.

### How many designs and blocks are there?

**107** design sets and **107** addable block types. Browse the library by set or by size. Extra-large sizes appear on supported devices. The same set can be saved as multiple copies for different wallpapers. Settings for each block: [Blocks](../blocks/).

### How do I make a photo fill the widget?

Resize the Photo block to the whole board, set display to **Photo** and scale to **Fill**, then clear the panel and the widget margin. Stickers do not crop, and they keep a white background if the file has one. Steps: [Guide](../guide/#photo).

### Is the launcher dot the system badge?

No. iWidget draws it on a launch block. It counts notification automations on this device, not the unread badge of the other app. Steps: [Guide](../guide/#dot).

### Why is My Widgets empty after the first launch?

That is expected. The first-run guide no longer seeds default copies. Add a set from **Widget Library**, or start from a blank canvas in the editor.

### How do I add a Home Screen widget?

1. Save a design in **My Widgets**.
2. Long-press the Home Screen → **＋** → search **iWidget**.
3. Pick a size that matches the design.
4. **Edit Widget** → choose that saved design.

Full steps: **Settings → Help → Add widgets**.

### Does iWidget have extra-large widgets?

Yes, on supported devices: portrait extra-large on iPhone, landscape extra-large on iPad and Mac. The library only lists sizes this device can use.

### Why doesn’t my widget show the design I expect?

- The widget size must match the design (a small board belongs on a small widget).
- After deleting a design, an old widget may still point to it — open the app for the stale-design banner and pick again in **Edit Widget**.
- Adding a new copy never silently replaces a widget already on the Home Screen. Choose the design explicitly.

### What is tap shield?

When **intercept taps** is on, tapping the widget **does not** open the app — useful for wallpaper-style boards. Turn it off in the editor **Behavior** page if you want the tap to open iWidget.

### How do transparent widgets work?

Capture light and dark **Home Screen screenshots**, crop **per slot**, and enable a transparent background. Screenshots affect in-app preview only; the system draws the real wallpaper. See **Add widgets** in Help. iPad can preview landscape and portrait separately.

### Can I add photos and app launchers?

Yes. Photo blocks support crop, rotate, masks, and stickers. Launch blocks can be a single app, a row, a ring, or a free layout. Opening depends on the app, the link, and the system.

### How do I share or import a design?

Export a `.iwidget` file or an offline QR code from **My Widgets**. Import from Files, a scan, or `iwidget://import`. You preview first, then save as a **new** design.

### Does iWidget work offline?

**Yes** for calendar, almanac, editor, and rendering. **Weather** needs a network when refreshing. Holiday adjustments may update when online.

### Do I need an account?

**No.** Optional **iCloud** uses your Apple ID through CloudKit — not an iHTC Studio account.

### What does iCloud sync?

Design files and cropped wallpaper assets in a private CloudKit zone. Off by default. Turning it off stops sync; local files remain until you delete them.

### How do notifications work?

All **local** — up to **48**, looking about three weeks ahead. Calendar types default to 20:00 the evening before; countdowns default to 09:00 on the day. Toggle types in **Settings → Notifications**.

### Which languages are supported?

**Settings → Appearance → Language:** System, 简体中文, 繁體中文, English. The in-app language can differ from the system language.

### How do Siri and Shortcuts work?

Suggested phrases include *“Today’s lunar in iWidget”* and *“Next festival in iWidget”*. Add the **Workday** intent in Shortcuts for a specific date. URLs: [URL Scheme](../url-scheme).

### Does iWidget collect personal data?

No. See the [Privacy Policy](../privacy): iHTC Studio does not collect data. Weather, Health, and location are used only when you turn those features on. Health access is read-only.

### Is the app free?

Download is free. The full editor is available for **7 days (168 hours)** from first use, without subscribing and without an automatic charge. Then choose monthly, annual, or lifetime membership. You can still browse the library, add templates, import, export, and use saved designs without a membership. Widgets stay available during the free experience and an active membership; when that access ends they pause until you become a member. Details: [Membership](../membership) · [Terms](../terms)

### Is iWidget on the App Store?

Yes — [Download on the App Store](https://apps.apple.com/app/id6817595772). Contact [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com) for support.

### Still need help?

[AppleOSer@gmail.com](mailto:AppleOSer@gmail.com) — typically within 48 hours.

</section>
<section lang="zh-CN" markdown="1">

### 爱组件是日历 App 吗？

不是。爱组件是 **DIY 小组件设计工坊**。日历、天气、照片和启动入口都是网格上的 **积木**。**今日** 是便捷总览；主屏小组件使用 **我的组件** 里 **已保存的设计**。

### 和爱日历有什么区别？

不同产品、界面与组件风格。爱组件侧重 **排版**、**壁纸调色**、**透明槽位** 与 **误触拦截**。农历算法同源，但 App Store 上是独立应用。

### 现在有多少套设计和积木？

**107** 套设计，**107** 种可添加积木。组件库可按套或按尺寸浏览。支持的设备另有超大尺寸。同一套可存成多份，分别适配不同壁纸。每种积木的设置见 [积木](../blocks/)。

### 照片怎样铺满小组件？

把照片积木拉满格子，显示方式选 **照片**，缩放选 **填充**，再把底框和组件边距设为无。贴纸不会裁切填满，文件本身有白底就会留下白底。步骤见 [教程](../guide/#zh-photo)。

### 启动图标上的红点是系统角标吗？

不是。它由爱组件画在启动积木上，计的是这台设备上「收到通知」自动化跑过的次数，不是另一个 App 的未读角标。步骤见 [教程](../guide/#zh-dot)。

### 第一次打开后，「我的组件」为什么是空的？

这是预期行为。首次引导不再自动放入默认副本。请从 **组件库** 添加一套，或在编辑器从空白画布开始。

### 如何添加主屏小组件？

1. 在 **我的组件** 保存设计。
2. 长按主屏 → **＋** → 搜索「爱组件」。
3. 选择与设计匹配的尺寸。
4. **编辑小组件** → 选择该设计。

完整步骤：**设置 → 帮助 → 添加小组件**。

### 有超大尺寸吗？

有。支持的设备上，iPhone 可使用竖版超大，iPad 与 Mac 可使用横版超大。组件库只列出本机可用的尺寸。

### 小组件显示不对怎么办？

- 尺寸须与设计一致（小号看板对应小号组件）。
- 删除设计后，旧组件可能仍指向它 — 打开 App 查看失效横幅，并在 **编辑小组件** 里重选。
- 新添加的副本不会悄悄替换已经放在主屏上的组件，需要你明确选择。

### 什么是误触拦截？

设计开启 **拦截跳转** 时，点按小组件 **不会** 打开 App，适合纯壁纸看板。若希望点按打开爱组件，到编辑器 **行为** 页关闭即可。

### 透明小组件怎么用？

截取浅色与深色 **主屏幕截图**，**按槽位裁切**，并启用透明底。截图只影响 App 内预览，真实壁纸由系统绘制。详见帮助中的 **添加小组件**。iPad 可分别预览横屏与竖屏。

### 可以放照片和启动 App 吗？

可以。照片框支持裁切、旋转、遮罩与贴纸。启动积木可以是单个 App、一排、环形或自由排列。能否打开取决于目标 App、链接和系统。

### 如何分享或导入设计？

在 **我的组件** 导出 `.iwidget` 文件或离线二维码。可从文件、扫码或 `iwidget://import` 导入。先预览，再存成 **新的** 设计。

### 能否离线使用？

**农历、黄历、编辑器与渲染** 可离线。**天气** 刷新需要联网。调休安排可能在联网时更新。

### 需要账号吗？

**不需要。** 可选 **iCloud** 走 Apple CloudKit，不是爱火腿肠工作室账号。

### iCloud 同步什么？

设计文件与裁切壁纸（私有 CloudKit 区域）。默认关闭；关闭后停止同步，本机文件仍保留直至删除。

### 通知如何工作？

全部为 **本地通知**，最多 **48** 条，约看未来三周。日历类默认前一天 20:00，倒数日默认当天 09:00。在 **设置 → 通知** 按类型开关。

### 支持哪些语言？

**设置 → 外观 → 语言**：跟随系统、简体中文、繁体中文、English。应用内语言可以和系统语言不同。

### Siri 与快捷指令？

建议短语如「爱组件 今天农历」「爱组件 下一个节日」。**是否上班** 需在快捷指令里单独添加。URL 见 [URL Scheme 说明](../url-scheme)。

### 会收集个人数据吗？

不会。见 [隐私政策](../privacy)：爱火腿肠工作室不收集数据；天气、健康与定位仅在你启用相关功能时使用。健康权限为只读。

### 应用免费吗？

免费下载。首次使用起可连续 **7 天（168 小时）** 体验完整编辑，无需提前订阅，也不会自动扣费。之后可选择月度、年度或永久会员。未购买会员仍可浏览组件库、添加模板、导入导出并使用已保存设计。体验期和会员有效时桌面组件保持显示；到期后会暂停，开通后恢复。详见 [会员说明](../membership) · [使用条款](../terms)

### 是否已上架 App Store？

是的 — [在 App Store 下载](https://apps.apple.com/app/id6817595772)。支持问题可联系 [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)。

### 仍需帮助？

[AppleOSer@gmail.com](mailto:AppleOSer@gmail.com) — 通常 48 小时内回复。

</section>
<section lang="zh-TW" markdown="1">

### 愛組件是日曆 App 嗎？

不是。愛組件是 **DIY 小工具設計工坊**。日曆、天氣、照片和啟動入口都是網格上的 **積木**。**今日** 是便捷總覽；主畫面小工具使用 **我的組件** 裡 **已儲存的設計**。

### 和愛日曆有什麼區別？

不同產品、介面與組件風格。愛組件側重 **排版**、**桌布調色**、**透明槽位** 與 **誤觸攔截**。農曆演算法同源，但 App Store 上是獨立 App。

### 現在有多少套設計和積木？

**107** 套設計，**107** 種可加入積木。組件庫可按套或按尺寸瀏覽。支援的裝置另有超大尺寸。同一套可存成多份，分別適配不同桌布。每種積木的設定見 [積木](../blocks/)。

### 照片怎樣鋪滿小工具？

把照片積木拉滿格子，顯示方式選 **照片**，縮放選 **填充**，再把底框和組件邊距設為無。貼紙不會裁切填滿，檔案本身有白底就會留下白底。步驟見 [教程](../guide/#tw-photo)。

### 啟動圖示上的紅點是系統角標嗎？

不是。它由愛組件畫在啟動積木上，計的是這台裝置上「收到通知」自動化跑過的次數，不是另一個 App 的未讀角標。步驟見 [教程](../guide/#tw-dot)。

### 第一次打開後，「我的組件」為什麼是空的？

這是預期行為。首次引導不再自動放入預設副本。請從 **組件庫** 加入一套，或在編輯器從空白畫布開始。

### 如何加入主畫面小工具？

1. 在 **我的組件** 儲存設計。
2. 長按主畫面 → **＋** → 搜尋「愛組件」。
3. 選擇與設計匹配的尺寸。
4. **編輯小工具** → 選擇該設計。

完整步驟：**設定 → 幫助 → 加入小工具**。

### 有超大尺寸嗎？

有。支援的裝置上，iPhone 可使用直向超大，iPad 與 Mac 可使用橫向超大。組件庫只列出本機可用的尺寸。

### 小工具顯示不對怎麼辦？

- 尺寸須與設計一致（小號看板對應小號組件）。
- 刪除設計後，舊組件可能仍指向它 — 打開 App 查看失效橫幅，並在 **編輯小工具** 裡重選。
- 新加入的副本不會悄悄替換已經放在主畫面上的組件，需要你明確選擇。

### 什麼是誤觸攔截？

設計開啟 **攔截跳轉** 時，點按小工具 **不會** 打開 App，適合純桌布看板。若希望點按打開愛組件，到編輯器 **行為** 頁關閉即可。

### 透明小工具怎麼用？

擷取淺色與深色 **主畫面截圖**，**依槽位裁切**，並啟用透明底。截圖只影響 App 內預覽，真實桌布由系統繪製。詳見幫助中的 **加入小工具**。iPad 可分別預覽橫向與直向。

### 可以放照片和啟動 App 嗎？

可以。照片框支援裁切、旋轉、遮罩與貼紙。啟動積木可以是單個 App、一排、環形或自由排列。能否打開取決於目標 App、連結和系統。

### 如何分享或匯入設計？

在 **我的組件** 匯出 `.iwidget` 檔或離線 QR。可從檔案、掃碼或 `iwidget://import` 匯入。先預覽，再存成 **新的** 設計。

### 能否離線使用？

**農曆、黃曆、編輯器與渲染** 可離線。**天氣** 重新整理需要連線。調休安排可能在連線時更新。

### 需要帳號嗎？

**不需要。** 可選 **iCloud** 走 Apple CloudKit，不是愛火腿腸工作室帳號。

### iCloud 同步什麼？

設計檔與裁切桌布（私有 CloudKit 區域）。預設關閉；關閉後停止同步，本機檔仍保留直至刪除。

### 通知如何工作？

全部為 **本機通知**，最多 **48** 條，約看未來三週。日曆類預設前一天 20:00，倒數日預設當天 09:00。在 **設定 → 通知** 按類型開關。

### 支援哪些語言？

**設定 → 外觀 → 語言**：跟隨系統、簡體中文、繁體中文、English。應用內語言可以和系統語言不同。

### Siri 與捷徑？

建議短語如「愛組件 今天農曆」「愛組件 下一個節日」。**是否上班** 需在捷徑裡單獨加入。URL 見 [URL Scheme 說明](../url-scheme)。

### 會收集個人資料嗎？

不會。見 [隱私政策](../privacy)：愛火腿腸工作室不收集資料；天氣、健康與定位僅在你啟用相關功能時使用。健康權限為唯讀。

### 應用免費嗎？

免費下載。首次使用起可連續 **7 天（168 小時）** 體驗完整編輯，無需預先訂閱，也不會自動扣款。之後可選擇月度、年度或永久會員。未購買會員仍可瀏覽組件庫、加入範本、匯入匯出並使用已儲存設計。體驗期和會員有效時桌面組件保持顯示；到期後會暫停，開通後恢復。詳見 [會員說明](../membership) · [使用條款](../terms)

### 是否已上架 App Store？

是的 — [在 App Store 下載](https://apps.apple.com/app/id6817595772)。支援問題可聯繫 [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)。

### 仍需幫助？

[AppleOSer@gmail.com](mailto:AppleOSer@gmail.com) — 通常 48 小時內回覆。

</section>
<section lang="ja" markdown="1">

### iWidget はカレンダーアプリですか？

いいえ。**DIY ウィジェットスタジオ**です。カレンダーや天気はグリッド上の **ブロック**。ホーム画面は **マイウィジェット** の保存デザインを使います。

### セットとブロックはいくつ？

**107** セット、**107** 種類。対応端末では超大サイズもあります。初回起動後、**マイウィジェット**が空なのは仕様です。

### ウィジェットの追加は？

保存 → ホーム画面長押し → **＋** → **iWidget** → サイズ → **ウィジェットを編集**。詳しくは **設定 → ヘルプ**。

### 透明・写真・起動・共有

スロット別に壁紙をクロップ。写真／ステッカーとアプリ起動ブロックあり。`.iwidget` またはオフライン QR で共有。`iwidget://import` で読み込み。

### オフライン・アカウント・通知

暦とエディタはオフライン。天気の更新はネット。アカウント不要。iCloud は任意。通知はローカル最大 48。言語はアプリ内で切替。

### 無料ですか？

ダウンロードは無料。**7 日間（168 時間）**編集を体験し、自動課金はありません。その後、月額・年額・買い切り。体験終了後、ウィジェットは一時停止し、メンバーになると再開します。[メンバーシップ](../membership) · [利用規約](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
<section lang="ko" markdown="1">

### iWidget은 캘린더 앱인가요?

아니요. **DIY 위젯 스튜디오**입니다. 캘린더와 날씨는 그리드 **블록**. 홈 화면은 **내 위젯**의 저장된 디자인을 씁니다.

### 세트와 블록은 몇 개인가요?

**107**세트, **107**종. 지원 기기에는 특대 크기가 있습니다. 첫 실행 후 **내 위젯**이 비어 있는 것은 정상입니다.

### 위젯은 어떻게 추가하나요?

저장 → 홈 화면 길게 누르기 → **＋** → **iWidget** → 크기 → **위젯 편집**. 자세한 내용은 **설정 → 도움말**.

### 투명·사진·실행·공유

슬롯별 배경 크롭. 사진/스티커와 앱 실행 블록. `.iwidget` 또는 오프라인 QR로 공유. `iwidget://import`로 가져오기.

### 오프라인·계정·알림

달력과 편집기는 오프라인. 날씨 새로고침은 네트워크. 계정 불필요. iCloud는 선택. 알림은 로컬 최대 48. 앱 언어를 따로 둘 수 있습니다.

### 무료인가요?

다운로드는 무료. **7일(168시간)** 편집 체험, 자동 결제 없음. 이후 월간·연간·평생. 자격이 끝나면 위젯이 일시 정지되며 멤버십 후 다시 표시됩니다. [멤버십](../membership) · [이용 약관](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
<section lang="ru" markdown="1">

### iWidget — это календарь?

Нет. Это **DIY-студия виджетов**. Календарь и погода — **блоки**. Экран «Домой» берёт макеты из **Моих виджетов**.

### Сколько наборов и блоков?

**107** набора, **107** типов. Сверхбольшой размер на поддерживаемых устройствах. После первого запуска **Мои виджеты** пусты — так задумано.

### Как добавить виджет?

Сохраните → долгое нажатие → **＋** → **iWidget** → размер → **Изменить виджет**. Подробности: **Настройки → Справка**.

### Прозрачность, фото, ярлыки, обмен

Обои по слоту. Фото/стикеры и ярлыки приложений. Обмен `.iwidget` или офлайн-QR. Импорт через `iwidget://import`.

### Офлайн, аккаунт, уведомления

Календарь и редактор офлайн. Погода — при сети. Аккаунт не нужен. iCloud по желанию. Локальные уведомления до 48. Язык приложения можно выбрать отдельно.

### Приложение бесплатное?

Загрузка да. Редактор **7 дней (168 часов)** без подписки и автосписания. Затем месяц, год или навсегда. По окончании доступа виджеты приостанавливаются и снова включаются после оформления. [Членство](../membership) · [Условия](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
<section lang="th" markdown="1">

### iWidget เป็นแอปปฏิทินหรือไม่?

ไม่ใช่ เป็น **สตูดิโอวิดเจ็ต DIY** ปฏิทินและอากาศคือ **บล็อก** หน้าโฮมใช้ดีไซน์จาก **วิดเจ็ตของฉัน**

### มีกี่ชุดและกี่บล็อก?

**107** ชุด **107** ชนิด ขนาดใหญ่พิเศษบนเครื่องที่รองรับ หลังเปิดครั้งแรก **วิดเจ็ตของฉัน** ว่างโดยตั้งใจ

### เพิ่มวิดเจ็ตอย่างไร?

บันทึก → กดค้างหน้าโฮม → **＋** → **iWidget** → ขนาด → **แก้ไขวิดเจ็ต** รายละเอียดใน **การตั้งค่า → วิธีใช้**

### โปร่งใส รูป ทางลัด และการแชร์

ครอปวอลเปเปอร์รายช่อง มีบล็อกรูป/สติกเกอร์และทางลัดแอป แชร์ `.iwidget` หรือ QR ออฟไลน์ นำเข้าด้วย `iwidget://import`

### ออฟไลน์ บัญชี การแจ้งเตือน

ปฏิทินและตัวแก้ไขใช้ออฟไลน์ได้ อากาศต้องมีเน็ต ไม่ต้องมีบัญชี iCloud เป็นตัวเลือก การแจ้งเตือนในเครื่องสูงสุด 48 ภาษาในแอปแยกจากระบบได้

### แอปฟรีหรือไม่?

ดาวน์โหลดฟรี ใช้ตัวแก้ไข **7 วัน (168 ชั่วโมง)** โดยไม่สมัครและไม่ตัดบัตรอัตโนมัติ จากนั้นรายเดือน รายปี หรือตลอดชีพ เมื่อสิทธิ์หมดวิดเจ็ตจะหยุดชั่วคราว เปิดสมาชิกแล้วจึงกลับมา [สมาชิก](../membership) · [ข้อกำหนด](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
<section lang="de" markdown="1">

### Ist iWidget ein Kalender?

Nein. Es ist ein **DIY-Widget-Studio**. Kalender und Wetter sind **Blöcke**. Home-Widgets nutzen gespeicherte Designs aus **Meine Widgets**.

### Wie viele Sets und Blöcke?

**107** Sets, **107** Arten. Extra-groß auf unterstützten Geräten. Nach dem Start bleibt **Meine Widgets** absichtlich leer.

### Widget hinzufügen?

Speichern → Home gedrückt halten → **＋** → **iWidget** → Größe → **Widget bearbeiten**. Details: **Einstellungen → Hilfe**.

### Transparent, Fotos, Starter, Teilen

Wallpaper pro Slot. Foto-/Sticker- und Startblöcke. Teilen als `.iwidget` oder Offline-QR. Import über `iwidget://import`.

### Offline, Konto, Mitteilungen

Kalender und Editor offline. Wetter-Update braucht Netz. Kein Konto. iCloud optional. Lokale Mitteilungen bis 48. App-Sprache unabhängig.

### Ist die App kostenlos?

Download ja. Editor **7 Tage (168 Stunden)** ohne Abo und ohne automatische Abbuchung. Danach Monat, Jahr oder lebenslang. Endet der Zugang, pausieren Widgets und laufen nach dem Beitritt wieder. [Mitgliedschaft](../membership) · [Bedingungen](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
<section lang="fr" markdown="1">

### iWidget est-il un calendrier ?

Non. C’est un **studio de widgets DIY**. Calendrier et météo sont des **blocs**. L’écran d’accueil utilise les designs de **Mes widgets**.

### Combien de jeux et de blocs ?

**107** jeux, **107** types. Extra-large sur les appareils pris en charge. Après le premier lancement, **Mes widgets** reste vide — c’est voulu.

### Ajouter un widget ?

Enregistrer → appui long → **＋** → **iWidget** → taille → **Modifier le widget**. Détails : **Réglages → Aide**.

### Transparent, photos, lanceurs, partage

Fond par emplacement. Photos / stickers et lanceurs. Partage `.iwidget` ou QR hors ligne. Import via `iwidget://import`.

### Hors ligne, compte, notifications

Calendrier et éditeur hors ligne. Météo en ligne. Pas de compte. iCloud optionnel. Notifications locales jusqu’à 48. Langue de l’app indépendante.

### L’app est-elle gratuite ?

Téléchargement oui. Éditeur **7 jours (168 heures)** sans abonnement ni prélèvement automatique. Ensuite mensuel, annuel ou à vie. À la fin de l’accès, les widgets se mettent en pause et reprennent après l’achat. [Adhésion](../membership) · [Conditions](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
<section lang="tr" markdown="1">

### iWidget bir takvim uygulaması mı?

Hayır. Bir **DIY widget stüdyosudur**. Takvim ve hava **bloklardır**. Ana ekran, **Widget’larım** içindeki kayıtlı tasarımları kullanır.

### Kaç set ve blok var?

**107** set, **107** tür. Desteklenen cihazlarda ekstra büyük. İlk açılıştan sonra **Widget’larım** bilinçli olarak boş kalır.

### Widget nasıl eklenir?

Kaydedin → Ana ekrana basılı tutun → **＋** → **iWidget** → boyut → **Widget’ı düzenle**. Ayrıntı: **Ayarlar → Yardım**.

### Şeffaflık, fotoğraf, kısayol, paylaşım

Yuva başına duvar kâğıdı. Fotoğraf/çıkartma ve uygulama kısayolu. `.iwidget` veya çevrimdışı QR ile paylaşın. `iwidget://import` ile içe aktarın.

### Çevrimdışı, hesap, bildirimler

Takvim ve düzenleyici çevrimdışı çalışır. Hava için ağ gerekir. Hesap yok. iCloud isteğe bağlı. Yerel bildirim en fazla 48. Uygulama dili sistemden ayrı olabilir.

### Uygulama ücretsiz mi?

İndirme ücretsiz. Düzenleyici **7 gün (168 saat)** abonelik ve otomatik ücret olmadan. Sonra aylık, yıllık veya ömür boyu. Erişim bitince widget’lar duraklar, üye olunca yeniden çalışır. [Üyelik](../membership) · [Koşullar](../terms)

[App Store](https://apps.apple.com/app/id6817595772) · [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

</section>
