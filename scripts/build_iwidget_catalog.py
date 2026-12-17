#!/usr/bin/env python3
"""Build /iWidget/blocks/ from the iWidget editor and its localization.

Reads block names, template-set names, and inspector strings from the app
repo. Re-run after iWidget adds a block or a setting:

    python3 scripts/build_iwidget_catalog.py
"""

from __future__ import annotations

import html
import re
from collections import defaultdict
from pathlib import Path

import opencc

ROOT = Path(__file__).resolve().parents[1]
APP = Path("/Users/HTC/Documents/Programing/HTCiOS/iWidget")
EDITOR = APP / "iWidget" / "Editor"
STRINGS = {
    "zh-CN": APP / "iWidget/zh-Hans.lproj/Localizable.strings",
    "zh-TW": APP / "iWidget/zh-Hant.lproj/Localizable.strings",
    "en": APP / "iWidget/en.lproj/Localizable.strings",
}
OUT = ROOT / "iWidget" / "blocks" / "index.html"
TW = opencc.OpenCC("s2twp")


def polish_tw(text: str) -> str:
    """Match the site and the app's own Traditional labels. OpenCC turns 组件 into 元件."""
    return (
        text.replace("愛元件", "愛組件")
        .replace("編輯小元件", "編輯小工具")
        .replace("小元件", "小工具")
        .replace("元件庫", "組件庫")
        .replace("我的元件", "我的組件")
        .replace("元件邊距", "組件邊距")
        .replace("新增到我的組件", "添加到我的組件")
        .replace("重新整理元件", "刷新工具")
        .replace("自選鎖屏元件", "自選鎖定畫面組件")
        .replace("鎖屏", "鎖定畫面")
        .replace("電臺", "電台")
        .replace("新新增", "新添加")
    )

# Palette families, same order as BlockPaletteCatalogDirectory.allFamilies.
# (category, family_id, member kinds, launch style raw values)
FAMILIES: list[tuple[str, str, list[str], list[str]]] = [
    ("date", "solarDay", ["solarDay"], []),
    ("date", "solarDate", ["solarDate", "solarYear", "solarMonth"], []),
    ("date", "dateLine", ["dateLine"], []),
    ("date", "weekday", ["weekday"], []),
    ("date", "dayCaption", ["dayCaption"], []),
    ("date", "monthGrid", ["monthGrid"], []),
    ("date", "weekStrip", ["weekStrip"], []),
    ("date", "calendarEvents", ["calendarEvents"], []),
    ("date", "holidayBadge", ["holidayBadge"], []),
    ("date", "yearProgress", ["yearProgress"], []),
    ("time", "clock", ["clock", "clockHour", "clockMinute", "clockSecond", "clockMeridiem"], []),
    ("time", "analogClock", ["analogClock"], []),
    ("time", "countdown", ["countdown"], []),
    ("time", "timer", ["timer"], []),
    ("time", "offWork", ["offWork"], []),
    ("time", "refreshTime", ["refreshTime"], []),
    ("time", "dayProgress", ["dayProgress"], []),
    ("lunar", "lunar", ["lunar", "lunarYear", "lunarMonth", "lunarDay", "ganZhi"], []),
    ("lunar", "almanac", ["almanac", "almanacYi", "almanacJi", "almanacJiShen", "almanacXiongSha"], []),
    ("lunar", "almanacHour", ["almanacHour", "almanacHourGanZhi", "almanacHourYi", "almanacHourJi"], []),
    ("lunar", "almanacStatus", ["almanacStatus"], []),
    ("lunar", "almanacMeta", ["almanacMeta"], []),
    ("lunar", "auspiciousDirections", ["auspiciousDirections"], []),
    ("lunar", "nextEvent", ["nextEvent"], []),
    ("lunar", "nextTerm", ["nextTerm"], []),
    ("lunar", "holidayCountdown", ["holidayCountdown"], []),
    ("lunar", "upcomingStrip", ["upcomingStrip"], []),
    ("lunar", "termPeriod", ["termPeriod"], []),
    ("lunar", "termPoem", ["termPoem"], []),
    ("lunar", "seasonMark", ["seasonMark"], []),
    ("lunar", "wuHou", ["wuHou"], []),
    ("lunar", "moonPhase", ["moonPhase"], []),
    ("weather", "weatherTemperature", ["weatherTemperature"], []),
    ("weather", "weatherSymbol", ["weatherSymbol"], []),
    ("weather", "weatherCondition", ["weatherCondition"], []),
    ("weather", "weatherHighLow", ["weatherHighLow"], []),
    ("weather", "weatherPlace", ["weatherPlace"], []),
    ("weather", "hourlyForecast", ["hourlyForecast"], []),
    ("weather", "dailyForecast", ["dailyForecast"], []),
    ("weather", "temperatureChart", ["temperatureChart"], []),
    ("weather", "precipitation", ["precipitation"], []),
    ("weather", "weatherDetail", ["weatherDetail"], []),
    ("weather", "sunTimes", ["sunTimes"], []),
    ("container", "stack", ["stack"], ["threeDStack"]),
    ("container", "menuPages", ["menuPages"], []),
    ("container", "flipPages", ["flipPages"], []),
    ("container", "splitReveal", ["splitReveal"], []),
    ("container", "expansionCenter", ["expansionCenter"], []),
    ("container", "edgeDrawer", ["edgeDrawer"], []),
    ("launch", "launchApp", ["launchApp"], []),
    ("launch", "launchRow", ["launchRow"], ["horizontal", "vertical"]),
    ("launch", "launchOrbit", ["launchOrbit"], [
        "circle", "dualRing", "tripleRing", "ellipse", "square", "diamond",
        "hexagon", "star", "arc", "arcClock", "spiral", "dial", "photoRing",
    ]),
    ("launch", "launchScatter", ["launchScatter"], ["grid", "honeycomb", "sunflower", "wave", "heart"]),
    ("launch", "threeDLauncher", ["stack"], ["threeDLauncher"]),
    ("launch", "storefront", ["storefront"], []),
    ("device", "battery", ["battery"], []),
    ("device", "storage", ["storage"], []),
    ("device", "memory", ["memory"], []),
    ("device", "processor", ["processor"], []),
    ("device", "thermal", ["thermal"], []),
    ("device", "deviceInfo", ["deviceInfo"], []),
    ("device", "connectivity", ["connectivity"], []),
    ("device", "gauge", ["gauge"], []),
    ("network", "networkStatus", ["networkStatus"], []),
    ("network", "networkType", ["networkType"], []),
    ("network", "networkIP", ["networkIP"], []),
    ("network", "networkDownload", ["networkDownload"], []),
    ("network", "networkUpload", ["networkUpload"], []),
    ("network", "networkQuality", ["networkQuality"], []),
    ("health", "steps", ["steps"], []),
    ("health", "activityMetric", ["activityMetric"], []),
    ("health", "activityTrend", ["activityTrend"], []),
    ("health", "heartRate", ["heartRate"], []),
    ("health", "bloodOxygen", ["bloodOxygen"], []),
    ("health", "sleep", ["sleep"], []),
    ("health", "hydration", ["hydration"], []),
    ("media", "photoFrame", ["photoFrame"], []),
    ("media", "music", ["music"], []),
    ("media", "radio", ["radio"], []),
    ("media", "reminders", ["reminders"], []),
    ("media", "reader", ["reader"], []),
    ("decor", "text", ["text"], []),
    ("decor", "greeting", ["greeting"], []),
    ("decor", "divider", ["divider"], []),
    ("decor", "sticker", ["sticker"], []),
    ("decor", "cutoutSticker", ["cutoutSticker"], []),
    ("decor", "shape", ["shape"], []),
    ("decor", "frameDecoration", ["frameDecoration"], []),
    ("decor", "secondRing", ["secondRing"], []),
    ("decor", "spinner", ["spinner"], []),
    ("decor", "riceGrid", ["riceGrid"], []),
]

CAT_KEY = {
    "date": "block.category.date",
    "time": "palette.category.time",
    "lunar": "palette.category.lunar",
    "weather": "block.category.weather",
    "container": "palette.category.container",
    "launch": "block.category.launch",
    "device": "block.category.device",
    "network": "block.category.network",
    "health": "block.category.health",
    "media": "palette.category.media",
    "decor": "block.category.decor",
}

# What the block is for. zh-CN; English is authored, zh-TW is converted.
PURPOSE_ZH: dict[str, str] = {
    "solarDay": "桌面上的大号公历「日」。月份和星期可以叠在数字上、排在旁边，或分成上下两行。",
    "solarYear": "单独的公历年份，方便和大号「日」拆开排。可选四位数字或更短的写法。",
    "solarMonth": "单独的公历月份。可以是数字，也可以是月份名称。",
    "solarDate": "一整行公历日期。年、月也可以拆成旁边的两块积木，各自改样式。",
    "weekday": "星期。可以是「周一」这种短字，或带上今天是今年第几天。",
    "holidayBadge": "今天的休、班或节日名。显示完整称呼、短标，或只留节日名称。",
    "monthGrid": "一整月的格子。可标今天、显示农历或节日，并可选系统日历里的日程。点一天会打开那天。",
    "weekStrip": "只排这一周。适合中号小组件的日期条，今天的强调方式和月历相同。",
    "yearProgress": "今年已经过了多少。可以是环、条或数字，按周一起算或按天算。",
    "dayCaption": "一行把公历、农历或节气收成短句，适合放在大数字旁边当说明。",
    "dateLine": "按你勾选的字段拼一条日期长句，例如月、日、星期、农历和节气。字段和顺序都能改。",
    "calendarEvents": "读取这台设备「日历」里即将到来的日程，含订阅日历和生日。只在主屏幕。授权用「完全访问」。换设备后要重新勾选日历。日程标题不会写进设计，也不会进 iCloud。",
    "clock": "数字时钟。24 小时或 12 小时、是否补零、要不要秒，都可以拆开。点开还能换成翻页钟。",
    "clockHour": "只显示小时，给想自己排「时 : 分 : 秒」的版式用。",
    "clockMinute": "只显示分钟。",
    "clockSecond": "只显示秒。桌面会按系统允许的频率刷新。",
    "clockMeridiem": "上午 / 下午。12 小时制时使用；可以是 AM/PM，或中文时段。",
    "analogClock": "表盘时钟。刻度、指针、数字和中心都可以换，也有现成的表盘样式。",
    "countdown": "某一天还剩多久，或已经过了多久。日期用公历或农历，可重复（每年、每月）或只发生一次。点按默认可在多条倒数之间切换。条目在「今日 → 倒数日」里管理。",
    "timer": "从现在起数一段时间，或做一个翻页计时。到点后的样子在这块积木里设。",
    "offWork": "按每个星期设置上下班时间，显示距上班、距下班、已下班或休息。主屏幕和锁屏都能放。放假不会自动跳过，把当天关掉；跨过午夜要打开「结束于次日」。",
    "refreshTime": "这块小组件上次更新的时间。点按会请求刷新。天气、步数刚改完、又想马上看到新数字时有用。",
    "dayProgress": "今天过去了百分之几。从你设定的一天起点算到终点，可画成环或弧。",
    "lunar": "农历月和日，例如「冬月二十」。风格可以更短或带年份。年、月、日和干支也能拆开。",
    "lunarYear": "单独的农历年份，含生肖时会写在年份旁。",
    "lunarMonth": "单独的农历月份。可以带「腊月」这种前缀，或只留月份。",
    "lunarDay": "单独的农历日，初一到三十的写法跟农历积木同一套风格。",
    "ganZhi": "今天的干支。可以写全年柱，或收成更短的一行。",
    "nextEvent": "下一个节日或节气的名字和还有几天。可上下排，或挤在一行。",
    "nextTerm": "只看下一个节气，不含普通节日。",
    "holidayCountdown": "距离下一个放假日还有多久。",
    "upcomingStrip": "把接下来的节日、节气和休班排成一条。法定假期可以并在一起。",
    "almanac": "黄历一行总览。宜、忌、吉神、凶煞可以留在这一块里，也可以拆成旁边的小块。",
    "almanacYi": "只显示今天的「宜」。",
    "almanacJi": "只显示今天的「忌」。",
    "almanacJiShen": "只显示吉神。",
    "almanacXiongSha": "只显示凶煞。",
    "almanacHour": "当前时辰的干支，以及这个时辰的宜忌。会随钟点变化。",
    "almanacHourGanZhi": "只显示时辰干支。",
    "almanacHourYi": "只显示当前时辰的宜。",
    "almanacHourJi": "只显示当前时辰的忌。",
    "almanacStatus": "黄历里的建除十二神等当日状态，用很短的字标出来。",
    "almanacMeta": "胎神、冲煞、五行这类黄历附注，收成一小行。",
    "auspiciousDirections": "今天的吉方。财神、喜神、福神的方位可以分开开关。",
    "termPeriod": "当前节气走到了哪一段，用进度表示两节气之间的位置。",
    "termPoem": "当前节气的短句。字数不多，适合放在节气名旁边。",
    "seasonMark": "季节或月令的标记，用来给版式一个时令，而不是完整黄历。",
    "wuHou": "二十四节气里的七十二候，显示当前这一候。",
    "moonPhase": "今天的月相。可以是符号，或带上月相名称。",
    "weatherTemperature": "当前气温。单位跟着这块设计走，也可以在行为里改成摄氏或华氏。数据来自 Apple 天气。",
    "weatherSymbol": "天气符号。几种画风可选，符号可以在格子里单独挪位置。",
    "weatherCondition": "天气状况的文字，例如晴、小雨。",
    "weatherHighLow": "今天的最高温与最低温。",
    "weatherPlace": "天气所在的城市名。它不绘制预报，因此不会额外带上 Apple 天气署名。",
    "hourlyForecast": "逐小时预报，可横滑看前后时段。点按这块会刷新天气。",
    "dailyForecast": "未来几天的预报。",
    "temperatureChart": "把气温画成图。适合宽一点的格子。",
    "precipitation": "降水概率或降水量。",
    "weatherDetail": "湿度、体感、风等一组天气细节。",
    "sunTimes": "日出和日落。",
    "stack": "多页叠在同一块里，点按翻页。另有立体叠页。页码只留在这台设备，不进 iCloud，也不进导出的设计。小号和中号不共用页码。",
    "menuPages": "像主屏幕文件夹那样的多页图标或内容，一次只看当前页。",
    "flipPages": "整页翻转的容器。一块看板上，菜单分页、叠层、展开中心、侧展抽屉这四种加起来最多四个，页里不能再套一层。",
    "splitReveal": "左右或上下拉开，露出另一页。适合「封面 + 内容」的版式。",
    "expansionCenter": "点按中心后，图标沿弧线展开。可以做成一组快捷入口，也能挂上通知红点。",
    "edgeDrawer": "点分组展开，再点同一分组收起。适合把一天里常用的入口收在抽屉里。",
    "launchApp": "打开一个 App、一个链接，或一条快捷指令。可只留图标、只留名字，或两个都要。通知红点开在「显示」里，不是系统角标。",
    "launchRow": "一排或一行格子的启动入口，也可以排成多行。每个 App 各自计通知红点。",
    "launchOrbit": "把入口排成圆、椭圆、方、星、弧或螺旋。布局在添加时先选，放上去之后仍能改。",
    "launchScatter": "网格、蜂巢、向日葵、波浪或心形的自由启动。适合做一张「我的 App」壁纸。",
    "storefront": "一块积木对应一个 App Store 地区。点按会打开网页，并请 App Store 确认切换正在浏览的商店。不会改 Apple ID 的国家或地区、付款方式或订阅。",
    "battery": "这台设备的电量。可以是图标、数字或进度。",
    "storage": "剩余存储。布局有圆环、开口弧、进度条和纯数字。圆环可以按剩余空间分色。",
    "memory": "内存占用。",
    "processor": "处理器或芯片的名称与占用，用来做设备仪表，不是跑分。",
    "thermal": "设备温度档位。只反映系统给出的冷热状态。",
    "deviceInfo": "设备名称、系统版本等一行信息。显示哪些字段可以勾选。",
    "connectivity": "蜂窝、无线局域网、蓝牙是否可用，收成一组小图标。",
    "gauge": "把电量、存储或自定义数值画成仪表。表盘样式和原来的进度条可以互换。",
    "networkStatus": "当前是不是连着网络。",
    "networkType": "无线局域网还是蜂窝。",
    "networkIP": "本机 IP 地址。格子要留得下一整行数字。",
    "networkDownload": "下载方向的网络活动。",
    "networkUpload": "上传方向的网络活动。",
    "networkQuality": "连接质量的简要状态。",
    "steps": "今天的步数和距离，读健康里的步数。不授权就显示不出数字。目标在「设置 → 健康数据」。",
    "activityMetric": "活动能量等一项运动数字，读健康 App 里已有的记录。",
    "activityTrend": "把活动数字画成一段时间的趋势。",
    "heartRate": "最近的心率。没有手表或还没写入健康时，会显示暂无。",
    "bloodOxygen": "最近的血氧。来源和心率相同，只读、不上传。",
    "sleep": "最近一段睡眠。只读健康里的睡眠记录。",
    "hydration": "自己记今天喝了多少。账本留在这台设备，也可以把当天合计写入健康。不授权健康也能在本地记。",
    "photoFrame": "一张或多张照片。照片模式会裁切填满；贴纸模式完整显示透明图，并可伸出格子。轮播发生在小组件刷新时。",
    "music": "正在用 Apple Music 播放的曲子和封面。需要媒体资料权限。没在播时留空或显示占位。",
    "radio": "网络电台。填 HTTPS 地址或导入电台列表，点按后在爱组件里收听，打开时不会自动播放。分享设计时默认不带电台地址。只在主屏幕。",
    "reminders": "系统提醒事项。授权后点圆点就能完成，已完成的可以点回来。只在主屏幕。换设备后清单要重选。事项本身不进设计，也不进 iCloud。",
    "reader": "在小组件里读一本本地书，并可离线听。老板键能把正文立刻换成封面或一段伪装。进度可以按同一本书跨尺寸记住。",
    "text": "你写的一段字。字号、字重、颜色和渐变在外观里调，这块只管文字内容和对齐。",
    "greeting": "按时间变化的问候，例如早上、下午。文案可以改。",
    "divider": "一条分割线或留白，用来把日期和天气隔开。",
    "sticker": "一个符号或表情贴纸，用来点缀版式。",
    "cutoutSticker": "主体被抠出来的贴纸。适合人物或物件贴在壁纸上。没有透明通道的图仍会带底。",
    "shape": "色块和异形底板。在全屏里改顶点和圆角。实心底可以托住上面的字，方便做透明壁纸时仍能看清。",
    "frameDecoration": "画在内容外面的框。中心是空的，点按默认会穿过去。",
    "secondRing": "绕着内容转的秒环。中心是空的，点按默认穿过，不影响下面的钟。",
    "spinner": "持续转动的装饰。用来做表盘外圈或等待感，不表示真实进度。",
    "riceGrid": "练字用的米字格。默认一字一格，也可以整段放进同一个框。外框和米字线分开调。点按默认穿过。锁屏的圆形和长方形也能用。",
}

PURPOSE_EN: dict[str, str] = {
    "solarDay": "A large Gregorian day number. Month and weekday can overlay it, sit beside it, or stack above and below.",
    "solarYear": "The year on its own, so it can sit apart from the big day number.",
    "solarMonth": "The month on its own, as a number or a name.",
    "solarDate": "A full Gregorian date. Year and month can also be split into their own blocks.",
    "weekday": "The weekday, short or with the day-of-year.",
    "holidayBadge": "Rest, work, or the festival name for today.",
    "monthGrid": "A month of days. Mark today, show lunar or festivals, and optionally events from Calendar. Tap a day to open it.",
    "weekStrip": "Just this week. Uses the same today marker as the month grid.",
    "yearProgress": "How much of the year has passed, as a ring, a bar, or a number.",
    "dayCaption": "A short line that combines the Gregorian date, lunar date, or solar term.",
    "dateLine": "A date sentence built from the fields you turn on, in the order you choose.",
    "calendarEvents": "Upcoming events from Calendar on this device, including subscribed calendars and birthdays. Home Screen only. Grant full access. Choose the calendars again on a new device. Event titles are not stored in the design or in iCloud.",
    "clock": "A digital clock. 12 or 24 hour, padded digits, and seconds can be split apart. It can also become a split-flap clock.",
    "clockHour": "Hours only, for a layout where you place hour, minute, and second yourself.",
    "clockMinute": "Minutes only.",
    "clockSecond": "Seconds only. The Home Screen refreshes as often as the system allows.",
    "clockMeridiem": "AM, PM, or a Chinese day-part. Used with the 12-hour clock.",
    "analogClock": "A clock face. Ticks, hands, numerals, and the center can change, and there are ready-made faces.",
    "countdown": "Days until or since a date. Solar or lunar, repeating or once. Tap steps through your countdowns. Edit the list in Today → Countdowns.",
    "timer": "A countdown from now, including a split-flap timer.",
    "offWork": "Work and off hours for each weekday: time until work, until off, already off, or a rest day. Home Screen and Lock Screen. Holidays are not skipped automatically — turn that weekday off. Overnight shifts need “ends next day”.",
    "refreshTime": "When this widget last updated. Tap asks the system to refresh.",
    "dayProgress": "How much of today has passed, from the start and end you set, as a ring or an arc.",
    "lunar": "Lunar month and day. Year, month, day, and stems-branches can be split out.",
    "lunarYear": "The lunar year on its own, with the zodiac when you want it.",
    "lunarMonth": "The lunar month on its own, with or without its prefix.",
    "lunarDay": "The lunar day on its own.",
    "ganZhi": "Today’s stems and branches, full or compact.",
    "nextEvent": "The next festival or solar term, and how many days away.",
    "nextTerm": "The next solar term only.",
    "holidayCountdown": "Days until the next rest day.",
    "upcomingStrip": "A strip of upcoming festivals, solar terms, and rest days.",
    "almanac": "A one-line almanac. Suitable, avoid, auspicious, and inauspicious can stay here or be split out.",
    "almanacYi": "Only what is suitable today.",
    "almanacJi": "Only what to avoid today.",
    "almanacJiShen": "Auspicious spirits only.",
    "almanacXiongSha": "Inauspicious influences only.",
    "almanacHour": "The current traditional hour, plus what suits that hour. It follows the clock.",
    "almanacHourGanZhi": "The current hour’s stems and branches only.",
    "almanacHourYi": "What suits the current hour.",
    "almanacHourJi": "What to avoid this hour.",
    "almanacStatus": "A short marker for today’s almanac status.",
    "almanacMeta": "A compact line for extra almanac notes such as clashes and elements.",
    "auspiciousDirections": "Today’s favorable directions. Wealth, joy, and fortune can be toggled separately.",
    "termPeriod": "How far the current solar term has progressed.",
    "termPoem": "A short line for the current solar term.",
    "seasonMark": "A season marker for the layout, not a full almanac.",
    "wuHou": "The current pentad inside the solar term.",
    "moonPhase": "Today’s moon phase, as a symbol or with its name.",
    "weatherTemperature": "The current temperature. The unit belongs to this design. Data comes from Apple Weather.",
    "weatherSymbol": "The weather symbol. Several drawing styles; the symbol can move inside its cell.",
    "weatherCondition": "The condition in words, such as clear or rain.",
    "weatherHighLow": "Today’s high and low.",
    "weatherPlace": "The city name. It does not draw a forecast, so it does not add the Apple Weather credit.",
    "hourlyForecast": "Hour by hour. Tap the block to refresh weather.",
    "dailyForecast": "The next few days.",
    "temperatureChart": "Temperature drawn as a chart. Give it a wide cell.",
    "precipitation": "Chance or amount of precipitation.",
    "weatherDetail": "Humidity, feels-like, wind, and related details.",
    "sunTimes": "Sunrise and sunset.",
    "stack": "Several pages in one block; tap to change page. A 3D stack is a separate style. The page index stays on this device — not in iCloud and not in an exported design. Small and medium do not share an index.",
    "menuPages": "Paged content, one page at a time.",
    "flipPages": "A container that turns a full page. Menu pages, stacks, expansion center, and edge drawer together are limited to four on one board, and a page cannot contain another of them.",
    "splitReveal": "Pull one side away to reveal another page.",
    "expansionCenter": "Tap the center and icons fan out on an arc. Notification dots can sit on those icons.",
    "edgeDrawer": "Tap a group to open it, tap the same group to close it.",
    "launchApp": "Open an app, a link, or a Shortcut. Icon, name, or both. The notification dot lives under Display — it is not the system badge.",
    "launchRow": "Launchers in a row, a column, or a grid. Each app keeps its own notification count.",
    "launchOrbit": "Launchers on a circle, ellipse, square, star, arc, or spiral.",
    "launchScatter": "A grid, honeycomb, sunflower, wave, or heart of launchers.",
    "storefront": "One App Store storefront. Tap opens the web page and asks the App Store to confirm a change of the store you are browsing. It does not change your Apple ID country, payment method, or subscriptions.",
    "battery": "This device’s battery, as an icon, a number, or a meter.",
    "storage": "Free storage: ring, open arc, bar, or digits. The ring can be colored by how much is left.",
    "memory": "Memory use.",
    "processor": "The chip name and a simple activity readout. Not a benchmark.",
    "thermal": "The thermal state the system reports.",
    "deviceInfo": "Device name, system version, and whichever other fields you leave on.",
    "connectivity": "Cellular, Wi-Fi, and Bluetooth as a small group of symbols.",
    "gauge": "Battery, storage, or a custom value as a gauge. Face styles can replace the plain meter.",
    "networkStatus": "Whether the device is on a network.",
    "networkType": "Wi-Fi or cellular.",
    "networkIP": "The local IP address. Leave a wide cell.",
    "networkDownload": "Download activity.",
    "networkUpload": "Upload activity.",
    "networkQuality": "A short read of connection quality.",
    "steps": "Today’s steps and walking distance from Health. Without permission the number stays empty. The goal is in Settings → Health.",
    "activityMetric": "One activity figure, such as move energy, from records already in Health.",
    "activityTrend": "That activity drawn over a stretch of time.",
    "heartRate": "The latest heart rate. With no watch data, it shows as unavailable.",
    "bloodOxygen": "The latest blood oxygen. Read-only, same source as heart rate.",
    "sleep": "The latest sleep record from Health.",
    "hydration": "A drink log for today. It stays on this device, and the day’s total can also be written to Health. Health permission is optional.",
    "photoFrame": "One or more photos. Photo mode crops to fill; sticker mode shows a transparent image whole and can spill past the cell. Slides change when the widget refreshes.",
    "music": "The song and artwork currently playing in Apple Music. Needs media access.",
    "radio": "Internet radio. Add an HTTPS address or a station list. Tap listens inside iWidget; opening the widget does not start audio. Shared designs omit station addresses unless you include them. Home Screen only.",
    "reminders": "Reminders. After you allow access, tap the circle to complete one, and tap again to undo. Home Screen only. Choose the lists again on a new device. The items themselves are not in the design or in iCloud.",
    "reader": "Read a local book on the widget, with optional offline listening. The boss key swaps the page for a cover or a disguise. Progress for the same book can be shared across sizes.",
    "text": "Your own words. Type size, weight, and color are in Appearance.",
    "greeting": "A greeting that changes with the time of day. The wording can be edited.",
    "divider": "A line or a gap between other blocks.",
    "sticker": "A symbol or emoji used as decoration.",
    "cutoutSticker": "A sticker whose subject has been cut out. An image without transparency still shows its background.",
    "shape": "A colored shape under other blocks. Edit points and corners in the full-screen editor. A solid shape keeps text readable on a transparent widget.",
    "frameDecoration": "A frame around content. The center is empty and taps pass through by default.",
    "secondRing": "A seconds ring around other content. Taps pass through the hollow center.",
    "spinner": "A spinning ornament. It is not a real progress value.",
    "riceGrid": "A character-practice grid. One character per cell, or a whole phrase in one frame. Frame and guide lines are separate. Taps pass through. Circular and rectangular Lock Screen sizes can use it too.",
}

SET_CATS = [
    ("weather", "天气", "Weather"),
    ("clock", "时间", "Time"),
    ("analog", "时间", "Time"),
    ("dayprogress", "时间", "Time"),
    ("countdown", "倒数", "Countdowns"),
    ("lunar", "农历", "Lunar"),
    ("almanac", "农历", "Lunar"),
    ("term", "农历", "Lunar"),
    ("calendar", "日期", "Date"),
    ("date", "日期", "Date"),
    ("battery", "设备", "Device"),
    ("storage", "设备", "Device"),
    ("device", "设备", "Device"),
    ("network", "网络", "Network"),
    ("photo", "照片与阅读", "Photos & reading"),
    ("reader", "照片与阅读", "Photos & reading"),
    ("music", "音乐与电台", "Music & radio"),
    ("radio", "音乐与电台", "Music & radio"),
    ("step", "健康", "Health"),
    ("health", "健康", "Health"),
    ("hydrat", "健康", "Health"),
    ("launch", "启动", "Launch"),
    ("expansion", "分页与抽屉", "Pages & drawers"),
    ("drawer", "分页与抽屉", "Pages & drawers"),
    ("menu", "分页与抽屉", "Pages & drawers"),
    ("stack", "分页与抽屉", "Pages & drawers"),
    ("flip", "分页与抽屉", "Pages & drawers"),
    ("quiet", "文字与装饰", "Words"),
    ("motto", "文字与装饰", "Words"),
    ("greeting", "文字与装饰", "Words"),
    ("shape", "文字与装饰", "Words"),
    ("standby", "待机", "StandBy"),
    ("offwork", "时间", "Time"),
    ("timer", "时间", "Time"),
    ("rice", "文字与装饰", "Words"),
    ("sticker", "文字与装饰", "Words"),
    ("activity", "健康", "Health"),
    ("symbol", "天气", "Weather"),
    ("board", "综合版式", "Dashboards"),
]


def unescape_strings(value: str) -> str:
    def repl(match: re.Match[str]) -> str:
        escaped = match.group(1)
        return {
            "n": " ",
            "t": " ",
            "r": "",
            '"': '"',
            "\\": "\\",
        }.get(escaped, escaped)
    return re.sub(r"\\(.)", repl, value)


def parse_strings(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    pairs = re.findall(r'^"((?:\\.|[^"\\])*)"\s*=\s*"((?:\\.|[^"\\])*)"\s*;', text, re.M)
    return {unescape_strings(key): unescape_strings(value).strip() for key, value in pairs}


def parse_preset_sets(path: Path) -> list[tuple[str, str]]:
    text = path.read_text(encoding="utf-8")
    # Only the sets array, not every PresetSet mention.
    match = re.search(r"public static let sets: \[PresetSet\] = \[(.*?)\]\n", text, re.S)
    body = match.group(1) if match else text
    return re.findall(r'PresetSet\(id:\s*"([^"]+)",\s*nameKey:\s*"([^"]+)"', body)


def functions_of(source: str) -> dict[str, str]:
    parts = re.split(r"\n    (?:private |fileprivate |public )?func ", source)
    found: dict[str, str] = {}
    for part in parts[1:]:
        name = part.split("(", 1)[0].strip()
        if name:
            found[name] = part
    return found


def case_bodies(source: str, kind: str) -> list[str]:
    bodies: list[str] = []
    pattern = re.compile(rf"case\s+([^:\n]*\.{kind}\b[^:\n]*):")
    for match in pattern.finditer(source):
        labels = match.group(1)
        # A combined case list that merely mentions the kind inside a longer token is already bounded by \b.
        start = match.end()
        rest = source[start:]
        nxt = re.search(r"\n        case |\n        default:", rest)
        bodies.append(rest[: nxt.start()] if nxt else rest[:1500])
    return bodies


ATOMIC_KINDS = {
    "solarYear", "solarMonth", "lunarYear", "lunarMonth", "lunarDay",
    "clockHour", "clockMinute", "clockSecond", "clockMeridiem",
}

# Kinds whose inspector is not a `case .kind` in BlockInspector.
EXTRA_FILES = {
    "launchApp": ["LaunchBlockInspectorFields.swift", "LaunchNotificationDotControls.swift"],
    "launchRow": ["LaunchNotificationDotControls.swift"],
    "launchOrbit": ["LaunchNotificationDotControls.swift"],
    "launchScatter": ["LaunchNotificationDotControls.swift"],
    "expansionCenter": ["LaunchNotificationDotControls.swift"],
    "edgeDrawer": ["LaunchNotificationDotControls.swift"],
    "activityTrend": ["TrendInspector.swift"],
}

KIND_PREFIXES = {
    "launchApp": ("launch.",),
    "launchRow": ("launch.", "row."),
    "launchOrbit": ("launch.", "orbit."),
    "launchScatter": ("launch.", "scatter."),
    "expansionCenter": ("expansion.", "launch."),
    "edgeDrawer": ("drawer.", "edge", "launch."),
    "photoFrame": ("photo.",),
    "calendarEvents": ("calevent", "calendar.event", "event."),
    "monthGrid": ("calendar.", "month", "holiday"),
    "weekStrip": ("calendar.", "week", "holiday"),
    "deviceInfo": ("device",),
    "connectivity": ("connect", "device."),
    "analogClock": ("analog.", "clockface", "clock.face"),
    "clock": ("clock.",),
    "reader": ("reader.",),
    "storage": ("storage.",),
    "steps": ("step", "health."),
    "text": ("text.",),
    "sticker": ("sticker.",),
    "cutoutSticker": ("cutout", "sticker."),
    "menuPages": ("menu", "page."),
    "stack": ("stack.",),
    "shape": ("shape.",),
    "radio": ("radio.",),
    "reminders": ("reminder",),
    "hydration": ("hydration", "water."),
    "music": ("music.",),
    "gauge": ("gauge.",),
    "secondRing": ("second", "ring."),
    "frameDecoration": ("frame.",),
    "riceGrid": ("rice",),
    "spinner": ("spinner.",),
    "divider": ("divider.",),
    "weatherSymbol": ("weather", "symbol."),
    "sunTimes": ("sun",),
    "battery": ("battery.",),
    "memory": ("memory.",),
    "processor": ("processor.",),
    "thermal": ("thermal.",),
    "countdown": ("countdown.",),
    "timer": ("timer.",),
    "offWork": ("offwork.", "off.work"),
    "flipPages": ("flip.",),
    "splitReveal": ("split.", "reveal."),
}


def files_for_token(token: str, editor_files: list[Path]) -> list[Path]:
    found: list[Path] = []
    for path in editor_files:
        stem = path.stem
        if stem.startswith(token) or f"{token}Inspector" in stem or f"{token}Section" in stem:
            found.append(path)
    return found


def file_declaring(type_name: str, cache: dict[Path, str]) -> Path | None:
    needle = f"struct {type_name}"
    needle_enum = f"enum {type_name}"
    for path, text in cache.items():
        if needle in text or needle_enum in text:
            return path
    return None


def slice_atomic(source: str, kind: str) -> str:
    name = f"{kind}Fields"
    match = re.search(rf"var {name}\b[\s\S]*?\n    \}}\n", source)
    return match.group(0) if match else source


def collect_keys_for_kind(
    kind: str,
    inspector: str,
    funcs: dict[str, str],
    editor_files: list[Path],
    cache: dict[Path, str],
) -> tuple[set[str], set[str]]:
    pending = case_bodies(inspector, kind)
    seen_funcs: set[str] = set()
    blobs: list[str] = []
    type_names: set[str] = set()
    while pending:
        blob = pending.pop()
        blobs.append(blob)
        for name in re.findall(r"\b([a-z_][A-Za-z0-9_]*)\s*\(", blob):
            if name in funcs and name not in seen_funcs:
                seen_funcs.add(name)
                pending.append(funcs[name])
        type_names.update(re.findall(r"\b([A-Z][A-Za-z0-9]{3,})\s*\(", blob))
    token = kind[0].upper() + kind[1:]
    chosen: dict[str, Path] = {path.name: path for path in files_for_token(token, editor_files)}
    for name in list(type_names):
        declared = file_declaring(name, cache)
        if declared:
            chosen[declared.name] = declared
    for filename in EXTRA_FILES.get(kind, []):
        path = EDITOR / filename
        if path.exists():
            chosen[path.name] = path
    if kind in ATOMIC_KINDS:
        path = EDITOR / "AtomicDateTimeInspector.swift"
        blobs.append(slice_atomic(cache[path], kind))
    for path in chosen.values():
        if path.name == "BlockInspector.swift":
            continue
        blobs.append(cache[path])
    keys: set[str] = set()
    prefixes: set[str] = set()
    for blob in blobs:
        for key in re.findall(r'"([A-Za-z][A-Za-z0-9]*(?:\.[A-Za-z0-9_]+)+)"', blob):
            keys.add(key)
        for prefix in re.findall(r'"([A-Za-z][A-Za-z0-9]*(?:\.[A-Za-z0-9_]+)+)\.\\?\(', blob):
            prefixes.add(prefix)
    return keys, prefixes


SKIP_SUFFIX = (
    ".reset", ".a11y", ".undo", ".placeholder", ".voiceover", ".diagram",
    ".sample", ".debug", ".accessibility",
)
SKIP_CONTAINS = ("screenshot", "onboarding", "guide.", "library.highlight", "widget.set", "preset.")


def useful(key: str) -> bool:
    if any(key.endswith(suffix) for suffix in SKIP_SUFFIX):
        return False
    if any(part in key for part in SKIP_CONTAINS):
        return False
    if key.startswith(("editor.undo", "common.", "a11y.")):
        return False
    if ".error." in key or key.endswith(".error") or ".empty." in key or ".cancel" in key:
        return False
    return True


NOTE_TAILS = ("hint", "footnote", "summary", "detail", "note", "footer")
GENERIC_LABELS = {
    "颜色", "顏色", "圆角", "圓角", "字号", "字號", "字重", "透明度", "大小",
    "高度", "宽度", "寬度", "color", "corner radius", "opacity", "font size",
}


def is_note_tail(tail: str) -> bool:
    low = tail.lower()
    return any(low == name or low.endswith(name) for name in NOTE_TAILS)


def is_choice(value: str) -> bool:
    return bool(value) and len(value) <= 24 and "。" not in value and "%" not in value and "；" not in value


def notes_under(base: str, present: dict[str, str]) -> str:
    found: list[str] = []
    prefix = base + "."
    depth = base.count(".") + 1
    for key, value in present.items():
        if not key.startswith(prefix) or key.count(".") != depth:
            continue
        if not is_note_tail(key[len(prefix):]):
            continue
        if "%" in value or len(value) < 8:
            continue
        found.append(value.strip())
    return " ".join(dict.fromkeys(found))


def compose_meaning(note: str, choices: list[str], lang: str) -> str:
    choices = list(dict.fromkeys(item for item in choices if item))
    if lang == "en":
        option = ("Choices: " + ", ".join(choices) + ".") if choices else ""
        period = "."
    elif lang == "zh-TW":
        option = ("可選：" + "、".join(choices) + "。") if choices else ""
        period = "。"
    else:
        option = ("可选：" + "、".join(choices) + "。") if choices else ""
        period = "。"
    if note and not note.endswith(("。", ".", "！", "!", "？", "?")):
        note += period
    if note and option:
        return note + option
    return note or option


def fallback_meaning(label: str, lang: str) -> str:
    if lang == "en":
        low = label.lower()
        if low.startswith("show "):
            return "Turn this on to show " + label[5:].rstrip(".") + "."
        if low.startswith("hide "):
            return "Turn this on to hide " + label[5:].rstrip(".") + "."
        if low.startswith(("reset", "restore")):
            return "Puts this back to the default. Other settings stay as they are."
        return ""
    if label.endswith(("方式", "样式", "樣式", "布局", "佈局", "位置")):
        return ""
    show = ("显示", "顯示")
    hide = ("隐藏", "隱藏")
    reset = ("恢复", "恢復", "重置")
    if label.startswith(show):
        return "打开后会显示出来。" if lang == "zh-CN" else "開啟後會顯示出來。"
    if label.startswith(hide):
        return "打开后不再显示。" if lang == "zh-CN" else "開啟後不再顯示。"
    if label.startswith(reset):
        return "把这项恢复成默认，其它设置不动。" if lang == "zh-CN" else "把這項恢復成預設，其它設定不動。"
    if "贴边" in label or "貼邊" in label or "超出边框" in label or "超出邊框" in label:
        return "放大并允许画出格子，仍会被小组件圆角裁切。" if lang == "zh-CN" else "放大並允許畫出格子，仍會被小工具圓角裁切。"
    if label.endswith(("名称", "名稱")):
        return "决定这里的名字怎么出现。" if lang == "zh-CN" else "決定這裡的名字怎麼出現。"
    if label.endswith(("间隔", "間隔")):
        return "两次更新之间等待多久。" if lang == "zh-CN" else "兩次更新之間等待多久。"
    if "旋转" in label or "旋轉" in label:
        return "绕中心转动。角度大时可能被格子裁切，需要溢出时先打开「超出边框」。" if lang == "zh-CN" else "繞中心轉動。角度大時可能被格子裁切，需要溢出時先打開「超出邊框」。"
    return ""


def rows_for(keys: set[str], strings: dict[str, str], kind: str, lang: str) -> list[tuple[str, str]]:
    """(setting name, what it does). A row is kept only when the second cell says something."""
    prefixes = KIND_PREFIXES.get(kind, (kind[0].lower() + kind[1:], kind.lower()))
    owned = {k for k in keys if any(p in k.lower() for p in prefixes)}
    chosen = owned if len(owned) >= 3 else set(keys)
    present = {k: strings[k].strip() for k in chosen if useful(k) and strings.get(k) and strings[k].strip()}
    consumed: set[str] = set()
    rows: list[tuple[str, str, int]] = []

    by_parent: dict[str, list[str]] = defaultdict(list)
    for key, value in present.items():
        if "." not in key or not is_choice(value) or is_note_tail(key.rsplit(".", 1)[-1]):
            continue
        by_parent[key.rsplit(".", 1)[0]].append(key)

    for parent, kids in by_parent.items():
        kids = [key for key in kids if not key.endswith(".title")]
        if not 2 <= len(kids) <= 6:
            continue
        if parent in present and is_choice(present[parent]):
            continue
        title = present.get(parent) or present.get(parent + ".title") or ""
        title_key = parent + ".title" if parent + ".title" in present else ""
        if not is_choice(title):
            last = parent.rsplit(".", 1)[-1]
            title = ""
            for key, value in present.items():
                if key in kids or not is_choice(value) or is_note_tail(key.rsplit(".", 1)[-1]):
                    continue
                if key.endswith("." + last) and (".inspector." in key or key.endswith(".title")):
                    title = value
                    title_key = key
                    break
        if not is_choice(title):
            continue
        if title_key:
            consumed.add(title_key)
        choices = [present[key] for key in kids if present[key] != title]
        for key in kids:
            consumed.add(key)
        note = notes_under(parent, present)
        meaning = compose_meaning(note, choices, lang)
        if meaning:
            rows.append((title, meaning, 0 if note else 1))

    for key, value in sorted(present.items()):
        if key in consumed or is_note_tail(key.rsplit(".", 1)[-1]) or not is_choice(value):
            continue
        base = key[: -len(".title")] if key.endswith(".title") else key
        title_key = base + ".title"
        if title_key in present and key != title_key:
            continue
        note = notes_under(base, present)
        prefix = base + "."
        depth = base.count(".") + 1
        option_keys: list[str] = []
        for child, child_value in present.items():
            if child in consumed or not child.startswith(prefix) or child.count(".") != depth:
                continue
            tail = child[len(prefix):]
            if tail == "title" or is_note_tail(tail) or not is_choice(child_value):
                continue
            if notes_under(child, present):
                continue
            if child_value == value:
                continue
            option_keys.append(child)
        choices: list[str] = []
        if 2 <= len(option_keys) <= 6:
            choices = [present[child] for child in option_keys]
            consumed.update(option_keys)
        if value in GENERIC_LABELS and not note and not choices:
            continue
        meaning = compose_meaning(note, choices, lang) or fallback_meaning(value, lang)
        if not meaning:
            continue
        rows.append((value, meaning, 0 if note else 1))
        consumed.add(key)

    best: dict[str, tuple[str, int]] = {}
    order: list[str] = []
    for label, meaning, rank in rows:
        if label not in best:
            order.append(label)
            best[label] = (meaning, rank)
        elif rank < best[label][1] or (rank == best[label][1] and len(meaning) > len(best[label][0])):
            best[label] = (meaning, rank)
    ordered = sorted(order, key=lambda label: (best[label][1], order.index(label)))
    return [(label, best[label][0]) for label in ordered[:32]]


def esc(text: str) -> str:
    return html.escape(text, quote=True).replace("{%", "&#123;%").replace("{{", "&#123;&#123;")


def set_bucket(set_id: str) -> tuple[str, str]:
    hay = set_id.lower()
    for needle, zh, en in SET_CATS:
        if needle in hay:
            return zh, en
    return "综合版式", "Dashboards"


def main() -> None:
    packs = {code: parse_strings(path) for code, path in STRINGS.items()}
    inspector_path = EDITOR / "BlockInspector.swift"
    inspector = inspector_path.read_text(encoding="utf-8")
    funcs = functions_of(inspector)
    editor_files = list(EDITOR.glob("*.swift"))
    cache = {path: path.read_text(encoding="utf-8", errors="ignore") for path in editor_files}

    kind_keys: dict[str, set[str]] = {}
    all_kinds = [kind for _, _, members, _ in FAMILIES for kind in members]
    # threeDLauncher reuses stack; collect once.
    for kind in dict.fromkeys(all_kinds):
        keys, prefixes = collect_keys_for_kind(kind, inspector, funcs, editor_files, cache)
        expanded = set(keys)
        for prefix in prefixes:
            expanded.update(k for k in packs["zh-CN"] if k.startswith(prefix + "."))
        kind_keys[kind] = {k for k in expanded if useful(k)}

    freq: dict[str, int] = defaultdict(int)
    for keys in kind_keys.values():
        for key in keys:
            freq[key] += 1
    common = {key for key, count in freq.items() if count >= 10}

    home_sets = parse_preset_sets(APP / "Packages/iWidgetKit/Sources/DesignKit/PresetLibrary.swift")
    lock_sets = parse_preset_sets(APP / "Packages/iWidgetKit/Sources/DesignKit/SurfacePresetLibrary.swift")
    print(f"home sets {len(home_sets)} lock sets {len(lock_sets)} families {len(FAMILIES)}")
    for kind, keys in kind_keys.items():
        specific = keys - common
        print(f"  {kind}: {len(specific)} keys")

    def t(lang: str, key: str, fallback: str = "") -> str:
        return packs[lang].get(key) or packs["en"].get(key) or fallback

    def purpose(lang: str, kind: str) -> str:
        if lang == "en":
            return PURPOSE_EN.get(kind) or PURPOSE_ZH.get(kind, "")
        text = PURPOSE_ZH.get(kind, "")
        if lang == "zh-TW":
            return polish_tw(TW.convert(text))
        return text

    parts: list[str] = []
    parts.append("---")
    parts.append("layout: doc")
    parts.append("title: iWidget — Blocks")
    parts.append("app_id: iWidget")
    parts.append("doc_kind: blocks")
    parts.append("doc_title_en: Blocks")
    parts.append("doc_title_zh_cn: 积木")
    parts.append("doc_title_zh_tw: 積木")
    parts.append("description: Every iWidget block and design set — what it shows and what each setting means.")
    parts.append("last_updated: 2026-12-17")
    parts.append("---")
    parts.append("")

    copy = {
        "zh-CN": {
            "lead": "爱组件里能添加的积木是 <strong>107</strong> 种，主屏幕模板是 <strong>107</strong> 套。锁屏另有 <strong>22</strong> 套。下面先列套系，再按添加面板的分类写出每一种积木：它显示什么、专属设置分别是什么意思。",
            "shared_title": "每一种都能调的",
            "shared": [
                ("外观", "字体、字重、字色和渐变、底框、边框、阴影、圆角、内边距、对齐。浅色和深色可以各设一套。渐变有 16 组预设。"),
                ("位置", "按格子移动和缩放。多选后可以对齐、复制外观、统一圆角。打开「允许积木重叠」后用图层决定谁在上面。"),
                ("点按", "跟随整页、穿透、拦截，或单独指定：刷新天气、打开某一天、切换倒数、打开某个 App。整页的「拦截跳转」让空白处不再打开爱组件；「打开 App」不受它影响。"),
                ("超出边框", "打开后，内容可以画出自己的格子，但仍会被小组件外轮廓的系统圆角裁掉。"),
                ("数据", "组件库里的预览有时用示例数字。放到主屏幕之后，用的是这台设备上的真实数据。"),
            ],
            "sets_title": "主屏幕模板",
            "sets_note": "一套模板通常包含小、中、大，支持的设备还有超大。加到「我的」之后，改的是你的副本，模板本身不动。同一套可以存多份，用来配不同壁纸。锁屏和控制中心在组件库顶部另开，不进这 107 套。",
            "lock_title": "锁屏模板",
            "lock_note": "一套锁屏模板把圆形、长方形和单行绑在一起。列表里选「锁屏 1…10」时，用的就是已经保存的那一份。",
            "blocks_title": "积木",
            "search": "搜索积木、作用或设置",
            "expand": "展开全部",
            "collapse": "收起全部",
            "empty": "没有匹配的积木。",
            "opts": "设置",
            "col_setting": "设置",
            "col_meaning": "说明",
            "layouts": "版式",
            "parts": "可以拆开的部分",
            "also": "参见",
            "guide": "照片铺满、通知红点和老板键的步骤在<a href=\"../guide/\">教程</a>。",
            "legacy": "旧的「天气」整块和旧的「网络」整块不再出现在添加列表里。已经保存的设计还可以留着，也可以换成现在这些分开的积木。",
        },
        "zh-TW": {},
        "en": {
            "lead": "iWidget can add <strong>107</strong> blocks, and the Home Screen library has <strong>107</strong> design sets. The Lock Screen has <strong>22</strong> more sets. Sets come first; then every block, in the same groups as the add panel, with what it shows and what its own settings mean.",
            "shared_title": "On every block",
            "shared": [
                ("Appearance", "Type, weight, color and gradient, panel, border, shadow, corners, padding, alignment. Light and dark can differ. There are 16 gradient presets."),
                ("Placement", "Move and resize on the grid. Multi-select aligns, copies appearance, and unifies corners. Turn on overlap, then use layers to decide what sits on top."),
                ("Tap", "Follow the board, pass through, intercept, or do one job: refresh weather, open a day, cycle countdowns, or open an app. “Intercept taps” keeps empty space from opening iWidget. Launch blocks ignore that switch."),
                ("Overflow", "Content may paint outside its cell. The system still clips it to the widget’s outer corner."),
                ("Data", "Library previews sometimes use sample figures. A Home Screen widget uses live data from this device."),
            ],
            "sets_title": "Home Screen sets",
            "sets_note": "A set usually includes small, medium, and large, plus extra-large on supported devices. Adding it to My Widgets copies it; the library original stays. Save more than one copy when you have more than one wallpaper. Lock Screen and Control Center are separate tabs and are not part of these 107.",
            "lock_title": "Lock Screen sets",
            "lock_note": "A Lock Screen set ties circular, rectangular, and inline together. Choosing Lock Screen 1–10 uses the saved design directly.",
            "blocks_title": "Blocks",
            "search": "Search blocks, purpose, or settings",
            "expand": "Expand all",
            "collapse": "Collapse all",
            "empty": "No matching blocks.",
            "opts": "Settings",
            "col_setting": "Setting",
            "col_meaning": "What it does",
            "layouts": "Layouts",
            "parts": "Pieces you can split out",
            "also": "See also",
            "guide": "Steps for a full-bleed photo, the notification dot, and the reader boss key are in the <a href=\"../guide/\">guide</a>.",
            "legacy": "The old combined Weather block and the old combined Network block are no longer in the add list. Saved designs can keep them, or you can replace them with the separate blocks below.",
        },
    }
    zh = copy["zh-CN"]
    copy["zh-TW"] = {
        "lead": polish_tw(TW.convert(re.sub(r"</?strong>", "", zh["lead"]))).replace("107", "<strong>107</strong>", 2).replace("22", "<strong>22</strong>", 1),
        "shared_title": "每一種都能調的",
        "shared": [(polish_tw(TW.convert(a)), polish_tw(TW.convert(b))) for a, b in zh["shared"]],
        "sets_title": "主畫面模板",
        "sets_note": polish_tw(TW.convert(zh["sets_note"])),
        "lock_title": "鎖定畫面模板",
        "lock_note": polish_tw(TW.convert(zh["lock_note"])),
        "blocks_title": "積木",
        "search": "搜尋積木、作用或設定",
        "expand": "展開全部",
        "collapse": "收起全部",
        "empty": "沒有符合的積木。",
        "opts": "設定",
        "col_setting": "設定",
        "col_meaning": "說明",
        "layouts": "版式",
        "parts": "可以拆開的部分",
        "also": "參見",
        "guide": "照片鋪滿、通知紅點和老闆鍵的步驟在<a href=\"../guide/\">教程</a>。",
        "legacy": polish_tw(TW.convert(zh["legacy"])),
    }
    # The lead replacement above is brittle if the converted digits move. Write it directly.
    copy["zh-TW"]["lead"] = "愛組件裡能添加的積木是 <strong>107</strong> 種，主畫面模板是 <strong>107</strong> 套。鎖定畫面另有 <strong>22</strong> 套。下面先列套系，再按添加面板的分類寫出每一種積木：它顯示什麼、專屬設定分別是什麼意思。"

    grouped_sets: dict[str, list[str]] = defaultdict(list)
    order: list[str] = []
    for set_id, name_key in home_sets:
        zh_name, en_name = set_bucket(set_id)
        if zh_name not in grouped_sets:
            order.append(zh_name)
        label = t("zh-CN", name_key, set_id)
        grouped_sets[zh_name].append((set_id, name_key, label, en_name))

    for lang in ("en", "zh-CN", "zh-TW"):
        c = copy[lang]
        parts.append(f'<section lang="{lang}">')
        parts.append('<div class="iw-catalog" data-iw-catalog>')
        parts.append(f"<p>{c['lead']}</p>")
        parts.append(f"<p>{c['guide']}</p>")
        parts.append(f"<h2>{esc(c['shared_title'])}</h2>")
        parts.append("<table class=\"blk-table\">")
        parts.append(f"<thead><tr><th>{esc(c['col_setting'])}</th><th>{esc(c['col_meaning'])}</th></tr></thead><tbody>")
        for title, body in c["shared"]:
            parts.append(f"<tr><th scope=\"row\">{esc(title)}</th><td>{esc(body)}</td></tr>")
        parts.append("</tbody></table>")
        parts.append(f"<p class=\"iw-note\">{c['legacy']}</p>")

        parts.append(f"<h2>{esc(c['sets_title'])}</h2>")
        parts.append(f"<p>{esc(c['sets_note'])}</p>")
        for zh_name in order:
            items = grouped_sets[zh_name]
            heading = items[0][3] if lang == "en" else (polish_tw(TW.convert(zh_name)) if lang == "zh-TW" else zh_name)
            names = []
            for set_id, name_key, _zh, _en in items:
                names.append(t(lang, name_key, t("en", name_key, set_id)))
            parts.append(f"<h3>{esc(heading)}</h3>")
            parts.append("<ul class=\"iw-sets\">")
            for name in names:
                parts.append(f"<li>{esc(name)}</li>")
            parts.append("</ul>")

        parts.append(f"<h2>{esc(c['lock_title'])}</h2>")
        parts.append(f"<p>{esc(c['lock_note'])}</p>")
        parts.append("<ul class=\"iw-sets\">")
        for _set_id, name_key in lock_sets:
            parts.append(f"<li>{esc(t(lang, name_key, name_key))}</li>")
        parts.append("</ul>")

        parts.append(f"<h2 id=\"blocks-{lang}\">{esc(c['blocks_title'])}</h2>")
        parts.append('<div class="iw-tools">')
        parts.append(f'<input type="search" class="iw-search" data-iw-search placeholder="{esc(c["search"])}" autocomplete="off" enterkeyhint="search">')
        parts.append('<div class="iw-cats" data-iw-cats>')
        seen_cat: list[str] = []
        for cat, _fid, _members, _styles in FAMILIES:
            if cat not in seen_cat:
                seen_cat.append(cat)
        for cat in seen_cat:
            parts.append(f'<button type="button" class="iw-cat" data-iw-cat="{cat}">{esc(t(lang, CAT_KEY[cat], cat))}</button>')
        parts.append("</div>")
        parts.append('<div class="iw-toolbtns">')
        parts.append(f'<button type="button" data-iw-expand>{esc(c["expand"])}</button>')
        parts.append(f'<button type="button" data-iw-collapse>{esc(c["collapse"])}</button>')
        parts.append("</div></div>")
        parts.append(f'<p class="iw-empty" data-iw-empty hidden>{esc(c["empty"])}</p>')
        parts.append('<div data-iw-list>')

        current = ""
        for cat, fid, members, styles in FAMILIES:
            if cat != current:
                if current:
                    parts.append("</section>")
                current = cat
                parts.append(f'<section class="iw-group" data-cat="{cat}">')
                parts.append(f"<h3>{esc(t(lang, CAT_KEY[cat], cat))}</h3>")
            primary = members[0]
            # 3D launcher is a style of stack; title comes from the launch style.
            if fid == "threeDLauncher":
                title = t(lang, "launch.style.threeDLauncher", "3D launcher")
                anchor = "three-d-launcher"
            else:
                title = t(lang, f"block.{primary}", primary)
                anchor = fid
            blob_bits = [title, fid, purpose("en", primary), purpose("zh-CN", primary)]
            for kind in members:
                blob_bits.append(t("en", f"block.{kind}", kind))
                blob_bits.append(t("zh-CN", f"block.{kind}", kind))
                blob_bits.append(purpose(lang, kind))
            rows = rows_for(kind_keys.get(primary, set()) - common, packs[lang], primary, lang)
            for label, meaning in rows:
                blob_bits.extend([label, meaning])
            blob = " ".join(blob_bits).lower()
            text = purpose(lang, primary if fid != "threeDLauncher" else "stack")
            if fid == "threeDLauncher":
                text = t(lang, "launch.style.threeDLauncher", title) + "。" + purpose(lang, "stack")
            if text and "。" in text:
                lead = text.split("。")[0] + "。"
            elif text and ". " in text:
                lead = text.split(". ")[0] + "."
            else:
                lead = text
            parts.append(f'<details class="blk" data-anchor="{esc(anchor)}" data-q="{esc(blob)}">')
            parts.append("<summary><span class=\"blk__main\">")
            parts.append(f"<span class=\"blk__name\">{esc(title)}</span>")
            if lead:
                parts.append(f"<span class=\"blk__lead\">{esc(lead)}</span>")
            parts.append("</span></summary>")
            parts.append('<div class="blk__body">')
            if text and text != lead:
                parts.append(f"<p>{esc(text)}</p>")
            extra_kinds = members[1:]
            if extra_kinds:
                parts.append(f"<p class=\"blk__meta\"><span>{esc(c['parts'])}</span>")
                labels = [t(lang, f"block.{kind}", kind) for kind in extra_kinds]
                parts.append(" · ".join(esc(x) for x in labels))
                parts.append("</p>")
                for kind in extra_kinds:
                    bit = purpose(lang, kind)
                    if bit:
                        parts.append(f"<p><strong>{esc(t(lang, f'block.{kind}', kind))}</strong> {esc(bit)}</p>")
            if styles:
                parts.append(f"<p class=\"blk__meta\"><span>{esc(c['layouts'])}</span>")
                labels = [t(lang, f"launch.style.{style}", style) for style in styles]
                parts.append(" · ".join(esc(x) for x in labels))
                parts.append("</p>")
            if rows:
                parts.append("<table class=\"blk-table\">")
                parts.append(f"<thead><tr><th>{esc(c['col_setting'])}</th><th>{esc(c['col_meaning'])}</th></tr></thead><tbody>")
                for label, meaning in rows:
                    parts.append(f"<tr><th scope=\"row\">{esc(label)}</th><td>{esc(meaning)}</td></tr>")
                parts.append("</tbody></table>")
            parts.append("</div></details>")
        if current:
            parts.append("</section>")
        parts.append("</div></div></section>")
        parts.append("")

    parts.append("""<script>
(function () {
  function visibleCatalog() {
    var lang = document.documentElement.lang || "en";
    var root = document.querySelector('section[lang="' + lang + '"] [data-iw-catalog]');
    return root || document.querySelector('[data-iw-catalog]');
  }
  function apply(root) {
    var q = (root.querySelector("[data-iw-search]").value || "").trim().toLowerCase();
    var catBtn = root.querySelector("[data-iw-cat].is-on");
    var cat = catBtn ? catBtn.getAttribute("data-iw-cat") : "";
    var shown = 0;
    root.querySelectorAll(".blk").forEach(function (el) {
      var group = el.closest("[data-cat]");
      var catOk = !cat || (group && group.getAttribute("data-cat") === cat);
      var textOk = !q || (el.getAttribute("data-q") || "").indexOf(q) !== -1;
      var ok = catOk && textOk;
      el.hidden = !ok;
      if (ok) shown += 1;
      if (q && ok) el.open = true;
    });
    root.querySelectorAll("[data-cat]").forEach(function (group) {
      var any = group.querySelector(".blk:not([hidden])");
      group.hidden = !any;
    });
    var empty = root.querySelector("[data-iw-empty]");
    if (empty) empty.hidden = shown !== 0;
  }
  function bind(root) {
    var search = root.querySelector("[data-iw-search]");
    if (!search || search.dataset.bound) return;
    search.dataset.bound = "1";
    search.addEventListener("input", function () { apply(root); });
    root.querySelectorAll("[data-iw-cat]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var on = btn.classList.contains("is-on");
        root.querySelectorAll("[data-iw-cat]").forEach(function (b) { b.classList.remove("is-on"); });
        if (!on) btn.classList.add("is-on");
        apply(root);
      });
    });
    var expand = root.querySelector("[data-iw-expand]");
    var collapse = root.querySelector("[data-iw-collapse]");
    if (expand) expand.addEventListener("click", function () {
      root.querySelectorAll(".blk:not([hidden])").forEach(function (el) { el.open = true; });
    });
    if (collapse) collapse.addEventListener("click", function () {
      root.querySelectorAll(".blk").forEach(function (el) { el.open = false; });
    });
  }
  document.querySelectorAll("[data-iw-catalog]").forEach(bind);
  function reveal() {
    var id = (location.hash || "").replace(/^#/, "");
    if (!id) return;
    var root = visibleCatalog();
    if (!root) return;
    var search = root.querySelector("[data-iw-search]");
    if (search && search.value) search.value = "";
    root.querySelectorAll("[data-iw-cat].is-on").forEach(function (btn) {
      btn.classList.remove("is-on");
    });
    apply(root);
    var el = root.querySelector('[data-anchor="' + id + '"]');
    if (!el) return;
    el.hidden = false;
    var group = el.closest("[data-cat]");
    if (group) group.hidden = false;
    if (el.tagName === "DETAILS") el.open = true;
    el.scrollIntoView({ block: "start" });
  }
  window.addEventListener("hashchange", reveal);
  document.addEventListener("DOMContentLoaded", reveal);
  new MutationObserver(reveal).observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["lang"]
  });
  reveal();
})();
</script>
""")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print("wrote", OUT, "bytes", OUT.stat().st_size)


if __name__ == "__main__":
    main()
