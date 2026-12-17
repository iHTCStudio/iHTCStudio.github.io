---
layout: app
title: iLinux — Support
app_id: iLinux
description: 1650+ offline shell commands for Linux, CMD/Batch and PowerShell on iPhone, iPad and Mac — cross-platform equivalents, iCloud sync, daily quiz and widgets.
---

<section lang="en" markdown="1">

iLinux is a privacy-first, fully offline **shell command reference and learning app** for **Linux**, **Windows CMD/Batch**, and **PowerShell** — on **iPhone, iPad and Mac**. Browse **1650+** commands per content language, read Markdown documentation, compare cross-platform equivalents, take daily quizzes scoped to each shell library, and track favourites, learning status and wrong answers. Core libraries work **without any account**; optional **iCloud sync** keeps progress aligned across your Apple devices.

> **Important:** iLinux is a local reference and learning companion. It helps you look up and study shell commands on your devices. **It does not connect to or execute commands on a real terminal, remote server or any other machine.**

## Getting Started

1. Open iLinux. Use the **Shell platform** menu in the toolbar (terminal icon) to choose **Linux**, **CMD/Batch** or **PowerShell**.
2. Browse commands from **Commands**, or switch to **Categories** for topic-based exploration. On **Mac**, pick a section from the **sidebar** instead of bottom tabs.
3. Open any command to read its summary, full Markdown documentation, and **cross-platform equivalents** (when available).
4. Go to **Daily Quiz** to practise with today's quiz set for the **current shell platform**.
5. Press **⌘F** (or tap the magnifier on iOS) to search by command name or description.
6. Star a command to add it to **Favourites**; set **learning status** (Unlearned / Learned / Mastered) from the detail page or list actions.
7. Open **Settings** to customise theme, language (iOS/iPad), list/grid layout, favourites scope, **iCloud sync**, widget shell library (iOS/iPad), and Home Screen shortcuts (iOS/iPad).

## Command Libraries

Each content language (English, Simplified Chinese, Traditional Chinese) ships three offline libraries:

| Shell platform | Commands | Categories |
|----------------|----------|------------|
| **Linux** | 1050 | 14 |
| **CMD / Batch** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **Total** | **1650+** | per platform |

Switch libraries from the toolbar on **Commands**, **Categories** or **Daily Quiz**. Your choice persists and drives search, categories, quiz questions and (on iOS/iPad) widget content.

### Linux categories (14)

| # | Category |
|---|----------|
| 1 | File Management |
| 2 | File Transfer |
| 3 | File Editor |
| 4 | File Compression |
| 5 | System Management |
| 6 | System Settings |
| 7 | Network Communication |
| 8 | Disk Management |
| 9 | Disk Maintenance |
| 10 | Email and Usenet |
| 11 | Cloud & Containers |
| 12 | Security & Audit |
| 13 | Monitoring & Observability |
| 14 | Development Tools |

Windows **CMD** and **PowerShell** libraries use their own category sets (10 categories each).

## Features

### Cross-Platform Equivalents

**100+ equivalent groups** link Linux, CMD and PowerShell commands — for example `ls` ↔ `dir` ↔ `Get-ChildItem`. The **Equivalents** bar on command detail pages lets you jump to another platform in one tap or click.

### Commands

- **A–Z Index** — Optional **Favourites** and **Recent** sections (toggle in Settings).
- **List & Grid Views** — **1–6 columns on iPhone**, **1–8 on iPad and Mac** (each device remembers independently).
- **Quick Filters** — All, Favourites, Recent, Unlearned.
- **Full-Text Search** — Within the current shell library; results update as you type.
- **Command Detail** — Summary + Markdown with syntax highlighting, one-tap copy of a code block (the prompt is left out), and a table of contents; **600+ deepened Windows CMD & PowerShell articles** (1.7+) with examples and notes.
- **Doc feedback** — **Feedback this command doc** from the share menu (or primary action when an article is missing) to help improve a specific entry.
- **Learning Status** — Unlearned / Learned / Mastered.
- **Share** — Export a **Markdown file** or **styled PNG share card**.

### Daily Quiz

- Daily quiz set **scoped to the active shell platform**.
- **Match Summary** and **Match Option Meaning** question types.
- **Random Refresh** and **Perfect Streak** (per platform).
- Wrong answers saved to the **Wrong Answer Book**.

### Learning Progress & iCloud Sync

- **Favourites** with **scope** (all platforms vs current platform only).
- **Recent**, **learning status**, and **wrong-answer records**.
- **iCloud Sync** (optional, Settings → Learning stats): when signed into the same Apple ID, syncs **favourites**, **quiz progress**, **theme**, and **display preferences** (language, shell platform, favourites scope, list/grid) across **iPhone, iPad and Mac**. Conflicts merge automatically (e.g. favourites union). Disable per device without affecting others. Requires iCloud; command libraries remain fully offline.

### macOS Desktop Experience

Native **macOS 13.0+** app (not Mac Catalyst):

- **Sidebar shell** — Commands, Categories, Daily Quiz and Settings in a `NavigationSplitView` layout.
- **Window sizing** — minimum **900×560**, default **1100×720**; resizable desktop window.
- **Extended keyboard shortcuts** — **⌘,** Settings; **⌘[** / **Esc** back; **⌘← / ⌘→** previous/next category; quiz keys **1–4**, **⌘R** reshuffle, **Return** next question.
- **System Settings-style toggles** and desktop-optimised sheets.
- **Share** via the macOS share picker; **feedback** via `mailto:` or your mail client.

**Mac limitations (by design):** Home Screen **widgets**, **Home Screen quick actions**, and **alternate app icons** are **iOS/iPad only**. Settings shows a notice — configure widgets on iPhone or iPad.

### iPhone & iPad

- **Tab bar** navigation (Commands / Categories / Quiz / Settings).
- **5 Home Screen & Lock Screen widgets** with configurable shell library and Daily Command shuffle (iOS 17+).
- **Home Screen quick actions** — up to 4 from 7 options.
- **6 app icons** — default plus 5 alternates.
- **Haptic feedback** on key actions.

### URL Scheme

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### Themes & Language

- **15 colour presets** + **custom accent**; Light / Dark / System.
- **UI & content language:** English, 简体中文, 繁體中文, or System — picker in **Settings → Language** on **iOS/iPad**; preference **syncs to Mac via iCloud** when enabled.

## System Requirements

| Platform | Minimum | Notes |
|----------|---------|-------|
| iPhone / iPad | iOS 16.0+ | Widgets require iOS 17.0+ |
| Mac | macOS 13.0+ | Native sidebar app; no widgets |
| Search auto-focus (⌘F) | iOS 17.0+ / macOS 14.0+ | Earlier OS opens search; manual focus may be needed |

## Keyboard Shortcuts

**All platforms (iPad keyboard & Mac menu):**

| Shortcut | Action |
|----------|--------|
| ⌘F | Open search |
| ⌘1 | Commands |
| ⌘2 | Categories |
| ⌘3 | Daily Quiz |
| ⌘4 | Settings |

**Mac only:**

| Shortcut | Action |
|----------|--------|
| ⌘, | Settings |
| ⌘[ / Esc | Back |
| ⌘← / ⌘→ | Previous / next category |
| 1–4 | Select quiz answer |
| ⌘R | Reshuffle quiz |
| Return | Next quiz question (after answering) |

## Contact Us

- **In-App:** Settings → Send Feedback
- **Email:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[FAQ](faq) · [URL Scheme](url-scheme) · [Privacy Policy](privacy)

</section>
<section lang="zh-CN" markdown="1">

爱 Linux 是一款隐私优先、完全离线的 **Shell 命令参考与学习应用**，覆盖 **Linux**、**Windows CMD/Batch** 与 **PowerShell**——支持 **iPhone、iPad 与 Mac**。每种内容语言内置 **1650+** 条命令，可阅读 Markdown 文档、对照跨平台等效命令、按 Shell 库做每日测验，并跟踪收藏与学习进度。命令库**无需账号**即可使用；可选 **iCloud 同步**在 Apple 设备间对齐进度。

> **重要说明：** 爱 Linux 是本地命令参考与学习工具。**不会**连接真实终端、远程服务器或其它设备，**也不会**执行任何命令。

## 快速上手

1. 打开应用，在工具栏 **Shell 平台**菜单中选择 **Linux**、**CMD/Batch** 或 **PowerShell**。
2. 在**命令**或**分类**中浏览；**Mac** 上通过**侧边栏**切换，而非底部标签。
3. 打开命令查看摘要、Markdown 文档与**跨平台等效命令**。
4. 进入**每日测验**，练习当前 Shell 库的今日题集。
5. **⌘F** 或放大镜搜索。
6. 星标**收藏**，设置**学习状态**（未学 / 已学 / 熟练）。
7. 在**设置**中自定义主题、语言（iOS/iPad）、布局、收藏范围、**iCloud 同步**、小组件库（iOS/iPad）与主屏快捷方式（iOS/iPad）。

## 命令库

| Shell 平台 | 命令数 | 分类数 |
|------------|--------|--------|
| **Linux** | 1050 | 14 |
| **CMD / Batch** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **合计** | **1650+** | 各平台独立 |

### Linux 分类（14 个）

文件管理、文件传输、文本处理、备份压缩、系统管理、系统设置、网络通讯、磁盘管理、磁盘维护、电子邮件与新闻组、云原生与容器、安全与审计、监控与可观测、开发与构建。Windows CMD / PowerShell 各有 10 个独立分类。

## 功能特性

### 跨平台等效命令

**100+ 组等效对照**（如 `ls` ↔ `dir` ↔ `Get-ChildItem`），详情页**等效命令**栏一键跳转。

### 命令浏览

A–Z 索引、列表/网格（**iPhone 1–6 列**、**iPad / Mac 1–8 列**）、快速筛选、全文搜索、学习状态。**命令详情**为 Markdown 语法高亮，代码块可以一键复制（去掉提示符），并有章节目录；**600+ 篇加深的 Windows CMD / PowerShell 详解**（1.7+）。分享菜单提供 **「反馈此命令说明」**（某条说明缺失时为主按钮）。

### 每日测验

按 Shell 平台独立出题；两种题型；随机刷新；**满分连胜**；错题本。

### 学习记录与 iCloud 同步

收藏（含**全部 / 仅当前平台**范围）、最近、学习状态、错题本。**iCloud 同步**（设置 → 学习统计）：登录同一 Apple ID 后，**收藏、测验进度、主题、显示偏好**（语言、Shell 平台、收藏范围、列表/网格）在 **iPhone、iPad、Mac** 间同步，冲突自动合并（如收藏取并集）。可单设备关闭，不影响其它设备。命令库本身仍完全离线。

### macOS 桌面体验

原生 **macOS 13.0+** 应用（非 Mac Catalyst）：

- **侧边栏**布局（命令 / 分类 / 测验 / 设置）
- 窗口最小 **900×560**，默认 **1100×720**
- 扩展快捷键：**⌘,** 设置；**⌘[** / **Esc** 返回；**⌘←/→** 切换分类；测验 **1–4**、**⌘R** 换题、**Return** 下一题
- macOS 系统分享面板；反馈经邮件客户端

**Mac 不含：** 主屏**小组件**、**主屏快捷方式**、**备用图标**（请在 iOS/iPad 上配置小组件）。

### iPhone 与 iPad

底部标签导航、**5 款小组件**（iOS 17+ shuffle）、主屏快捷方式（7 选 4）、**6 款图标**、触觉反馈。

### URL Scheme

`ilinux://` 在 **iOS / iPad / Mac** 均可用；仅快捷方式通道（搜索、分类、反馈等）限 **iOS/iPad**。见 [URL Scheme 文档](url-scheme)。

### 主题与语言

15 套主题 + 自定义色；英 / 简中 / 繁中。**语言选择器在 iOS/iPad 设置中**；启用 iCloud 同步后偏好会同步到 Mac。

## 系统要求

| 平台 | 最低版本 | 说明 |
|------|----------|------|
| iPhone / iPad | iOS 16.0+ | 小组件需 iOS 17.0+ |
| Mac | macOS 13.0+ | 原生侧边栏应用 |
| ⌘F 搜索自动聚焦 | iOS 17.0+ / macOS 14.0+ | 更早系统需手动点搜索框 |

## 键盘快捷键

**通用：** ⌘F 搜索；⌘1–⌘4 切换四个主区域。

**仅 Mac：** ⌘, 设置；⌘[/Esc 返回；⌘←/→ 分类；测验 1–4 / ⌘R / Return。

## 联系我们

[AppleOSer@gmail.com](mailto:AppleOSer@gmail.com) · **设置 → 发送反馈**

[常见问题](faq) · [URL Scheme](url-scheme) · [隐私政策](privacy)

</section>
<section lang="zh-TW" markdown="1">

愛 Linux 是一款隱私優先、完全離線的 **Shell 指令參考與學習應用**，涵蓋 **Linux**、**Windows CMD/Batch** 與 **PowerShell**——支援 **iPhone、iPad 與 Mac**。每種內容語言內建 **1650+** 條指令，可閱讀 Markdown 文件、對照跨平台等效指令、依 Shell 庫做每日測驗，並追蹤收藏與學習進度。指令庫**無需帳號**即可使用；可選 **iCloud 同步**在 Apple 裝置間對齊進度。

> **重要說明：** 愛 Linux 是本地指令參考與學習工具。**不會**連接真實終端機、遠端伺服器或其它裝置，**也不會**執行任何指令。

## 快速上手

1. 開啟應用，在工具列 **Shell 平台**選單中選擇 **Linux**、**CMD/Batch** 或 **PowerShell**。
2. 在**指令**或**分類**中瀏覽；**Mac** 上透過**側邊欄**切換。
3. 開啟指令查看摘要、Markdown 文件與**跨平台等效指令**。
4. 進入**每日測驗**，練習目前 Shell 庫的今日題集。
5. **⌘F** 或放大鏡搜尋。
6. 星標**收藏**，設定**學習狀態**（未學 / 已學 / 熟練）。
7. 在**設定**中自訂主題、語言（iOS/iPad）、佈局、收藏範圍、**iCloud 同步**、小工具庫（iOS/iPad）與主畫面捷徑（iOS/iPad）。

## 指令庫

| Shell 平台 | 指令數 | 分類數 |
|------------|--------|--------|
| **Linux** | 1050 | 14 |
| **CMD / Batch** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **合計** | **1650+** | 各平台獨立 |

## 功能特色

### 跨平台等效指令

**100+ 組等效對照**（如 `ls` ↔ `dir` ↔ `Get-ChildItem`），詳情頁一鍵跳轉。

### 指令瀏覽

A–Z 索引、列表/網格（**iPhone 1–6 欄**、**iPad / Mac 1–8 欄**）、快速篩選、全文搜尋、分享 Markdown / PNG 卡片。詳情裡的程式碼可以一鍵複製（去掉提示符），並有章節目錄。

### 每日測驗

依 Shell 平台獨立出題；滿分連勝；錯題本。

### 學習紀錄與 iCloud 同步

收藏範圍、最近、學習狀態、錯題本。**iCloud 同步**（設定 → 學習統計）：同一 Apple ID 下，**收藏、測驗進度、主題、顯示偏好**在 **iPhone、iPad、Mac** 間同步，衝突自動合併。可單裝置關閉。指令庫仍完全離線。

### macOS 桌面體驗

原生 **macOS 13.0+**（非 Mac Catalyst）：**側邊欄**、視窗 **900×560** 起 / 預設 **1100×720**、**⌘,** / **⌘[** / **Esc** / **⌘←→** / 測驗快捷鍵。**Mac 不含**主畫面小工具、捷徑、備用圖示。

### iPhone 與 iPad

標籤導覽、**5 款小工具**、主畫面捷徑、**6 款圖示**、觸覺回饋。

### URL Scheme

`ilinux://` 在 **iOS / iPad / Mac** 均可用。詳見 [URL Scheme 文件](url-scheme)。

## 系統需求

| 平台 | 最低版本 |
|------|----------|
| iPhone / iPad | iOS 16.0+（小工具 iOS 17.0+） |
| Mac | macOS 13.0+ |
| ⌘F 自動聚焦 | iOS 17.0+ / macOS 14.0+ |

## 鍵盤快捷鍵

**通用：** ⌘F；⌘1–⌘4。**Mac 專用：** ⌘,；⌘[/Esc；⌘←/→；測驗 1–4 / ⌘R / Return。

## 聯絡我們

[AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[常見問題](faq) · [URL Scheme](url-scheme) · [隱私政策](privacy)

</section>
<section lang="ja" markdown="1">

iLinux は、**iPhone、iPad、Mac** 上の **Linux**、**Windows CMD/Batch**、**PowerShell** 用のプライバシー優先の完全オフライン **シェル コマンド リファレンスおよび学習アプリ**です。コンテンツ言語ごとに **1650+** コマンドを参照し、Markdown ドキュメントを読み、クロスプラットフォームの同等のコマンドを比較し、各シェル ライブラリに範囲を絞った毎日のクイズに答え、お気に入り、学習ステータス、誤った回答を追跡します。コア ライブラリは **アカウントなし**で動作します。オプションの **iCloud 同期** を使用すると、Apple デバイス全体で進行状況を調整できます。

> **重要:** iLinux は、ローカルのリファレンスおよび学習のパートナーです。これは、デバイス上のシェル コマンドを検索して学習するのに役立ちます。 **実際の端末、リモート サーバー、またはその他のマシンに接続したり、それらのマシン上でコマンドを実行したりすることはありません。**

## はじめに

1. iLinux を開きます。ツールバー (ターミナル アイコン) の **シェル プラットフォーム** メニューを使用して、**Linux**、**CMD/Batch**、または **PowerShell** を選択します。
2. **コマンド**からコマンドを参照するか、**カテゴリ**に切り替えてトピックベースの探索を行ってください。 **Mac** では、下部のタブではなく **サイドバー** からセクションを選択します。
3. 任意のコマンドを開いて、その概要、完全な Markdown ドキュメント、**クロスプラットフォームの同等物** (利用可能な場合) を読みます。
4. **デイリー クイズ** に移動して、**現在のシェル プラットフォーム** 用の今日のクイズ セットで練習してください。
5. **⌘F** を押して (または iOS では拡大鏡をタップして)、コマンド名または説明で検索します。
6. コマンドにスターを付けて **お気に入り**に追加します。詳細ページまたはリストアクションから **学習ステータス** (未学習/学習/習得) を設定します。
7. **設定**を開いて、テーマ、言語 (iOS/iPad)、リスト/グリッド レイアウト、お気に入りの範囲、**iCloud 同期**、ウィジェット シェル ライブラリ (iOS/iPad)、およびホーム画面のショートカット (iOS/iPad) をカスタマイズします。

## コマンドライブラリ

各コンテンツ言語 (英語、簡体字中国語、繁体字中国語) には、次の 3 つのオフライン ライブラリが同梱されています。

| シェルプラットフォーム | コマンド | カテゴリー |
|----------------|----------|------------|
| **Linux** | 1050 | 14 |
| **CMD / バッチ** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **合計** | **1650+** | プラットフォームごと |

**コマンド**、**カテゴリ**、または**デイリークイズ**のツールバーからライブラリを切り替えます。選択内容が維持され、検索、カテゴリ、クイズの質問、および (iOS/iPad の) ウィジェット コンテンツが実行されます。

### Linux カテゴリ (14)

| # | カテゴリ |
|---|----------|
| 1 | ファイル管理 |
| 2 | ファイル転送 |
| 3 | ファイルエディタ |
| 4 | ファイル圧縮 |
| 5 | システム管理 |
| 6 | システム設定 |
| 7 | ネットワーク通信 |
| 8 | ディスク管理 |
| 9 | ディスクのメンテナンス |
| 10 | 電子メールとユーズネット |
| 11 | クラウドとコンテナ |
| 12 | セキュリティと監査 |
| 13 | 監視と可観測性 |
| 14 | 開発ツール |

Windows **CMD** および **PowerShell** ライブラリは、独自のカテゴリ セット (それぞれ 10 カテゴリ) を使用します。

## 特長

### クロスプラットフォームの同等物

**100 を超える同等のグループ** が Linux、CMD​​、PowerShell コマンドにリンクします (例: `ls` ↔ `dir` ↔ `Get-ChildItem`)。コマンド詳細ページの **同等** バーを使用すると、1 回のタップまたはクリックで別のプラットフォームにジャンプできます。

### コマンド

- **A–Z インデックス** — オプションの **お気に入り** および **最近** セクション (設定で切り替え)。
- **リストとグリッド ビュー** - **iPhone では 1 ～ 6 列**、iPad および Mac では **1 ～ 8 列** (各デバイスは個別に記憶します)。
- **クイック フィルター** — すべて、お気に入り、最近、未学習。
- **全文検索** — 現在のシェル ライブラリ内。入力すると結果が更新されます。
- **コマンドの詳細** - 概要と構文の強調表示付きのマークダウン。
- **学習ステータス** — 未学習 / 学習済み / 習得済み。
- **共有** — **Markdown ファイル** または **スタイル付き PNG 共有カード** をエクスポートします。

### 毎日のクイズ

- 毎日のクイズ セットは **アクティブなシェル プラットフォームを対象としています**。
- **一致概要** および **一致オプションの意味** 質問タイプ。
- **ランダム リフレッシュ** および **パーフェクト ストリーク** (プラットフォームごと)。
- 間違った答えは **間違った答えブック** に保存されます。

### 学習の進捗状況と iCloud 同期

- **範囲**の**お気に入り** (すべてのプラットフォームと現在のプラットフォームのみ)。
- **最近**、**学習状況**、**誤答記録**。
- **iCloud 同期** (オプション、[設定] → [学習統計]): 同じ Apple ID にサインインすると、**お気に入り**、**クイズの進行状況**、**テーマ**、**表示設定** (言語、シェル プラットフォーム、お気に入りの範囲、リスト/グリッド) が **iPhone、iPad、Mac** 間で同期されます。競合は自動的にマージされます (お気に入りの結合など)。他のデバイスに影響を与えずにデバイスごとに無効にします。 iCloudが必要です。コマンド ライブラリは完全にオフラインのままです。

### macOS デスクトップ エクスペリエンス

ネイティブ **macOS 13.0+** アプリ (Mac Catalyst ではない):

- **サイドバー シェル** — `NavigationSplitView` レイアウトのコマンド、カテゴリ、毎日のクイズおよび設定。
- **ウィンドウ サイズ** - 最小 **900×560**、デフォルト **1100×720**。サイズ変更可能なデスクトップウィンドウ。
- **拡張キーボード ショートカット** — **⌘,** 設定; **⌘[** / **Esc** 戻る; **⌘← / ⌘→** 前/次のカテゴリ;クイズ キー **1 ～ 4**、**⌘R** 再シャッフル、**次の質問に戻る**。
- **システム設定スタイルのトグル** とデスクトップに最適化されたシート。
- **共有** macOS 共有ピッカー経由。 **フィードバック** `mailto:` またはメール クライアント経由で。

**Mac の制限 (仕様による):** ホーム画面の **ウィジェット**、**ホーム画面のクイック アクション**、**代替アプリ アイコン**は **iOS/iPad のみ**です。 「設定」に通知が表示されます — iPhone または iPad でウィジェットを設定します。

### iPhoneとiPad

- **タブ バー** ナビゲーション (コマンド / カテゴリ / クイズ / 設定)。
- **5 つのホーム画面とロック画面ウィジェット**、構成可能なシェル ライブラリとデイリー コマンド シャッフル (iOS 17 以降)。
- **ホーム画面のクイック アクション** — 7 つのオプションから最大 4 つ。
- **6 つのアプリ アイコン** - デフォルトと 5 つの代替アイコン。
- 主要なアクションに関する**触覚フィードバック**。

### URLスキーム

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### テーマと言語

- **15 色のプリセット** + **カスタム アクセント**;ライト/ダーク/システム。
- **UI とコンテンツの言語:** 英語、简体中文、繁體中文、またはシステム - **iOS/iPad** の **[設定] → [言語]** のピッカー。設定が有効になっている場合、**iCloud 経由で Mac に同期**します。

## システム要件

| プラットフォーム | 最小値 | 注意事項 |
|----------|---------|-------|
| iPhone / iPad | iOS16.0以降 | ウィジェットには iOS 17.0 以降が必要です |
| マック | macOS 13.0以降 | ネイティブサイドバーアプリ。ウィジェットなし |
| 検索オートフォーカス（⌘F） | iOS 17.0以降 / macOS 14.0以降 | 以前の OS では検索が開きます。マニュアルフォーカスが必要な場合があります |

## キーボードショートカット

**すべてのプラットフォーム (iPad キーボードおよび Mac メニュー):**

| ショートカット | アクション |
|----------|--------|
| ⌘F | 検索を開く |
| ⌘1 | コマンド |
| ⌘2 | カテゴリー |
| ⌘3 | 毎日のクイズ |
| ⌘4 | 設定 |

**Mac のみ:**

| ショートカット | アクション |
|----------|--------|
| ⌘, | 設定 |
| ⌘[ / Esc | 戻る |
| ⌘← / ⌘→ | 前/次のカテゴリ |
| 1–4 | クイズの答えを選択 |
| ⌘R | 入れ替えクイズ |
| 戻る | 次のクイズの問題（解答後） |

## お問い合わせ

- **アプリ内:** [設定] → [フィードバックを送信]
- **電子メール:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[FAQ](faq) · [URLスキーム](url-scheme) · [プライバシーポリシー](privacy)

</section>
<section lang="ko" markdown="1">

iLinux는 **iPhone, iPad, Mac**에서 **Linux**, **Windows CMD/Batch** 및 **PowerShell**을 위한 개인 정보 보호 우선의 완전 오프라인 **셸 명령 참조 및 학습 앱**입니다. 콘텐츠 언어별로 **1650개 이상의** 명령을 찾아보고, Markdown 문서를 읽고, 플랫폼 간 해당 항목을 비교하고, 각 셸 라이브러리에 대한 일일 퀴즈를 풀고, 즐겨찾기, 학습 상태 및 오답을 추적하세요. 핵심 라이브러리는 **계정 없이** 작동합니다. 선택 사항인 **iCloud 동기화**는 Apple 기기 전반에 걸쳐 진행 상황을 조정합니다.

> **중요:** iLinux는 로컬 참조 및 학습 동반자입니다. 장치에서 셸 명령을 검색하고 연구하는 데 도움이 됩니다. **실제 터미널, 원격 서버 또는 기타 시스템에 연결하거나 명령을 실행하지 않습니다.**

## 시작하기

1. 아이리눅스를 엽니다. 툴바(터미널 아이콘)의 **셸 플랫폼** 메뉴를 사용하여 **Linux**, **CMD/Batch** 또는 **PowerShell**을 선택합니다.
2. **명령**에서 명령을 찾아보거나 주제 기반 탐색을 위해 **카테고리**로 전환하세요. **Mac**에서는 하단 탭 대신 **사이드바**에서 섹션을 선택하세요.
3. 명령을 열어 요약, 전체 Markdown 문서 및 **플랫폼 간 해당 항목**(사용 가능한 경우)을 읽어보세요.
4. **현재 쉘 플랫폼**에 대한 오늘의 퀴즈 세트로 연습하려면 **일일 퀴즈**로 이동하세요.
5. 명령 이름이나 설명으로 검색하려면 **⌘F**를 누르세요(또는 iOS에서는 돋보기를 탭하세요).
6. **즐겨찾기**에 추가하려면 명령에 별표를 표시하세요. 세부정보 페이지 또는 목록 작업에서 **학습 상태**(Unlearned / Learned / Mastered)를 설정하세요.
7. **설정**을 열어 테마, 언어(iOS/iPad), 목록/격자 레이아웃, 즐겨찾기 범위, **iCloud 동기화**, 위젯 셸 라이브러리(iOS/iPad) 및 홈 화면 단축키(iOS/iPad)를 사용자 정의하세요.

## 명령 라이브러리

각 콘텐츠 언어(영어, 중국어 간체, 중국어 번체)는 3개의 오프라인 라이브러리를 제공합니다.

| 쉘 플랫폼 | 명령 | 카테고리 |
|----------------|----------|------------|
| **리눅스** | 1050 | 14 |
| **CMD/배치** | 300 | 10 |
| **파워셸** | 300 | 10 |
| **합계** | **1650+** | 플랫폼별 |

**명령**, **카테고리** 또는 **일일 퀴즈**의 도구 모음에서 라이브러리를 전환하세요. 귀하의 선택은 유지되며 검색, 카테고리, 퀴즈 질문 및 (iOS/iPad의 경우) 위젯 콘텐츠를 구동합니다.

### 리눅스 카테고리 (14)

| # | 카테고리 |
|---|----------|
| 1 | 파일 관리 |
| 2 | 파일 전송 |
| 3 | 파일 편집기 |
| 4 | 파일 압축 |
| 5 | 시스템 관리 |
| 6 | 시스템 설정 |
| 7 | 네트워크 통신 |
| 8 | 디스크 관리 |
| 9 | 디스크 유지 관리 |
| 10 | 이메일과 유즈넷 |
| 11 | 클라우드 및 컨테이너 |
| 12 | 보안 및 감사 |
| 13 | 모니터링 및 관찰 가능성 |
| 14 | 개발 도구 |

Windows **CMD** 및 **PowerShell** 라이브러리는 자체 범주 세트(각각 10개 범주)를 사용합니다.

## 특징

### 크로스 플랫폼 등가물

**100개 이상의 동등한 그룹**은 Linux, CMD 및 PowerShell 명령을 연결합니다(예: `ls` ← `dir` ⇔ `Get-ChildItem`). 명령 세부 정보 페이지의 **동등한 항목** 표시줄을 사용하면 한 번의 탭이나 클릭으로 다른 플랫폼으로 이동할 수 있습니다.

### 명령

- **A-Z 색인** — 옵션 **즐겨찾기** 및 **최근** 섹션(설정에서 전환).
- **목록 및 그리드 보기** — **iPhone의 경우 1~6열**, **iPad 및 Mac의 경우 1~8열**(각 기기는 독립적으로 기억합니다).
- **빠른 필터** — 전체, 즐겨찾기, 최근 항목, 학습되지 않은 항목.
- **전체 텍스트 검색** — 현재 쉘 라이브러리 내에서; 입력하면 결과가 업데이트됩니다.
- **명령 세부정보** — 요약 + 구문 강조가 포함된 마크다운.
- **학습 상태** — 학습하지 않음/학습함/마스터함.
- **공유** — **마크다운 파일** 또는 **스타일이 지정된 PNG 공유 카드**를 내보냅니다.

### 일일 퀴즈

- **활성 쉘 플랫폼으로 범위가 지정된 일일 퀴즈 세트**.
- **일치 요약** 및 **일치 옵션 의미** 질문 유형.
- **임의 새로 고침** 및 **완벽한 연속**(플랫폼별).
- **오답노트**에 오답이 저장되었습니다.

### 학습 진행 및 iCloud 동기화

- **범위**가 포함된 **즐겨찾기**(모든 플랫폼과 현재 플랫폼만 해당).
- **최근**, **학습현황**, **오답기록**입니다.
- **iCloud 동기화**(선택 사항, 설정 → 학습 통계): 동일한 Apple ID로 로그인하면 **iPhone, iPad 및 Mac**에서 **즐겨찾기**, **퀴즈 진행**, **테마** 및 **표시 환경 설정**(언어, 쉘 플랫폼, 즐겨찾기 범위, 목록/그리드)을 동기화합니다. 충돌은 자동으로 병합됩니다(예: 즐겨찾기 통합). 다른 사람에게 영향을 주지 않고 장치별로 비활성화합니다. iCloud가 필요합니다. 명령 라이브러리는 완전히 오프라인 상태로 유지됩니다.

### macOS 데스크탑 경험

기본 **macOS 13.0+** 앱(Mac Catalyst 아님):

- **Sidebar shell** — Commands, Categories, Daily Quiz and Settings in a `NavigationSplitView` layout.
- **창 크기** — 최소 **900×560**, 기본값 **1100×720**; 크기 조정 가능한 데스크탑 창.
- **확장 키보드 단축키** — **⌘,** 설정; **⌘[** / **Esc** 뒤로; **⌘← / ⌘→** 이전/다음 카테고리; 퀴즈 키 **1–4**, **⌘R** 다시 섞기, **반환** 다음 질문.
- **시스템 설정 스타일 토글** 및 데스크탑에 최적화된 시트.
- **공유** macOS 공유 선택기를 통해; **피드백**은 `mailto:` 또는 메일 클라이언트를 통해 가능합니다.

**Mac 제한사항(설계상):** 홈 화면 **위젯**, **홈 화면 빠른 작업** 및 **대체 앱 아이콘**은 **iOS/iPad 전용**입니다. 설정에 알림이 표시됩니다. iPhone 또는 iPad에서 위젯을 구성하세요.

### 아이폰 & 아이패드

- **탭 표시줄** 탐색(명령/카테고리/퀴즈/설정).
- **5개의 홈 화면 및 잠금 화면 위젯** 구성 가능한 쉘 라이브러리 및 일일 명령 섞기(iOS 17+)가 포함되어 있습니다.
- **홈 화면 빠른 작업** — 7개 옵션 중 최대 4개.
- **6개의 앱 아이콘** — 기본값과 5개의 대체 아이콘.
- 주요 작업에 대한 **햅틱 피드백**.

### URL 체계

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### 테마 및 언어

- **15가지 색상 사전 설정** + **맞춤형 액센트**; 밝음/어두움/시스템.
- **UI 및 콘텐츠 언어:** 영어, 简体中文, 繁體中文 또는 시스템 — **iOS/iPad**의 **설정 → 언어** 선택기; 기본 설정이 활성화되면 **iCloud를 통해 Mac에 동기화**됩니다.

## 시스템 요구 사항

| 플랫폼 | 최소 | 메모 |
|----------|---------|-------|
| 아이폰/아이패드 | iOS 16.0 이상 | 위젯에는 iOS 17.0 이상이 필요합니다. |
| 맥 | 맥OS 13.0+ | 기본 사이드바 앱; 위젯 없음 |
| 자동 초점 검색(⌘F) | iOS 17.0+ / 맥OS 14.0+ | 이전 OS는 검색을 엽니다. 수동 초점이 필요할 수 있습니다 |

## 키보드 단축키

**모든 플랫폼(iPad 키보드 및 Mac 메뉴):**

| 바로가기 | 액션 |
|----------|--------|
| ⌘F | 검색 열기 |
| ⌘1 | 명령 |
| ⌘2 | 카테고리 |
| ⌘3 | 일일 퀴즈 |
| ⌘4 | 설정 |

**Mac만 해당:**

| 바로가기 | 액션 |
|----------|--------|
| ⌘, | 설정 |
| ⌘[ / Esc | 뒤로 |
| ⌘← / ⌘→ | 이전/다음 카테고리 |
| 1–4 | 퀴즈 답변 선택 |
| ⌘R | 퀴즈 개편 |
| 반환 | 다음 퀴즈 질문(답변 후) |

## 문의하기

- **인앱:** 설정 → 피드백 보내기
- **이메일:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[FAQ](faq) · [URL 스키마](url-scheme) · [개인정보취급방침](privacy)

</section>
<section lang="ru" markdown="1">

iLinux — это полностью автономное **справочное и обучающее приложение по командам оболочки**, ориентированное на конфиденциальность, для **Linux**, **Windows CMD/Batch** и **PowerShell** — на **iPhone, iPad и Mac**. Просматривайте **1650+** команд на каждом языке контента, читайте документацию Markdown, сравнивайте кросс-платформенные эквиваленты, проходите ежедневные тесты, привязанные к каждой библиотеке оболочки, и отслеживайте избранные, статус обучения и неправильные ответы. Основные библиотеки работают **без какой-либо учетной записи**; Дополнительная функция **синхронизация с iCloud** позволяет синхронизировать прогресс на всех ваших устройствах Apple.

> **Важно!** iLinux — это местный справочный и обучающий инструмент. Это помогает вам искать и изучать команды оболочки на ваших устройствах. **Он не подключается и не выполняет команды на реальном терминале, удаленном сервере или любой другой машине.**

## Начало работы

1. Откройте iLinux. Используйте меню **Платформа оболочки** на панели инструментов (значок терминала), чтобы выбрать **Linux**, **CMD/Batch** или **PowerShell**.
2. Просматривайте команды в разделе **Команды** или переключитесь на раздел **Категории** для изучения по темам. На **Mac** выберите раздел на **боковой панели**, а не на нижних вкладках.
3. Откройте любую команду, чтобы прочитать ее краткое описание, полную документацию по Markdown и **кросс-платформенные эквиваленты** (если они доступны).
4. Перейдите в раздел **Ежедневная викторина**, чтобы попрактиковаться в сегодняшнем наборе тестов для **текущей платформы оболочки**.
5. Нажмите **⌘F** (или коснитесь лупы на iOS), чтобы выполнить поиск по имени или описанию команды.
6. Отметьте звездочкой команду, чтобы добавить ее в **Избранное**; установите **статус обучения** (Необученный / Изученный / Освоенный) на странице сведений или в списке действий.
7. Откройте **Настройки**, чтобы настроить тему, язык (iOS/iPad), макет списка/сетки, область избранного, **синхронизацию с iCloud**, библиотеку оболочки виджетов (iOS/iPad) и ярлыки главного экрана (iOS/iPad).

## Командные библиотеки

На каждом языке контента (английском, упрощенном китайском и традиционном китайском) имеются три автономные библиотеки:

| Платформа оболочки | Команды | Категории |
|----------------|----------|------------|
| **Линукс** | 1050 | 14 |
| **CMD/пакетный** | 300 | 10 |
| **Пауэршелл** | 300 | 10 |
| **Всего** | **1650+** | за платформу |

Переключайте библиотеки с панели инструментов в **Командах**, **Категориях** или **Ежедневной викторине**. Ваш выбор сохраняется и управляет поиском, категориями, вопросами викторины и (на iOS/iPad) содержимым виджетов.

### Категории Linux (14)

| # | Категория |
|---|----------|
| 1 | Управление файлами |
| 2 | Передача файлов |
| 3 | Редактор файлов |
| 4 | Сжатие файлов |
| 5 | Управление системой |
| 6 | Системные настройки |
| 7 | Сетевая связь |
| 8 | Управление дисками |
| 9 | Обслуживание диска |
| 10 | Электронная почта и Usenet |
| 11 | Облако и контейнеры |
| 12 | Безопасность и аудит |
| 13 | Мониторинг и наблюдаемость |
| 14 | Инструменты разработки |

Библиотеки Windows **CMD** и **PowerShell** используют свои собственные наборы категорий (по 10 категорий в каждой).

## Особенности

### Межплатформенные эквиваленты

**более 100 эквивалентных групп** связывают команды Linux, CMD и PowerShell — например, `ls` ↔ `dir` ↔ `Get-ChildItem`. Панель **Эквиваленты** на страницах сведений о командах позволяет перейти на другую платформу одним касанием или щелчком мыши.

### Команды

- **Указатель A–Z** – необязательные разделы **Избранное** и **Последние** (переключайте в настройках).
- **Вид списка и сетки** — **1–6 столбцов на iPhone**, **1–8 на iPad и Mac** (каждое устройство запоминает независимо).
- **Быстрые фильтры** — «Все», «Избранное», «Недавние», «Неизученные».
- **Полнотекстовый поиск** — в текущей библиотеке оболочки; результаты обновляются по мере ввода.
- **Сведения о команде** — сводка + уценка с подсветкой синтаксиса.
- **Статус обучения** — Необучен/Изучен/Освоен.
- **Поделиться** — экспортируйте **файл Markdown** или **карточку общего доступа в формате PNG**.

### Ежедневная викторина

- Набор ежедневных викторин **применён к активной платформе**.
- Типы вопросов **Сводка по совпадению** и **Сопоставление значения варианта**.
- **Случайное обновление** и **Идеальная полоса** (для каждой платформы).
- Неправильные ответы сохраняются в **Книге неправильных ответов**.

### Прогресс обучения и синхронизация с iCloud

- **Избранное** с **объемом** (все платформы и только текущая платформа).
- **Недавние**, **статус обучения** и **записи с неправильными ответами**.
- **Синхронизация iCloud** (необязательно, «Настройки» → «Статистика обучения»): при входе в тот же Apple ID синхронизирует **избранное**, **прогресс теста**, **тему** и **настройки отображения** (язык, платформа оболочки, область избранного, список/сетка) на **iPhone, iPad и Mac**. Конфликты автоматически объединяются (например, объединение избранных). Отключите для каждого устройства, не затрагивая другие. Требуется iCloud; библиотеки команд остаются полностью автономными.

### Рабочий стол macOS

Встроенное приложение **macOS 13.0+** (не Mac Catalyst):

- **Sidebar shell** — Commands, Categories, Daily Quiz and Settings in a `NavigationSplitView` layout.
- **Размер окна** — минимум **900×560**, по умолчанию **1100×720**; окно рабочего стола изменяемого размера.
- **Расширенные сочетания клавиш** — **⌘,** Настройки; **⌘[** / **Esc** назад; **⌘ ← / ⌘→** предыдущая/следующая категория; клавиши викторины **1–4**, **⌘R** перестановка, **Возврат** к следующему вопросу.
- **Переключатели в стиле системных настроек** и таблицы, оптимизированные для настольных компьютеров.
- **Поделиться** через средство выбора общего доступа в macOS; **обратная связь** через `mailto:` или ваш почтовый клиент.

**Mac limitations (by design):** Home Screen **widgets**, **Home Screen quick actions**, and **alternate app icons** are **iOS/iPad only**. Settings shows a notice — configure widgets on iPhone or iPad.

### iPhone и iPad

- **Панель вкладок** навигация (Команды/Категории/Тест/Настройки).
- **5 виджетов главного экрана и экрана блокировки** с настраиваемой библиотекой оболочек и функцией Daily Command Shuffle (iOS 17+).
- **Быстрые действия на главном экране** — до 4 из 7 вариантов.
- **6 значков приложений** — по умолчанию плюс 5 альтернативных.
- **Тактильная обратная связь** по ключевым действиям.

### URL-схема

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### Темы и язык

- **15 цветовых настроек** + **индивидуальный акцент**; Свет/Тьма/Система.
- **Язык пользовательского интерфейса и контента:** английский, 简体中文, 繁體中文 или система — выбор в меню **Настройки → Язык** на **iOS/iPad**; предпочтение **синхронизируется с Mac через iCloud**, если оно включено.

## Системные требования

| Платформа | Минимум | Примечания |
|----------|---------|-------|
| айфон/айпад | iOS 16.0+ | Для виджетов требуется iOS 17.0+. |
| Мак | macOS 13.0+ | Родное приложение боковой панели; нет виджетов |
| Поисковый автофокус (⌘F) | iOS 17.0+/macOS 14.0+ | Более ранняя ОС открывает поиск; может потребоваться ручная фокусировка |

## Сочетания клавиш

**Все платформы (клавиатура iPad и меню Mac):**

| Ярлык | Действие |
|----------|--------|
| ⌘F | Открыть поиск |
| ⌘1 | Команды |
| ⌘2 | Категории |
| ⌘3 | Ежедневная викторина |
| ⌘4 | Настройки |

**Только для Mac:**

| Ярлык | Действие |
|----------|--------|
| ⌘, | Настройки |
| ⌘[ / Esc | Назад |
| ⌘← / ⌘→ | Предыдущая/следующая категория |
| 1–4 | Выберите ответ на тест |
| ⌘R | Перестановка викторины |
| Возврат | Следующий вопрос викторины (после ответа) |

## Свяжитесь с нами

- **В приложении:** Настройки → Отправить отзыв.
- **Электронная почта:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[Часто задаваемые вопросы](faq) · [Схема URL-адресов](url-scheme) · [Политика конфиденциальности](privacy)

</section>
<section lang="th" markdown="1">

iLinux is a privacy-first, fully offline **shell command reference and learning app** for **Linux**, **Windows CMD/Batch**, and **PowerShell** — on **iPhone, iPad and Mac**. Browse **1650+** commands per content language, read Markdown documentation, compare cross-platform equivalents, take daily quizzes scoped to each shell library, and track favourites, learning status and wrong answers. Core libraries work **without any account**; optional **iCloud sync** keeps progress aligned across your Apple devices.

> **ข้อสำคัญ:** iLinux เป็นข้อมูลอ้างอิงและการเรียนรู้ในท้องถิ่น ช่วยให้คุณค้นหาและศึกษาคำสั่งเชลล์บนอุปกรณ์ของคุณ **ไม่ได้เชื่อมต่อหรือดำเนินการคำสั่งบนเทอร์มินัลจริง เซิร์ฟเวอร์ระยะไกล หรือเครื่องอื่นใด**

## เริ่มต้นใช้งาน

1. เปิด iLinux ใช้เมนู **แพลตฟอร์ม Shell** ในแถบเครื่องมือ (ไอคอนเทอร์มินัล) เพื่อเลือก **Linux**, **CMD/Batch** หรือ **PowerShell**
2. เรียกดูคำสั่งจาก **คำสั่ง** หรือสลับไปที่ **หมวดหมู่** เพื่อการสำรวจตามหัวข้อ บน **Mac** ให้เลือกส่วนจาก **แถบด้านข้าง** แทนแท็บด้านล่าง
3. เปิดคำสั่งใดๆ เพื่ออ่านข้อมูลสรุป เอกสารประกอบ Markdown ฉบับเต็ม และ **เทียบเท่าข้ามแพลตฟอร์ม** (หากมี)
4. ไปที่ **แบบทดสอบรายวัน** เพื่อฝึกฝนชุดแบบทดสอบของวันนี้สำหรับ **แพลตฟอร์มเชลล์ปัจจุบัน**
5. กด **⌘F** (หรือแตะแว่นขยายบน iOS) เพื่อค้นหาตามชื่อคำสั่งหรือคำอธิบาย
6. ติดดาวคำสั่งเพื่อเพิ่มลงใน **รายการโปรด**; ตั้งค่า **สถานะการเรียนรู้** (ไม่ได้เรียนรู้ / เรียนรู้ / เชี่ยวชาญ) จากหน้ารายละเอียดหรือรายการการดำเนินการ
7. เปิด **การตั้งค่า** เพื่อปรับแต่งธีม ภาษา (iOS/iPad) รายการ/เค้าโครงตาราง ขอบเขตรายการโปรด **การซิงค์ iCloud** ไลบรารีเชลล์วิดเจ็ต (iOS/iPad) และทางลัดหน้าจอหลัก (iOS/iPad)

## ไลบรารีคำสั่ง

เนื้อหาแต่ละภาษา (อังกฤษ จีนตัวย่อ จีนตัวเต็ม) มีห้องสมุดออฟไลน์สามแห่ง:

| แพลตฟอร์มเชลล์ | คำสั่ง | หมวดหมู่ |
|----------------|----------|------------|
| **ลีนุกซ์** | 1050 | 14 |
| **CMD / แบทช์** | 300 | 10 |
| **พาวเวอร์เชลล์** | 300 | 10 |
| **รวม** | **1650+** | ต่อแพลตฟอร์ม |

สลับไลบรารีจากแถบเครื่องมือบน **คำสั่ง**, **หมวดหมู่** หรือ **แบบทดสอบรายวัน** ตัวเลือกของคุณยังคงอยู่และขับเคลื่อนการค้นหา หมวดหมู่ คำถามแบบทดสอบ และเนื้อหาวิดเจ็ต (บน iOS/iPad)

### หมวดหมู่ลินุกซ์ (14)

| # | หมวดหมู่ |
|---|----------|
| 1 | การจัดการไฟล์ |
| 2 | การถ่ายโอนไฟล์ |
| 3 | โปรแกรมแก้ไขไฟล์ |
| 4 | การบีบอัดไฟล์ |
| 5 | การจัดการระบบ |
| 6 | การตั้งค่าระบบ |
| 7 | การสื่อสารผ่านเครือข่าย |
| 8 | การจัดการดิสก์ |
| 9 | การบำรุงรักษาดิสก์ |
| 10 | อีเมลและ Usenet |
| 11 | คลาวด์และคอนเทนเนอร์ |
| 12 | การรักษาความปลอดภัยและการตรวจสอบ |
| 13 | การติดตามและการสังเกต |
| 14 | เครื่องมือพัฒนา |

ไลบรารี Windows **CMD** และ **PowerShell** ใช้ชุดหมวดหมู่ของตนเอง (แต่ละประเภทมี 10 หมวดหมู่)

## คุณสมบัติ

### การเทียบเท่าข้ามแพลตฟอร์ม

**กลุ่มที่เทียบเท่ามากกว่า 100 กลุ่ม** ลิงก์คำสั่ง Linux, CMD และ PowerShell — เช่น `ls` ↔ `dir` ↔ `Get-ChildItem` แถบ **เทียบเท่า** ในหน้ารายละเอียดคำสั่งช่วยให้คุณข้ามไปยังแพลตฟอร์มอื่นได้ด้วยการแตะหรือคลิกเพียงครั้งเดียว

### คำสั่ง

- **ดัชนี A–Z** — ตัวเลือก **รายการโปรด** และ **ล่าสุด** (สลับในการตั้งค่า)
- **มุมมองรายการและตาราง** — **1–6 คอลัมน์บน iPhone**, **1–8 บน iPad และ Mac** (อุปกรณ์แต่ละเครื่องจะจดจำแยกกัน)
- **ฟิลเตอร์ด่วน** — ทั้งหมด รายการโปรด ล่าสุด ยังไม่ได้เรียนรู้
- **การค้นหาข้อความแบบเต็ม** — ภายในไลบรารีเชลล์ปัจจุบัน ผลลัพธ์จะอัปเดตเมื่อคุณพิมพ์
- **รายละเอียดคำสั่ง** — สรุป + Markdown พร้อมการเน้นไวยากรณ์
- **สถานะการเรียนรู้** — ไม่ได้เรียน / เรียนรู้ / เชี่ยวชาญ
- **แชร์** — ส่งออก **ไฟล์ Markdown** หรือ **การ์ดแชร์ PNG ที่มีสไตล์**

### แบบทดสอบรายวัน

- ชุดคำถามรายวัน **กำหนดขอบเขตไว้ที่แพลตฟอร์มเชลล์ที่ใช้งานอยู่**
- **สรุปการจับคู่** และ **ความหมายตัวเลือกการจับคู่** ประเภทคำถาม
- **การรีเฟรชแบบสุ่ม** และ **การต่อเนื่องที่สมบูรณ์แบบ** (ต่อแพลตฟอร์ม)
- คำตอบที่ผิดบันทึกไว้ใน **หนังสือคำตอบที่ไม่ถูกต้อง**

### ความคืบหน้าการเรียนรู้และการซิงค์ iCloud

- **รายการโปรด** พร้อม **ขอบเขต** (ทุกแพลตฟอร์มเทียบกับแพลตฟอร์มปัจจุบันเท่านั้น)
- **ล่าสุด** **สถานะการเรียนรู้** และ **บันทึกคำตอบที่ผิด**
- **iCloud Sync** (ตัวเลือก ตัวเลือก การตั้งค่า → สถิติการเรียนรู้): เมื่อลงชื่อเข้าใช้ Apple ID เดียวกัน ซิงค์ **รายการโปรด** **ความคืบหน้าของแบบทดสอบ** **ธีม** และ **การตั้งค่าการแสดงผล** (ภาษา แพลตฟอร์มเชลล์ ขอบเขตรายการโปรด รายการ/ตาราง) ผ่าน **iPhone, iPad และ Mac** ความขัดแย้งจะผสานโดยอัตโนมัติ (เช่น การรวมรายการโปรด) ปิดการใช้งานต่ออุปกรณ์โดยไม่ส่งผลกระทบต่อผู้อื่น ต้องใช้ iCloud; ไลบรารีคำสั่งยังคงออฟไลน์โดยสมบูรณ์

### ประสบการณ์เดสก์ท็อป macOS

แอปเนทิฟ **macOS 13.0+** (ไม่ใช่ Mac Catalyst):

- **เปลือกแถบด้านข้าง** — คำสั่ง หมวดหมู่ แบบทดสอบรายวัน และการตั้งค่าในรูปแบบ `NavigationSplitView`
- **ขนาดหน้าต่าง** — ขั้นต่ำ **900×560** ค่าเริ่มต้น **1100×720**; หน้าต่างเดสก์ท็อปที่ปรับขนาดได้
- **แป้นพิมพ์ลัดแบบขยาย** — **⌘,** การตั้งค่า; **⌘[** / **Esc** ย้อนกลับ; **⌘← / ⌘→** หมวดหมู่ก่อนหน้า/ถัดไป; ปุ่มทดสอบ **1–4**, **⌘R** สับเปลี่ยน, **ย้อนกลับ** คำถามถัดไป
- **การสลับรูปแบบการตั้งค่าระบบ** และชีตที่ปรับให้เหมาะกับเดสก์ท็อป
- **แชร์** ผ่านเครื่องมือเลือกการแชร์ macOS **คำติชม** ผ่านทาง `mailto:` หรือโปรแกรมรับส่งเมลของคุณ

**ข้อจำกัดของ Mac (ตามการออกแบบ):** หน้าจอหลัก **วิดเจ็ต**, **การดำเนินการด่วนบนหน้าจอหลัก** และ **ไอคอนแอปสำรอง** เป็น **iOS/iPad เท่านั้น** การตั้งค่าจะแสดงการแจ้งเตือน — กำหนดค่าวิดเจ็ตบน iPhone หรือ iPad

### ไอโฟนและไอแพด

- **แถบแท็บ** การนำทาง (คำสั่ง / หมวดหมู่ / แบบทดสอบ / การตั้งค่า)
- **5 วิดเจ็ตหน้าจอหลักและหน้าจอล็อค** พร้อมไลบรารีเชลล์ที่กำหนดค่าได้และการสับเปลี่ยนคำสั่งรายวัน (iOS 17+)
- **การดำเนินการด่วนบนหน้าจอหลัก** — สูงสุด 4 รายการจาก 7 ตัวเลือก
- **ไอคอนแอป 6 ไอคอน** — ค่าเริ่มต้นบวกอีก 5 รายการ
- **การตอบสนองแบบสัมผัส** ในการดำเนินการหลัก

### โครงการ URL

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### ธีมและภาษา

- **ค่าสีที่ตั้งไว้ล่วงหน้า 15 สี** + **สำเนียงที่กำหนดเอง**; แสง / มืด / ระบบ
- **UI และภาษาของเนื้อหา:** อังกฤษ, 简体中文, 繁體中文 หรือระบบ — ตัวเลือกใน **การตั้งค่า → ภาษา** บน **iOS/iPad**; การตั้งค่า **ซิงค์กับ Mac ผ่าน iCloud** เมื่อเปิดใช้งาน

## ความต้องการของระบบ

| แพลตฟอร์ม | ขั้นต่ำ | หมายเหตุ |
|----------|---------|-------|
| ไอโฟน/ไอแพด | ไอโอเอส 16.0+ | วิดเจ็ตต้องใช้ iOS 17.0+ |
| แม็ค | macOS 13.0+ | แอปแถบด้านข้างแบบเนทีฟ ไม่มีวิดเจ็ต |
| ค้นหาโฟกัสอัตโนมัติ (⌘F) | iOS 17.0+ / macOS 14.0+ | OS รุ่นก่อนหน้าจะเปิดการค้นหา อาจจำเป็นต้องใช้โฟกัสแบบแมนนวล |

## แป้นพิมพ์ลัด

**ทุกแพลตฟอร์ม (แป้นพิมพ์ iPad และเมนู Mac):**

| ทางลัด | การดำเนินการ |
|----------|--------|
| ⌘F | เปิดการค้นหา |
| ⌘1 | คำสั่ง |
| ⌘2 | หมวดหมู่ |
| ⌘3 | แบบทดสอบรายวัน |
| ⌘4 | การตั้งค่า |

**เฉพาะ Mac เท่านั้น:**

| ทางลัด | การดำเนินการ |
|----------|--------|
| ⌘, | การตั้งค่า |
| ⌘[ / Esc | กลับ |
| ⌘← / ⌘→ | หมวดหมู่ก่อนหน้า/ถัดไป |
| 1–4 | เลือกคำตอบแบบทดสอบ |
| ⌘R | สับเปลี่ยนแบบทดสอบ |
| กลับ | คำถามถัดไป (หลังจากตอบแล้ว) |

## ติดต่อเรา

- **ในแอป:** การตั้งค่า → ส่งคำติชม
- **อีเมล:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[คำถามที่พบบ่อย](faq) · [รูปแบบ URL](url-scheme) · [นโยบายความเป็นส่วนตัว](privacy)

</section>
<section lang="de" markdown="1">

iLinux ist eine datenschutzorientierte, vollständig offline verfügbare **Referenz- und Lern-App für Shell-Befehle** für **Linux**, **Windows CMD/Batch** und **PowerShell** – auf **iPhone, iPad und Mac**. Durchsuchen Sie **1650+** Befehle pro Inhaltssprache, lesen Sie die Markdown-Dokumentation, vergleichen Sie plattformübergreifende Äquivalente, nehmen Sie an täglichen Tests für jede Shell-Bibliothek teil und verfolgen Sie Favoriten, Lernstatus und falsche Antworten. Kernbibliotheken funktionieren **ohne Konto**; Die optionale **iCloud-Synchronisierung** sorgt dafür, dass der Fortschritt auf Ihren Apple-Geräten synchronisiert bleibt.

> **Wichtig:** iLinux ist ein lokaler Referenz- und Lernbegleiter. Es hilft Ihnen, Shell-Befehle auf Ihren Geräten nachzuschlagen und zu studieren. **Es stellt keine Verbindung zu einem echten Terminal, Remote-Server oder einer anderen Maschine her und führt keine Befehle darauf aus.**

## Erste Schritte

1. Öffnen Sie iLinux. Verwenden Sie das Menü **Shell-Plattform** in der Symbolleiste (Terminalsymbol), um **Linux**, **CMD/Batch** oder **PowerShell** auszuwählen.
2. Durchsuchen Sie Befehle unter **Befehle** oder wechseln Sie zu **Kategorien** für eine themenbasierte Erkundung. Wählen Sie auf **Mac** einen Abschnitt aus der **Seitenleiste** statt aus den unteren Tabs aus.
3. Öffnen Sie einen beliebigen Befehl, um dessen Zusammenfassung, die vollständige Markdown-Dokumentation und **plattformübergreifende Entsprechungen** (sofern verfügbar) zu lesen.
4. Gehen Sie zu **Tägliches Quiz**, um mit dem heutigen Quizset für die **aktuelle Shell-Plattform** zu üben.
5. Drücken Sie **⌘F** (oder tippen Sie auf die Lupe unter iOS), um nach Befehlsname oder Beschreibung zu suchen.
6. Markieren Sie einen Befehl, um ihn zu den **Favoriten** hinzuzufügen. Legen Sie den **Lernstatus** (Ungelernt / Gelernt / Beherrscht) auf der Detailseite fest oder listen Sie Aktionen auf.
7. Öffnen Sie **Einstellungen**, um Thema, Sprache (iOS/iPad), Listen-/Rasterlayout, Favoritenbereich, **iCloud-Synchronisierung**, Widget-Shell-Bibliothek (iOS/iPad) und Startbildschirm-Verknüpfungen (iOS/iPad) anzupassen.

## Befehlsbibliotheken

Jede Inhaltssprache (Englisch, vereinfachtes Chinesisch, traditionelles Chinesisch) enthält drei Offline-Bibliotheken:

| Shell-Plattform | Befehle | Kategorien |
|----------------|----------|------------|
| **Linux** | 1050 | 14 |
| **CMD / Batch** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **Gesamt** | **1650+** | pro Plattform |

Wechseln Sie zwischen Bibliotheken über die Symbolleiste auf **Befehle**, **Kategorien** oder **Tägliches Quiz**. Ihre Auswahl bleibt bestehen und steuert die Suche, Kategorien, Quizfragen und (auf iOS/iPad) Widget-Inhalte.

### Linux-Kategorien (14)

| # | Kategorie |
|---|----------|
| 1 | Dateiverwaltung |
| 2 | Dateiübertragung |
| 3 | Dateieditor |
| 4 | Dateikomprimierung |
| 5 | Systemmanagement |
| 6 | Systemeinstellungen |
| 7 | Netzwerkkommunikation |
| 8 | Datenträgerverwaltung |
| 9 | Festplattenwartung |
| 10 | E-Mail und Usenet |
| 11 | Cloud und Container |
| 12 | Sicherheit und Audit |
| 13 | Überwachung und Beobachtbarkeit |
| 14 | Entwicklungstools |

Windows **CMD**- und **PowerShell**-Bibliotheken verwenden ihre eigenen Kategoriesätze (jeweils 10 Kategorien).

## Funktionen

### Plattformübergreifende Äquivalente

**100+ equivalent groups** link Linux, CMD and PowerShell commands — for example `ls` ↔ `dir` ↔ `Get-ChildItem`. The **Equivalents** bar on command detail pages lets you jump to another platform in one tap or click.

### Befehle

- **A–Z-Index** – Optionale Abschnitte **Favoriten** und **Zuletzt verwendet** (in den Einstellungen umschaltbar).
- **Listen- und Rasteransichten** – **1–6 Spalten auf dem iPhone**, **1–8 auf iPad und Mac** (jedes Gerät speichert sich unabhängig).
- **Schnellfilter** – Alle, Favoriten, Zuletzt, Nicht gelernt.
- **Volltextsuche** – Innerhalb der aktuellen Shell-Bibliothek; Die Ergebnisse werden während der Eingabe aktualisiert.
- **Befehlsdetails** – Zusammenfassung + Markdown mit Syntaxhervorhebung.
- **Lernstatus** – Ungelernt / Gelernt / Beherrscht.
- **Teilen** – Exportieren Sie eine **Markdown-Datei** oder eine **im PNG-Format gestaltete Freigabekarte**.

### Tägliches Quiz

- Tägliches Quizset **bezogen auf die aktive Shell-Plattform**.
- Fragetypen **Übereinstimmungszusammenfassung** und **Übereinstimmungsoptionsbedeutung**.
- **Zufällige Aktualisierung** und **Perfekter Streak** (pro Plattform).
- Falsche Antworten werden im **Falsch-Antworten-Buch** gespeichert.

### Lernfortschritt und iCloud-Synchronisierung

- **Favoriten** mit **Umfang** (alle Plattformen vs. nur aktuelle Plattform).
- **Aktuell**, **Lernstatus** und **Datensätze mit falschen Antworten**.
- **iCloud-Synchronisierung** (optional, Einstellungen → Lernstatistiken): Wenn Sie bei derselben Apple-ID angemeldet sind, werden **Favoriten**, **Quizfortschritt**, **Thema** und **Anzeigeeinstellungen** (Sprache, Shell-Plattform, Favoritenbereich, Liste/Raster) auf **iPhone, iPad und Mac** synchronisiert. Konflikte werden automatisch zusammengeführt (z. B. Favoritenzusammenführung). Pro Gerät deaktivieren, ohne andere zu beeinträchtigen. Erfordert iCloud; Befehlsbibliotheken bleiben vollständig offline.

### macOS-Desktop-Erlebnis

Native **macOS 13.0+** App (nicht Mac Catalyst):

- **Sidebar shell** — Commands, Categories, Daily Quiz and Settings in a `NavigationSplitView` layout.
- **Fenstergröße** – mindestens **900×560**, Standard **1100×720**; veränderbares Desktop-Fenster.
- **Erweiterte Tastaturkürzel** – **⌘,** Einstellungen; **⌘[** / **Esc** zurück; **⌘← / ⌘→** vorherige/nächste Kategorie; Quiztasten **1–4**, **⌘R** neu mischen, **Zurück** zur nächsten Frage.
- **Schalter im Stil der Systemeinstellungen** und für den Desktop optimierte Blätter.
- **Share** via the macOS share picker; **feedback** via `mailto:` or your mail client.

**Mac limitations (by design):** Home Screen **widgets**, **Home Screen quick actions**, and **alternate app icons** are **iOS/iPad only**. Settings shows a notice — configure widgets on iPhone or iPad.

### iPhone & iPad

- **Tab-Leiste**-Navigation (Befehle / Kategorien / Quiz / Einstellungen).
- **5 Startbildschirm- und Sperrbildschirm-Widgets** mit konfigurierbarer Shell-Bibliothek und täglichem Befehls-Shuffle (iOS 17+).
- **Schnellaktionen auf dem Startbildschirm** – bis zu 4 von 7 Optionen.
- **6 App-Symbole** – Standard plus 5 Alternativen.
- **Haptisches Feedback** zu wichtigen Aktionen.

### URL-Schema

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### Themen und Sprache

- **15 Farbvoreinstellungen** + **benutzerdefinierter Akzent**; Hell / Dunkel / System.
- **UI- und Inhaltssprache:** Englisch, 简体中文, 繁體中文 oder System – Auswahl unter **Einstellungen → Sprache** auf **iOS/iPad**; Einstellung **synchronisiert sich über iCloud mit dem Mac**, wenn aktiviert.

## Systemanforderungen

| Plattform | Mindestens | Notizen |
|----------|---------|-------|
| iPhone/iPad | iOS 16.0+ | Für Widgets ist iOS 17.0+ erforderlich |
| Mac | macOS 13.0+ | Native Seitenleisten-App; keine Widgets |
| Autofokus suchen (⌘F) | iOS 17.0+ / macOS 14.0+ | Frühere Betriebssysteme öffnen die Suche; Möglicherweise ist eine manuelle Fokussierung erforderlich |

## Tastaturkürzel

**Alle Plattformen (iPad-Tastatur und Mac-Menü):**

| Abkürzung | Aktion |
|----------|--------|
| ⌘F | Suche öffnen |
| ⌘1 | Befehle |
| ⌘2 | Kategorien |
| ⌘3 | Tägliches Quiz |
| ⌘4 | Einstellungen |

**Nur Mac:**

| Abkürzung | Aktion |
|----------|--------|
| ⌘, | Einstellungen |
| ⌘[ / Esc | Zurück |
| ⌘← / ⌘→ | Vorherige/nächste Kategorie |
| 1–4 | Quizantwort auswählen |
| ⌘R | Umbildungsquiz |
| Rückkehr | Nächste Quizfrage (nach der Beantwortung) |

## Kontaktieren Sie uns

- **In-App:** Einstellungen → Feedback senden
- **E-Mail:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[FAQ](faq) · [URL-Schema](url-scheme) · [Datenschutzerklärung](privacy)

</section>
<section lang="fr" markdown="1">

iLinux est une **application de référence et d'apprentissage de commandes shell** entièrement hors ligne et axée sur la confidentialité pour **Linux**, **Windows CMD/Batch** et **PowerShell** — sur **iPhone, iPad et Mac**. Parcourez **1 650+** commandes par langage de contenu, lisez la documentation Markdown, comparez les équivalents multiplateformes, répondez à des quiz quotidiens adaptés à chaque bibliothèque shell et suivez les favoris, l'état d'apprentissage et les mauvaises réponses. Les bibliothèques principales fonctionnent **sans aucun compte** ; la **synchronisation iCloud** facultative maintient les progrès alignés sur vos appareils Apple.

> **Important :** iLinux est une référence locale et un compagnon d'apprentissage. Il vous aide à rechercher et à étudier les commandes shell sur vos appareils. **Il ne se connecte pas et n'exécute pas de commandes sur un terminal réel, un serveur distant ou toute autre machine.**

## Commencer

1. Ouvrez iLinux. Utilisez le menu **Plateforme Shell** dans la barre d'outils (icône du terminal) pour choisir **Linux**, **CMD/Batch** ou **PowerShell**.
2. Parcourez les commandes depuis **Commandes** ou passez à **Catégories** pour une exploration thématique. Sur **Mac**, sélectionnez une section dans la **barre latérale** au lieu des onglets inférieurs.
3. Ouvrez n'importe quelle commande pour lire son résumé, la documentation complète de Markdown et ses **équivalents multiplateformes** (si disponibles).
4. Accédez au **Quiz quotidien** pour vous entraîner avec le jeu de quiz d'aujourd'hui pour la **plate-forme shell actuelle**.
5. Appuyez sur **⌘F** (ou appuyez sur la loupe sur iOS) pour effectuer une recherche par nom de commande ou par description.
6. Marquez une commande pour l'ajouter aux **Favoris** ; définissez le **statut d'apprentissage** (Non appris / Appris / Maîtrisé) à partir de la page de détail ou de la liste des actions.
7. Ouvrez **Paramètres** pour personnaliser le thème, la langue (iOS/iPad), la disposition de la liste/grille, la portée des favoris, la **synchronisation iCloud**, la bibliothèque de shell de widgets (iOS/iPad) et les raccourcis de l'écran d'accueil (iOS/iPad).

## Bibliothèques de commandes

Chaque langue de contenu (anglais, chinois simplifié, chinois traditionnel) propose trois bibliothèques hors ligne :

| Plateforme coquille | Commandes | Catégories |
|----------------|----------|------------|
| **Linux** | 1050 | 14 |
| **CMD / Lot** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **Total** | **1650+** | par plateforme |

Changez de bibliothèque depuis la barre d'outils sur **Commandes**, **Catégories** ou **Daily Quiz**. Votre choix persiste et pilote la recherche, les catégories, les questions de quiz et (sur iOS/iPad) le contenu des widgets.

### Catégories Linux (14)

| # | Catégorie |
|---|----------|
| 1 | Gestion des fichiers |
| 2 | Transfert de fichiers |
| 3 | Éditeur de fichiers |
| 4 | Compression de fichiers |
| 5 | Gestion du système |
| 6 | Paramètres système |
| 7 | Communication réseau |
| 8 | Gestion des disques |
| 9 | Maintenance des disques |
| 10 | Courriel et Usenet |
| 11 | Nuage et conteneurs |
| 12 | Sécurité et audit |
| 13 | Surveillance et observabilité |
| 14 | Outils de développement |

Les bibliothèques Windows **CMD** et **PowerShell** utilisent leurs propres ensembles de catégories (10 catégories chacune).

## Caractéristiques

### Équivalents multiplateformes

**Plus de 100 groupes équivalents** relient les commandes Linux, CMD et PowerShell — par exemple `ls` ↔ `dir` ↔ `Get-ChildItem`. La barre **Équivalents** sur les pages de détails des commandes vous permet d'accéder à une autre plate-forme en un seul clic.

### Commandes

- **Index A–Z** — Sections facultatives **Favoris** et **Récent** (basculer dans Paramètres).
- **Vues liste et grille** — **1 à 6 colonnes sur iPhone**, **1 à 8 sur iPad et Mac** (chaque appareil se souvient indépendamment).
- **Filtres rapides** — Tous, Favoris, Récents, Non appris.
- **Recherche en texte intégral** — Dans la bibliothèque shell actuelle ; les résultats sont mis à jour au fur et à mesure que vous tapez.
- **Détail de la commande** — Résumé + Markdown avec coloration syntaxique.
- **Statut d'apprentissage** — Non appris/appris/maîtrisé.
- **Partager** — Exportez un **fichier Markdown** ou une **carte de partage PNG stylisée**.

### Quiz quotidien

- Ensemble de quiz quotidien **porté sur la plate-forme shell active**.
- Types de questions **Résumé du match** et **Signification de l'option de correspondance**.
- **Random Refresh** et **Perfect Streak** (par plateforme).
- Mauvaises réponses enregistrées dans le **Cahier de mauvaises réponses**.

### Progression de l'apprentissage et synchronisation iCloud

- **Favoris** avec **portée** (toutes les plateformes par rapport à la plateforme actuelle uniquement).
- **Récent**, **état d'apprentissage** et **enregistrements de mauvaises réponses**.
- **Synchronisation iCloud** (facultatif, Paramètres → Statistiques d'apprentissage) : lorsque vous êtes connecté au même identifiant Apple, synchronise les **favoris**, la **progression du quiz**, le **thème** et les **préférences d'affichage** (langue, plate-forme shell, portée des favoris, liste/grille) sur **iPhone, iPad et Mac**. Les conflits fusionnent automatiquement (par exemple union des favoris). Désactivez par appareil sans affecter les autres. Nécessite iCloud ; les bibliothèques de commandes restent entièrement hors ligne.

### Expérience de bureau macOS

Application native **macOS 13.0+** (pas Mac Catalyst) :

- **Sidebar shell** — Commands, Categories, Daily Quiz and Settings in a `NavigationSplitView` layout.
- **Dimensionnement de la fenêtre** — minimum **900×560**, par défaut **1100×720** ; fenêtre de bureau redimensionnable.
- **Raccourcis clavier étendus** — **⌘,** Paramètres ; **⌘[** / **Esc** retour ; **⌘← / ⌘→** catégorie précédente/suivante ; touches de quiz **1–4**, remaniement **⌘R**, **Retour** question suivante.
- **Bascules de style Paramètres système** et feuilles optimisées pour le bureau.
- **Partager** via le sélecteur de partage macOS ; **commentaires** via `mailto:` ou votre client de messagerie.

**Limites Mac (de par leur conception) :** Les **widgets** de l'écran d'accueil, les **actions rapides de l'écran d'accueil** et les **icônes d'applications alternatives** sont **iOS/iPad uniquement**. Les paramètres affichent un avis : configurez les widgets sur iPhone ou iPad.

### iPhone et iPad

- Navigation **Barre d'onglets** (Commandes / Catégories / Quiz / Paramètres).
- **5 widgets d'écran d'accueil et d'écran de verrouillage** avec bibliothèque de shell configurable et lecture aléatoire des commandes quotidiennes (iOS 17+).
- **Actions rapides sur l'écran d'accueil** : jusqu'à 4 options sur 7.
- **6 icônes d'application** — par défaut plus 5 alternatives.
- **Retour haptique** sur les actions clés.

### Schéma d'URL

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### Thèmes et langue

- **15 préréglages de couleurs** + **accent personnalisé** ; Clair/Obscur/Système.
- **Langue de l'interface utilisateur et du contenu :** Anglais, 简体中文, 繁體中文 ou Système — sélecteur dans **Paramètres → Langue** sur **iOS/iPad** ; préférence **se synchronise avec Mac via iCloud** lorsqu'elle est activée.

## Configuration système requise

| Plateforme | Minimum | Remarques |
|----------|---------|-------|
| iPhone/iPad | iOS 16.0+ | Les widgets nécessitent iOS 17.0+ |
| Mac | macOS 13.0+ | Application de barre latérale native ; pas de widget |
| Rechercher la mise au point automatique (⌘F) | iOS 17.0+ / macOS 14.0+ | Un système d'exploitation antérieur ouvre la recherche ; une mise au point manuelle peut être nécessaire |

## Raccourcis clavier

**Toutes les plateformes (clavier iPad et menu Mac) :**

| Raccourci | Action |
|----------|--------|
| ⌘F | Ouvrir la recherche |
| ⌘1 | Commandes |
| ⌘2 | Catégories |
| ⌘3 | Quiz quotidien |
| ⌘4 | Paramètres |

**Mac uniquement :**

| Raccourci | Action |
|----------|--------|
| ⌘, | Paramètres |
| ⌘[ / Échap | Retour |
| ⌘← / ⌘→ | Catégorie précédente / suivante |
| 1–4 | Sélectionnez la réponse au quiz |
| ⌘R | Remaniement du quiz |
| Retour | Question suivante du quiz (après avoir répondu) |

## Contactez-nous

- **Dans l'application :** Paramètres → Envoyer des commentaires
- **E-mail :** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[FAQ](faq) · [Schéma d'URL](url-scheme) · [Politique de confidentialité](privacy)

</section>
<section lang="tr" markdown="1">

iLinux, **iPhone, iPad ve Mac** üzerinde **Linux**, **Windows CMD/Batch** ve **PowerShell** için gizliliğe öncelik veren, tamamen çevrimdışı bir **kabuk komut referansı ve öğrenme uygulamasıdır**. İçerik dili başına **1650+** komutlara göz atın, Markdown belgelerini okuyun, platformlar arası eşdeğerleri karşılaştırın, her kabuk kitaplığını kapsayan günlük sınavlara katılın ve favorileri, öğrenme durumunu ve yanlış yanıtları izleyin. Çekirdek kitaplıklar **herhangi bir hesap olmadan** çalışır; isteğe bağlı **iCloud senkronizasyonu** ilerlemenin Apple aygıtlarınız arasında uyumlu olmasını sağlar.

> **Önemli:** iLinux yerel bir referans ve öğrenme yardımcısıdır. Cihazlarınızda kabuk komutlarını aramanıza ve incelemenize yardımcı olur. **Gerçek bir terminale, uzak sunucuya veya başka bir makineye bağlanmaz veya komutları yürütmez.**

## Başlarken

1. iLinux'u açın. **Linux**, **CMD/Batch** veya **PowerShell**'i seçmek için araç çubuğundaki (terminal simgesi) **Shell platformu** menüsünü kullanın.
2. **Komutlar** bölümünden komutlara göz atın veya konuya dayalı keşif için **Kategoriler**'e geçin. **Mac**'te alt sekmeler yerine **kenar çubuğundan** bir bölüm seçin.
3. Özetini, tam Markdown belgelerini ve **platformlar arası eşdeğerlerini** (varsa) okumak için herhangi bir komutu açın.
4. **Mevcut kabuk platformu** için bugünün test seti ile pratik yapmak için **Günlük Test**'e gidin.
5. Komut adı veya açıklamasına göre arama yapmak için **⌘F** tuşuna basın (veya iOS'ta büyütece dokunun).
6. **Favoriler**'e eklemek için bir komuta yıldız ekleyin; Ayrıntı sayfasından veya liste eylemlerinden **öğrenme durumunu** (Öğrenilmemiş / Öğrenilmiş / Uzmanlaşmış) olarak ayarlayın.
7. Temayı, dili (iOS/iPad), liste/tablo düzenini, sık kullanılanlar kapsamını, **iCloud senkronizasyonunu**, widget kabuk kitaplığını (iOS/iPad) ve Ana Ekran kısayollarını (iOS/iPad) özelleştirmek için **Ayarlar**'ı açın.

## Komut Kitaplıkları

Her içerik dili (İngilizce, Basitleştirilmiş Çince, Geleneksel Çince) üç çevrimdışı kitaplık gönderir:

| Kabuk platformu | Komutlar | Kategoriler |
|----------------|----------|------------|
| **Linux** | 1050 | 14 |
| **CMD / Toplu** | 300 | 10 |
| **PowerShell** | 300 | 10 |
| **Toplam** | **1650+** | platform başına |

Kitaplıkları araç çubuğundan **Komutlar**, **Kategoriler** veya **Günlük Sınav** üzerinden değiştirin. Seçiminiz kalıcı olur ve aramayı, kategorileri, sınav sorularını ve (iOS/iPad'de) widget içeriğini yönlendirir.

### Linux kategorileri (14)

| # | Kategori |
|---|----------|
| 1 | Dosya Yönetimi |
| 2 | Dosya Aktarımı |
| 3 | Dosya Düzenleyici |
| 4 | Dosya Sıkıştırma |
| 5 | Sistem Yönetimi |
| 6 | Sistem Ayarları |
| 7 | Ağ İletişimi |
| 8 | Disk Yönetimi |
| 9 | Disk Bakımı |
| 10 | E-posta ve Usenet |
| 11 | Bulut ve Konteynerler |
| 12 | Güvenlik ve Denetim |
| 13 | İzleme ve Gözlemlenebilirlik |
| 14 | Geliştirme Araçları |

Windows **CMD** ve **PowerShell** kitaplıkları kendi kategori kümelerini kullanır (her biri 10 kategori).

## Özellikler

### Platformlar Arası Eşdeğerler

**100+ equivalent groups** link Linux, CMD and PowerShell commands — for example `ls` ↔ `dir` ↔ `Get-ChildItem`. The **Equivalents** bar on command detail pages lets you jump to another platform in one tap or click.

### Komutlar

- **A–Z Dizini** — İsteğe bağlı **Favoriler** ve **Son** bölümleri (Ayarlar'da geçiş yapın).
- **Liste ve Tablo Görünümleri** — **iPhone'da 1-6 sütun**, **iPad ve Mac'te 1-8 sütun** (her cihaz bağımsız olarak hatırlar).
- **Hızlı Filtreler** — Tümü, Favoriler, En Yeniler, Öğrenilmemişler.
- **Tam Metin Arama** — Geçerli kabuk kitaplığında; siz yazdıkça sonuçlar güncellenir.
- **Komut Ayrıntısı** — Özet + Sözdizimi vurgulamalı İşaretleme.
- **Öğrenim Durumu** — Öğrenilmemiş / Öğrenilmiş / Uzmanlaşmış.
- **Paylaş** — **Markdown dosyasını** veya **stillendirilmiş PNG paylaşım kartını** dışa aktarın.

### Günlük Sınav

- Günlük test seti **aktif kabuk platformunu kapsamaktadır**.
- **Eşleşme Özeti** ve **Eşleşme Seçeneği Anlamı** soru türleri.
- **Rastgele Yenileme** ve **Mükemmel Seri** (platform başına).
- Yanlış cevaplar **Yanlış Cevap Defteri**'ne kaydedilir.

### Öğrenme İlerlemesi ve iCloud Senkronizasyonu

- **Kapsam** ile **Favoriler** (tüm platformlar ve yalnızca mevcut platform).
- **En son**, **öğrenme durumu** ve **yanlış cevap kayıtları**.
- **iCloud Senkronizasyonu** (isteğe bağlı, Ayarlar → Öğrenme istatistikleri): aynı Apple kimliğiyle oturum açtığınızda **iPhone, iPad ve Mac** arasında **favoriler**, **sınav ilerlemesi**, **tema** ve **görüntüleme tercihleri** (dil, kabuk platformu, sık kullanılanlar kapsamı, liste/tablo) senkronize edilir. Çatışmalar otomatik olarak birleşir (örneğin, favorilerin birleşmesi). Başkalarını etkilemeden cihaz başına devre dışı bırakın. iCloud'u gerektirir; komut kitaplıkları tamamen çevrimdışı kalır.

### macOS Masaüstü Deneyimi

Yerel **macOS 13.0+** uygulaması (Mac Catalyst değil):

- **Sidebar shell** — Commands, Categories, Daily Quiz and Settings in a `NavigationSplitView` layout.
- **Pencere boyutlandırma** — minimum **900×560**, varsayılan **1100×720**; yeniden boyutlandırılabilir masaüstü penceresi.
- **Genişletilmiş klavye kısayolları** — **⌘,** Ayarlar; **⌘[** / **Esc** geri; **⌘← / ⌘→** önceki/sonraki kategori; test tuşları **1–4**, **⌘R** yeniden karıştırma, **Geri dön** sonraki soru.
- **Sistem Ayarları tarzı geçişler** ve masaüstü için optimize edilmiş sayfalar.
- **Share** via the macOS share picker; **feedback** via `mailto:` or your mail client.

**Mac sınırlamaları (tasarım gereği):** Ana Ekran **widget'lar**, **Ana Ekran hızlı eylemleri** ve **alternatif uygulama simgeleri** **yalnızca iOS/iPad'dir**. Ayarlar bir bildirim gösteriyor; iPhone veya iPad'de widget'ları yapılandırın.

### iPhone ve iPad

- **Sekme çubuğu** gezinme (Komutlar / Kategoriler / Test / Ayarlar).
- **5 Ana Ekran ve Kilit Ekranı widget'ı**, yapılandırılabilir kabuk kitaplığı ve Günlük Komut karıştırma (iOS 17+) ile.
- **Ana Ekrandaki hızlı işlemler** — 7 seçenekten en fazla 4 tanesi.
- **6 uygulama simgesi** — varsayılan artı 5 alternatif.
- Temel eylemler hakkında **dokunsal geri bildirim**.

### URL Şeması

`ilinux://` deep links work on **iOS, iPad and Mac** (command detail with optional `platform=`, quiz, favourites, wrong book). Home Screen quick-action-only URLs (`search`, `categories`, `feedback`, `review`) remain **iOS/iPad only**. See [URL Scheme Reference](url-scheme).

### Temalar ve Dil

- **15 renk ön ayarı** + **özel vurgu**; Açık / Koyu / Sistem.
- **Kullanıcı arayüzü ve içerik dili:** İngilizce, 简体中文, 繁體中文 veya Sistem — **iOS/iPad**'de **Ayarlar → Dil** bölümündeki seçici; tercih **etkinleştirildiğinde iCloud aracılığıyla Mac ile senkronize edilir**.

## Sistem Gereksinimleri

| platformu | Asgari | Notlar |
|----------|---------|-------|
| iPhone / iPad | iOS 16.0+ | Widget'lar iOS 17.0+ gerektirir |
| Mac | macOS 13.0+ | Yerel kenar çubuğu uygulaması; widget yok |
| Otomatik odaklamayı ara (⌘F) | iOS 17.0+ / macOS 14.0+ | Önceki işletim sistemi aramayı açar; manuel odaklama gerekebilir |

## Klavye Kısayolları

**Tüm platformlar (iPad klavyesi ve Mac menüsü):**

| Kısayol | Eylem |
|----------|--------|
| ⌘F | Aramayı aç |
| ⌘1 | Komutlar |
| ⌘2 | Kategoriler |
| ⌘3 | Günlük Sınav |
| ⌘4 | Ayarlar |

**Yalnızca Mac:**

| Kısayol | Eylem |
|----------|--------|
| ⌘, | Ayarlar |
| ⌘[ / Esc | Geri |
| ⌘← / ⌘→ | Önceki / sonraki kategori |
| 1–4 | Test cevabını seçin |
| ⌘R | Testi yeniden düzenle |
| Dönüş | Sonraki sınav sorusu (cevapladıktan sonra) |

## Bize Ulaşın

- **Uygulama İçi:** Ayarlar → Geri Bildirim Gönder
- **E-posta:** [AppleOSer@gmail.com](mailto:AppleOSer@gmail.com)

[SSS](faq) · [URL Şeması](url-scheme) · [Gizlilik Politikası](privacy)

</section>
