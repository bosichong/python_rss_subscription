"""
i18n 国际化模块
---------------
- 提供 tr(key) 翻译函数，当前语言由 set_language() 设置
- 支持语言: zh_CN（简体中文）、zh_TW（繁体中文）、en_US（英文）、ja_JP（日本語）、ko_KR（한국어）、es_ES（Español）、pt_BR（Português）、fr_FR（Français）、de_DE（Deutsch）、it_IT（Italiano）、vi_VN（Tiếng Việt）
- 语言配置持久化在 config.json 的 'language' 字段
- 'auto' 表示首次启动时根据系统 locale 自动识别
"""

import locale
import os

# ---------------------------------------------------------------------------
# 翻译字典
# 每个 key 对应一个 UI 字符串。缺 key 时按 当前语言 → zh_CN → en_US 回退。
# ---------------------------------------------------------------------------
TRANSLATIONS = {
    "zh_CN": {
        # ===== 菜单 =====
        "menu.file": "文件",
        "menu.help": "帮助",
        "menu.about": "关于",
        "menu.refresh_articles": "刷新文章",
        "menu.show_all": "显示全部文章",
        "menu.failure_log": "采集失败记录",
        "menu.clear_read": "清除已读标记",
        "menu.exit": "退出",

        # ===== 工具栏 =====
        "toolbar.refresh": "刷新",
        "toolbar.recent": "最近",
        "toolbar.days": "天",
        "toolbar.concurrent": "并发",
        "toolbar.timeout": "超时",
        "toolbar.cache": "缓存",
        "toolbar.hours": "小时",
        "toolbar.search": "搜索",
        "toolbar.unread_only": "只看未读",
        "toolbar.language": "语言",

        # ===== 左栏 =====
        "left.blogs": "博客",
        "left.show_all": "显示全部",
        "left.add": "＋ 添加",
        "left.delete": "删除",
        "left.refresh_feed": "刷新此源",
        "left.feed_count": "{n} 个源",

        # ===== 中栏（文章列表表头）=====
        "middle.articles": "文章",
        "middle.title": "标题",
        "middle.source": "来源",
        "middle.time": "时间",

        # ===== 右栏 =====
        "right.details": "详情",
        "right.url": "地址",
        "right.refresh_list": "刷新列表",
        "right.open_browser": "在浏览器打开",
        "right.copy_url": "复制地址",
        "right.mark_read": "标为已读",
        "right.mark_unread": "标为未读",

        # ===== 关于 / 赞赏 =====
        "about.title": "关于",
        "about.app_name": "RSS 订阅阅读器",
        "about.view_donation": "查看赞赏",
        "about.donation": "赞赏",
        "about.donation_fail": "赞赏图加载失败",
        "about.close": "关闭",
        "about.text": "多 RSS 源订阅 按网站筛选 本地缓存 已读标记\n配置在顶部工具栏调整\n版本 1.0.0\n\n作者 J.sky\n博客 https://www.suiyan.cc\n项目地址 https://github.com/bosichong/python_rss_subscription",

        # ===== 状态/提示 =====
        "status.ready": "就绪",
        "status.fetching": "正在获取文章...",
        "status.fetching_please_wait": "正在获取文章，请稍候...",
        "status.no_feeds": "请先添加 RSS 源",
        "status.no_cache": "暂无缓存，请点击刷新按钮更新 RSS",
        "status.cache_expired": "缓存时间已过，请点击刷新按钮更新 RSS",
        "status.loaded_cache": "已加载缓存 {n} 篇（采集于 {fetched}，{expires} 失效）",
        "status.select_feed_first": "请先在左侧选择一个源",
        "status.refreshing_one": "正在刷新: {feed}...",
        "status.refresh_fail": "刷新失败: {feed}",
        "status.refresh_one_done": "已刷新 {feed}：新增 {n} 篇",
        "status.fetching_one": "正在获取: {feed} ({pct:.0f}%)",
        "status.fetch_done": "获取完成：{n} 篇",
        "status.sources_failed": "{n} 个源采集失败（已标红，菜单可查详情）",
        "status.copied": "地址已复制到剪贴板",
        "status.search": "搜索: '{kw}'",
        "status.articles_count": "{n} 篇文章",
        "status.unread_count": "{n} 篇未读",
        "status.data_incomplete": "数据未覆盖整个时间范围，点刷新获取更多",
        "status.opened_in_browser": "已在浏览器打开: {title}",

        # ===== 对话框 =====
        "dlg.error": "错误",
        "dlg.warning": "警告",
        "dlg.refresh_fail": "刷新失败: {e}",
        "dlg.fetch_fail": "获取文章失败: {e}",
        "dlg.failure_log_title": "采集失败记录",
        "dlg.no_failure_records": "暂无采集失败记录",
        "dlg.no_read_marks": "没有已读标记可清除",
        "dlg.clear_read_title": "清除已读标记",
        "dlg.clear_read_confirm": "确定清除全部已读标记？\n所有文章将重新显示为未读。",
        "dlg.cleared_read": "已清除全部已读标记",
        "dlg.save_config_fail": "保存配置失败",
        "dlg.add_feed_title": "添加 RSS 源",
        "dlg.add_feed_hint": "每行一个 RSS 源，也可以用英文/中文逗号分隔：",
        "dlg.cancel": "取消",
        "dlg.add": "添加",

        # ===== 空状态 / 占位 =====
        "empty.no_title": "(无标题)",
        "empty.no_link": "(无链接)",
        "empty.no_body": "这篇文章没有提供正文或摘要。\n\n点「在浏览器打开」可以直接看原网页。",
        "empty.body_truncated": "……（正文过长，已截断；完整内容请在浏览器打开）",
        "empty.detail_placeholder": "\n\n\n  ◇ 点击中间栏的文章标题\n  在右侧预览 RSS 摘要与正文\n\n\n  双击文章可以在浏览器打开原网页",

        # ===== rss_core format_time =====
        "time.just_now": "刚刚",
        "time.minutes_ago": "{n}分钟前",
        "time.hours_ago": "{n}小时前",
        "time.days_ago": "{n}天前",
        "time.weeks_ago": "{n}周前",

        # ===== rss_core print =====
        "core.config_load_fail": "配置文件加载失败: {e}，使用默认配置",
        "core.first_run": "首次运行：已创建 config.json（含作者订阅源），运行时数据文件将在使用中生成",
        "core.save_config_fail": "保存配置失败: {e}",
        "core.save_cache_fail": "保存采集缓存失败: {e}",
        "core.save_read_fail": "保存已读状态失败: {e}",
        "core.save_failures_fail": "保存失败记录出错: {e}",
        "core.cache_hit": "一小时内已采集过，直接使用本地缓存（如需强制刷新请点刷新按钮）",
        "core.batch_callback_cache_fail": "batch_callback(cache) 出错（忽略）: {e}",
        "core.batch_callback_fail": "batch_callback 出错（忽略）: {e}",
        "core.process_feed_fail": "处理 {feed} 的结果时出错：{e}",
        "core.network_error": "网络错误: {e}",
        "core.parse_error": "解析出错: {e}",
        "core.timeout_error": "采集超时（>{n}s）",
        "core.unknown_error": "未知错误",
    },

    "zh_TW": {
        # ===== 選單 =====
        "menu.file": "檔案",
        "menu.help": "幫助",
        "menu.about": "關於",
        "menu.refresh_articles": "刷新文章",
        "menu.show_all": "顯示全部文章",
        "menu.failure_log": "採集失敗記錄",
        "menu.clear_read": "清除已讀標記",
        "menu.exit": "結束",
        # ===== 工具列 =====
        "toolbar.refresh": "刷新",
        "toolbar.recent": "最近",
        "toolbar.days": "天",
        "toolbar.concurrent": "併發",
        "toolbar.timeout": "逾時",
        "toolbar.cache": "快取",
        "toolbar.hours": "小時",
        "toolbar.search": "搜尋",
        "toolbar.unread_only": "只看未讀",
        "toolbar.language": "語言",
        # ===== 左欄 =====
        "left.blogs": "部落格",
        "left.show_all": "顯示全部",
        "left.add": "＋ 新增",
        "left.delete": "刪除",
        "left.refresh_feed": "刷新此源",
        "left.feed_count": "{n} 個源",
        # ===== 中欄（文章列表表頭）=====
        "middle.articles": "文章",
        "middle.title": "標題",
        "middle.source": "來源",
        "middle.time": "時間",
        # ===== 右欄 =====
        "right.details": "詳情",
        "right.url": "位址",
        "right.refresh_list": "刷新列表",
        "right.open_browser": "在瀏覽器開啟",
        "right.copy_url": "複製位址",
        "right.mark_read": "標為已讀",
        "right.mark_unread": "標為未讀",
        # ===== 關於 / 贊助 =====
        "about.title": "關於",
        "about.app_name": "RSS 訂閱閱讀器",
        "about.view_donation": "查看贊助",
        "about.donation": "贊助",
        "about.donation_fail": "贊助圖載入失敗",
        "about.close": "關閉",
        "about.text": "多 RSS 源訂閱 按網站篩選 本地快取 已讀標記\n設定在頂部工具列調整\n版本 1.0.0\n\n作者 J.sky\n部落格 https://www.suiyan.cc\n項目位址 https://github.com/bosichong/python_rss_subscription",
        # ===== 狀態/提示 =====
        "status.ready": "就緒",
        "status.fetching": "正在擷取文章...",
        "status.fetching_please_wait": "正在擷取文章，請稍候...",
        "status.no_feeds": "請先新增 RSS 源",
        "status.no_cache": "暫無快取，請點擊重新整理按鈕更新 RSS",
        "status.cache_expired": "快取時間已過，請點擊重新整理按鈕更新 RSS",
        "status.loaded_cache": "已載入快取 {n} 篇（採集於 {fetched}，{expires} 失效）",
        "status.select_feed_first": "請先在左側選擇一個源",
        "status.refreshing_one": "正在刷新: {feed}...",
        "status.refresh_fail": "刷新失敗: {feed}",
        "status.refresh_one_done": "已刷新 {feed}：新增 {n} 篇",
        "status.fetching_one": "正在擷取: {feed} ({pct:.0f}%)",
        "status.fetch_done": "擷取完成：{n} 篇",
        "status.sources_failed": "{n} 個源採集失敗（已標紅，選單可查詳情）",
        "status.copied": "位址已複製到剪貼板",
        "status.search": "搜尋: '{kw}'",
        "status.articles_count": "{n} 篇文章",
        "status.unread_count": "{n} 篇未讀",
        "status.data_incomplete": "資料未覆蓋整個時間範圍，按重新整理擷取更多",
        "status.opened_in_browser": "已在瀏覽器開啟: {title}",
        # ===== 對話框 =====
        "dlg.error": "錯誤",
        "dlg.warning": "警告",
        "dlg.refresh_fail": "刷新失敗: {e}",
        "dlg.fetch_fail": "擷取文章失敗: {e}",
        "dlg.failure_log_title": "採集失敗記錄",
        "dlg.no_failure_records": "暫無採集失敗記錄",
        "dlg.no_read_marks": "沒有已讀標記可清除",
        "dlg.clear_read_title": "清除已讀標記",
        "dlg.clear_read_confirm": "確定清除全部已讀標記？\n所有文章將重新顯示為未讀。",
        "dlg.cleared_read": "已清除全部已讀標記",
        "dlg.save_config_fail": "儲存設定失敗",
        "dlg.add_feed_title": "新增 RSS 源",
        "dlg.add_feed_hint": "每行一個 RSS 源，也可以用英文/中文逗號分隔：",
        "dlg.cancel": "取消",
        "dlg.add": "新增",
        # ===== 空狀態 / 佔位 =====
        "empty.no_title": "(無標題)",
        "empty.no_link": "(無連結)",
        "empty.no_body": "這篇文章沒有提供正文或摘要。\n\n點「在瀏覽器開啟」可以直接看原網頁。",
        "empty.body_truncated": "……（正文過長，已截斷；完整內容請在瀏覽器開啟）",
        "empty.detail_placeholder": "\n\n\n  ◇ 點擊中間欄的文章標題\n  在右側預覽 RSS 摘要與正文\n\n\n  雙擊文章可以在瀏覽器開啟原網頁",
        # ===== rss_core format_time =====
        "time.just_now": "剛剛",
        "time.minutes_ago": "{n}分鐘前",
        "time.hours_ago": "{n}小時前",
        "time.days_ago": "{n}天前",
        "time.weeks_ago": "{n}週前",
        # ===== rss_core print =====
        "core.config_load_fail": "設定檔載入失敗: {e}，使用預設配置",
        "core.first_run": "首次執行：已創建 config.json（含作者訂閱源），運行時資料檔案將在使用中生成",
        "core.save_config_fail": "儲存設定失敗: {e}",
        "core.save_cache_fail": "儲存採集快取失敗: {e}",
        "core.save_read_fail": "儲存已讀狀態失敗: {e}",
        "core.save_failures_fail": "儲存失敗記錄出錯: {e}",
        "core.cache_hit": "一小時內已採集過，直接使用本地快取（如需強制重新整理請按重新整理按鈕）",
        "core.batch_callback_cache_fail": "batch_callback(cache) 出錯（忽略）: {e}",
        "core.batch_callback_fail": "batch_callback 出錯（忽略）: {e}",
        "core.process_feed_fail": "處理 {feed} 的結果時出錯：{e}",
        "core.network_error": "網路錯誤: {e}",
        "core.parse_error": "解析出錯: {e}",
        "core.timeout_error": "採集逾時（>{n}s）",
        "core.unknown_error": "未知錯誤",
    },

    "en_US": {
        # ===== Menu =====
        "menu.file": "File",
        "menu.help": "Help",
        "menu.about": "About",
        "menu.refresh_articles": "Refresh Articles",
        "menu.show_all": "Show All Articles",
        "menu.failure_log": "Fetch Failures",
        "menu.clear_read": "Clear Read Marks",
        "menu.exit": "Quit",

        # ===== Toolbar =====
        "toolbar.refresh": "Refresh",
        "toolbar.recent": "Last",
        "toolbar.days": "days",
        "toolbar.concurrent": "Workers",
        "toolbar.timeout": "Timeout",
        "toolbar.cache": "Cache",
        "toolbar.hours": "h",
        "toolbar.search": "Search",
        "toolbar.unread_only": "Unread only",
        "toolbar.language": "Language",

        # ===== Left column =====
        "left.blogs": "Feeds",
        "left.show_all": "Show All",
        "left.add": "+ Add",
        "left.delete": "Delete",
        "left.refresh_feed": "Refresh Feed",
        "left.feed_count": "{n} feed(s)",

        # ===== Middle (table headers) =====
        "middle.articles": "Articles",
        "middle.title": "Title",
        "middle.source": "Source",
        "middle.time": "Time",

        # ===== Right column =====
        "right.details": "Details",
        "right.url": "URL",
        "right.refresh_list": "Refresh List",
        "right.open_browser": "Open in Browser",
        "right.copy_url": "Copy URL",
        "right.mark_read": "Mark Read",
        "right.mark_unread": "Mark Unread",

        # ===== About / Donation =====
        "about.title": "About",
        "about.app_name": "RSS Reader",
        "about.view_donation": "Support the Author",
        "about.donation": "Donation",
        "about.donation_fail": "Donation image failed to load",
        "about.close": "Close",
        "about.text": "Multi-feed RSS reader  Filter by site  Local cache  Read marks\nConfigure from the top toolbar\nVersion 1.0.0\n\nAuthor J.sky\nBlog https://www.suiyan.cc\nProject https://github.com/bosichong/python_rss_subscription",

        # ===== Status / hints =====
        "status.ready": "Ready",
        "status.fetching": "Fetching articles...",
        "status.fetching_please_wait": "Fetching articles, please wait...",
        "status.no_feeds": "Please add RSS feeds first",
        "status.no_cache": "No cache yet. Click Refresh to fetch.",
        "status.cache_expired": "Cache expired. Click Refresh to update.",
        "status.loaded_cache": "Loaded {n} from cache (fetched {fetched}, expires {expires})",
        "status.select_feed_first": "Select a feed on the left first",
        "status.refreshing_one": "Refreshing: {feed}...",
        "status.refresh_fail": "Refresh failed: {feed}",
        "status.refresh_one_done": "Refreshed {feed}: {n} new",
        "status.fetching_one": "Fetching: {feed} ({pct:.0f}%)",
        "status.fetch_done": "Done: {n} articles",
        "status.sources_failed": "{n} feed(s) failed (marked red, see menu for details)",
        "status.copied": "URL copied to clipboard",
        "status.search": "Search: '{kw}'",
        "status.articles_count": "{n} article(s)",
        "status.unread_count": "{n} unread",
        "status.data_incomplete": "Data does not cover the full range. Click Refresh for more.",
        "status.opened_in_browser": "Opened in browser: {title}",

        # ===== Dialogs =====
        "dlg.error": "Error",
        "dlg.warning": "Warning",
        "dlg.refresh_fail": "Refresh failed: {e}",
        "dlg.fetch_fail": "Failed to fetch articles: {e}",
        "dlg.failure_log_title": "Fetch Failures",
        "dlg.no_failure_records": "No failure records",
        "dlg.no_read_marks": "No read marks to clear",
        "dlg.clear_read_title": "Clear Read Marks",
        "dlg.clear_read_confirm": "Clear all read marks?\nAll articles will show as unread again.",
        "dlg.cleared_read": "All read marks cleared",
        "dlg.save_config_fail": "Failed to save config",
        "dlg.add_feed_title": "Add RSS Feed",
        "dlg.add_feed_hint": "One URL per line, or separated by commas:",
        "dlg.cancel": "Cancel",
        "dlg.add": "Add",

        # ===== Empty state / placeholders =====
        "empty.no_title": "(no title)",
        "empty.no_link": "(no link)",
        "empty.no_body": "This article has no content or summary.\n\nClick \"Open in Browser\" to view the original page.",
        "empty.body_truncated": "... (content too long, truncated; open in browser for the full version)",
        "empty.detail_placeholder": "\n\n\n  ◇ Click any article title in the middle panel\n  to preview RSS summary & content here\n\n\n  Double-click an article to open it in your browser",

        # ===== rss_core format_time =====
        "time.just_now": "just now",
        "time.minutes_ago": "{n} min ago",
        "time.hours_ago": "{n} h ago",
        "time.days_ago": "{n} day(s) ago",
        "time.weeks_ago": "{n} week(s) ago",

        # ===== rss_core print =====
        "core.config_load_fail": "Failed to load config: {e}. Using defaults.",
        "core.first_run": "First run: config.json created with default feeds. Runtime files will be generated on use.",
        "core.save_config_fail": "Failed to save config: {e}",
        "core.save_cache_fail": "Failed to save fetch cache: {e}",
        "core.save_read_fail": "Failed to save read marks: {e}",
        "core.save_failures_fail": "Error saving failure records: {e}",
        "core.cache_hit": "Fetched within the last hour, using local cache (click Refresh to force)",
        "core.batch_callback_cache_fail": "batch_callback(cache) error (ignored): {e}",
        "core.batch_callback_fail": "batch_callback error (ignored): {e}",
        "core.process_feed_fail": "Error processing result for {feed}: {e}",
        "core.network_error": "Network error: {e}",
        "core.parse_error": "Parse error: {e}",
        "core.timeout_error": "Fetch timeout (>{n}s)",
        "core.unknown_error": "Unknown error",
    },

    "de_DE": {
        # ===== Menu =====
        "menu.file": "Datei",
        "menu.help": "Hilfe",
        "menu.about": "Info",
        "menu.refresh_articles": "Artikel aktualisieren",
        "menu.show_all": "Alle Artikel anzeigen",
        "menu.failure_log": "Fehler beim Abrufen",
        "menu.clear_read": "Gelesenes löschen",
        "menu.exit": "Beenden",
        # ===== Toolbar =====
        "toolbar.refresh": "Aktualisieren",
        "toolbar.recent": "Letzte",
        "toolbar.days": "Tage",
        "toolbar.concurrent": "Gleichzeitig",
        "toolbar.timeout": "Zeitüberschreitung",
        "toolbar.cache": "Cache",
        "toolbar.hours": "h",
        "toolbar.search": "Suchen",
        "toolbar.unread_only": "Nur ungelesen",
        "toolbar.language": "Sprache",
        # ===== Left column =====
        "left.blogs": "Blogs",
        "left.show_all": "Alle anzeigen",
        "left.add": "＋ Hinzufügen",
        "left.delete": "Löschen",
        "left.refresh_feed": "Feed aktualisieren",
        "left.feed_count": "{n} Feed(s)",
        # ===== Middle (table headers) =====
        "middle.articles": "Artikel",
        "middle.title": "Titel",
        "middle.source": "Quelle",
        "middle.time": "Zeit",
        # ===== Right column =====
        "right.details": "Details",
        "right.url": "URL",
        "right.refresh_list": "Liste aktualisieren",
        "right.open_browser": "Im Browser öffnen",
        "right.copy_url": "URL kopieren",
        "right.mark_read": "Als gelesen markieren",
        "right.mark_unread": "Als ungelesen markieren",
        # ===== About / Donation =====
        "about.title": "Info",
        "about.app_name": "RSS-Leser",
        "about.view_donation": "Autor unterstützen",
        "about.donation": "Spende",
        "about.donation_fail": "Spendengrafik konnte nicht geladen werden",
        "about.close": "Schließen",
        "about.text": "RSS-Leser mit mehreren Quellen  Filter nach Site  lokaler Cache  Lesemarken\nKonfiguration über die Toolbar oben\nVersion 1.0.0\n\nAutor J.sky\nBlog https://www.suiyan.cc\nProjekt https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "Bereit",
        "status.fetching": "Artikel werden abgerufen...",
        "status.fetching_please_wait": "Artikel werden abgerufen, bitte warten...",
        "status.no_feeds": "Fügen Sie zuerst RSS-Quellen hinzu",
        "status.no_cache": "Kein Cache. Klicken Sie auf Aktualisieren zum Abrufen.",
        "status.cache_expired": "Cache abgelaufen. Klicken Sie auf Aktualisieren zum Aktualisieren.",
        "status.loaded_cache": "{n} aus dem Cache geladen (abgerufen {fetched}, läuft ab {expires})",
        "status.select_feed_first": "Wählen Sie zuerst eine Quelle links aus",
        "status.refreshing_one": "Aktualisiere: {feed}...",
        "status.refresh_fail": "Aktualisierung fehlgeschlagen: {feed}",
        "status.refresh_one_done": "{feed} aktualisiert: {n} neu",
        "status.fetching_one": "Abruf: {feed} ({pct:.0f}%)",
        "status.fetch_done": "Abruf abgeschlossen: {n} Artikel",
        "status.sources_failed": "{n} Quellen fehlgeschlagen (rot markiert, Details im Menü)",
        "status.copied": "URL in die Zwischenablage kopiert",
        "status.search": "Suche: '{kw}'",
        "status.articles_count": "{n} Artikel",
        "status.unread_count": "{n} ungelesen",
        "status.data_incomplete": "Daten decken nicht den ganzen Zeitraum ab. Klicken Sie auf Aktualisieren für mehr.",
        "status.opened_in_browser": "Im Browser geöffnet: {title}",
        # ===== Dialogs =====
        "dlg.error": "Fehler",
        "dlg.warning": "Warnung",
        "dlg.refresh_fail": "Aktualisierung fehlgeschlagen: {e}",
        "dlg.fetch_fail": "Abruf der Artikel fehlgeschlagen: {e}",
        "dlg.failure_log_title": "Fehler beim Abrufen",
        "dlg.no_failure_records": "Keine Fehlerprotokolle",
        "dlg.no_read_marks": "Keine Lesemarken zu löschen",
        "dlg.clear_read_title": "Lesemarken löschen",
        "dlg.clear_read_confirm": "Alle Lesemarken löschen?\nAlle Artikel werden als ungelesen angezeigt.",
        "dlg.cleared_read": "Alle Lesemarken gelöscht",
        "dlg.save_config_fail": "Fehler beim Speichern der Konfiguration",
        "dlg.add_feed_title": "RSS-Quelle hinzufügen",
        "dlg.add_feed_hint": "Eine URL pro Zeile, oder durch Kommas getrennt:",
        "dlg.cancel": "Abbrechen",
        "dlg.add": "Hinzufügen",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(kein Titel)",
        "empty.no_link": "(kein Link)",
        "empty.no_body": "Dieser Artikel bietet keinen Inhalt oder eine Zusammenfassung.\n\nKlicken Sie auf \"Im Browser öffnen\" für die Originalseite.",
        "empty.body_truncated": "... (Inhalt zu lang, gekürzt; öffnen Sie den Browser für die vollständige Version)",
        "empty.detail_placeholder": "\n\n\n  ◇ Klicken Sie auf einen Artikeltitel in der mittleren Liste\n  um die RSS-Zusammenfassung und den Inhalt hier zu sehen\n\n\n  Doppelklick auf einen Artikel öffnet ihn im Browser",
        # ===== rss_core format_time =====
        "time.just_now": "gerade eben",
        "time.minutes_ago": "vor {n} Min",
        "time.hours_ago": "vor {n} Std",
        "time.days_ago": "vor {n} Tagen",
        "time.weeks_ago": "vor {n} Wo",
        # ===== rss_core print =====
        "core.config_load_fail": "Laden der Konfigurationsdatei fehlgeschlagen: {e}. Standardwerte werden verwendet.",
        "core.first_run": "Erster Lauf: config.json mit den Quellen des Autors erstellt. Daten-Dateien werden bei Bedarf erstellt.",
        "core.save_config_fail": "Speichern der Konfiguration fehlgeschlagen: {e}",
        "core.save_cache_fail": "Speichern des Abruf-Caches fehlgeschlagen: {e}",
        "core.save_read_fail": "Speichern der Lesemarken fehlgeschlagen: {e}",
        "core.save_failures_fail": "Fehler beim Speichern der Fehlerprotokolle: {e}",
        "core.cache_hit": "Innerhalb der letzten Stunde abgerufen, lokaler Cache wird verwendet (Klicken Sie auf Aktualisieren zum Erzwingen)",
        "core.batch_callback_cache_fail": "batch_callback(cache) Fehler (ignoriert): {e}",
        "core.batch_callback_fail": "batch_callback Fehler (ignoriert): {e}",
        "core.process_feed_fail": "Fehler beim Verarbeiten des Ergebnisses von {feed}: {e}",
        "core.network_error": "Netzwerkfehler: {e}",
        "core.parse_error": "Analysefehler: {e}",
        "core.timeout_error": "Abruf-Zeitüberschreitung (>{n}s)",
        "core.unknown_error": "Unbekannter Fehler",
    },

    "es_ES": {
        # ===== Menu =====
        "menu.file": "Archivo",
        "menu.help": "Ayuda",
        "menu.about": "Acerca de",
        "menu.refresh_articles": "Actualizar artículos",
        "menu.show_all": "Mostrar todos los artículos",
        "menu.failure_log": "Fallos de obtención",
        "menu.clear_read": "Borrar leídos",
        "menu.exit": "Salir",
        # ===== Toolbar =====
        "toolbar.refresh": "Actualizar",
        "toolbar.recent": "Últimos",
        "toolbar.days": "días",
        "toolbar.concurrent": "Hilos",
        "toolbar.timeout": "Tiempo de espera",
        "toolbar.cache": "Caché",
        "toolbar.hours": "h",
        "toolbar.search": "Buscar",
        "toolbar.unread_only": "Solo no leídos",
        "toolbar.language": "Idioma",
        # ===== Left column =====
        "left.blogs": "Blogs",
        "left.show_all": "Mostrar todo",
        "left.add": "＋ Añadir",
        "left.delete": "Eliminar",
        "left.refresh_feed": "Actualizar fuente",
        "left.feed_count": "{n} fuente(s)",
        # ===== Middle (table headers) =====
        "middle.articles": "Artículos",
        "middle.title": "Título",
        "middle.source": "Fuente",
        "middle.time": "Hora",
        # ===== Right column =====
        "right.details": "Detalles",
        "right.url": "URL",
        "right.refresh_list": "Actualizar lista",
        "right.open_browser": "Abrir en el navegador",
        "right.copy_url": "Copiar URL",
        "right.mark_read": "Marcar leído",
        "right.mark_unread": "Marcar no leído",
        # ===== About / Donation =====
        "about.title": "Acerca de",
        "about.app_name": "Lector RSS",
        "about.view_donation": "Apoyar al autor",
        "about.donation": "Donación",
        "about.donation_fail": "No se pudo cargar la imagen de donación",
        "about.close": "Cerrar",
        "about.text": "lector RSS de múltiples fuentes  Filtro por sitio  Caché local  Marcadores de leídos\nConfigura desde la barra de herramientas superior\nVersión 1.0.0\n\nAutor J.sky\nBlog https://www.suiyan.cc\nProyecto https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "Listo",
        "status.fetching": "Obteniendo artículos...",
        "status.fetching_please_wait": "Obteniendo artículos, espere por favor...",
        "status.no_feeds": "Añade primero fuentes RSS",
        "status.no_cache": "Sin caché. Pulsa Actualizar para obtener.",
        "status.cache_expired": "Caché expirada. Pulsa Actualizar para actualizar el RSS.",
        "status.loaded_cache": "{n} cargados de la caché (obtenidos {fetched}, expiran {expires})",
        "status.select_feed_first": "Selecciona primero una fuente a la izquierda",
        "status.refreshing_one": "Actualizando: {feed}...",
        "status.refresh_fail": "Actualización fallida: {feed}",
        "status.refresh_one_done": "{feed} actualizada: {n} nuevos",
        "status.fetching_one": "Obteniendo: {feed} ({pct:.0f}%)",
        "status.fetch_done": "Obtención completada: {n} artículos",
        "status.sources_failed": "{n} fuentes fallidas (marcadas en rojo, ver el menú para detalles)",
        "status.copied": "URL copiada al portapapeles",
        "status.search": "Buscando: '{kw}'",
        "status.articles_count": "{n} artículos",
        "status.unread_count": "{n} no leídos",
        "status.data_incomplete": "Los datos no cubren todo el rango. Pulsa Actualizar para más.",
        "status.opened_in_browser": "Abierto en el navegador: {title}",
        # ===== Dialogs =====
        "dlg.error": "Error",
        "dlg.warning": "Aviso",
        "dlg.refresh_fail": "Actualización fallida: {e}",
        "dlg.fetch_fail": "Error al obtener artículos: {e}",
        "dlg.failure_log_title": "Fallos de obtención",
        "dlg.no_failure_records": "No hay registros de fallos",
        "dlg.no_read_marks": "No hay lecturas que borrar",
        "dlg.clear_read_title": "Borrar lecturas",
        "dlg.clear_read_confirm": "¿Borrar todas las lecturas?\nTodos los artículos se mostrarán como no leídos.",
        "dlg.cleared_read": "Se borraron todas las lecturas",
        "dlg.save_config_fail": "Error al guardar la configuración",
        "dlg.add_feed_title": "Añadir fuente RSS",
        "dlg.add_feed_hint": "Una URL por línea, o separadas por comas:",
        "dlg.cancel": "Cancelar",
        "dlg.add": "Añadir",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(sin título)",
        "empty.no_link": "(sin enlace)",
        "empty.no_body": "Este artículo no proporciona contenido ni resumen.\n\nPulsa \"Abrir en el navegador\" para ver la página original.",
        "empty.body_truncated": "... (el contenido es demasiado largo, recortado; abre el navegador para la versión completa)",
        "empty.detail_placeholder": "\n\n\n  ◇ Haz clic en cualquier título de artículo de la lista central\n  para previsualizar el resumen y el contenido de RSS aquí\n\n\n  Doble clic en un artículo para abrirlo en el navegador",
        # ===== rss_core format_time =====
        "time.just_now": "ahora mismo",
        "time.minutes_ago": "hace {n} min",
        "time.hours_ago": "hace {n} h",
        "time.days_ago": "hace {n} días",
        "time.weeks_ago": "hace {n} sem",
        # ===== rss_core print =====
        "core.config_load_fail": "Error al cargar el archivo de configuración: {e}. Usando valores por defecto.",
        "core.first_run": "Primera ejecución: se creó config.json con las fuentes del autor. Los archivos de datos se generarán al usarlos.",
        "core.save_config_fail": "Error al guardar la configuración: {e}",
        "core.save_cache_fail": "Error al guardar la caché de obtención: {e}",
        "core.save_read_fail": "Error al guardar el estado de lecturas: {e}",
        "core.save_failures_fail": "Error al guardar los registros de fallos: {e}",
        "core.cache_hit": "Obtenido en la última hora, usando la caché local (pulsa Actualizar para forzar)",
        "core.batch_callback_cache_fail": "Error en batch_callback(cache) (ignorado): {e}",
        "core.batch_callback_fail": "Error en batch_callback (ignorado): {e}",
        "core.process_feed_fail": "Error al procesar el resultado de {feed}: {e}",
        "core.network_error": "Error de red: {e}",
        "core.parse_error": "Error de análisis: {e}",
        "core.timeout_error": "Tiempo de espera de obtención (>{n}s)",
        "core.unknown_error": "Error desconocido",
    },

    "fr_FR": {
        # ===== Menu =====
        "menu.file": "Fichier",
        "menu.help": "Aide",
        "menu.about": "À propos",
        "menu.refresh_articles": "Actualiser les articles",
        "menu.show_all": "Afficher tous les articles",
        "menu.failure_log": "Échecs de récupération",
        "menu.clear_read": "Effacer les lus",
        "menu.exit": "Quitter",
        # ===== Toolbar =====
        "toolbar.refresh": "Actualiser",
        "toolbar.recent": "Derniers",
        "toolbar.days": "jours",
        "toolbar.concurrent": "Parallèle",
        "toolbar.timeout": "Délai",
        "toolbar.cache": "Cache",
        "toolbar.hours": "h",
        "toolbar.search": "Rechercher",
        "toolbar.unread_only": "Non lus uniquement",
        "toolbar.language": "Langue",
        # ===== Left column =====
        "left.blogs": "Blogs",
        "left.show_all": "Tout afficher",
        "left.add": "＋ Ajouter",
        "left.delete": "Supprimer",
        "left.refresh_feed": "Actualiser la source",
        "left.feed_count": "{n} source(s)",
        # ===== Middle (table headers) =====
        "middle.articles": "Articles",
        "middle.title": "Titre",
        "middle.source": "Source",
        "middle.time": "Heure",
        # ===== Right column =====
        "right.details": "Détails",
        "right.url": "URL",
        "right.refresh_list": "Actualiser la liste",
        "right.open_browser": "Ouvrir dans le navigateur",
        "right.copy_url": "Copier l'URL",
        "right.mark_read": "Marquer comme lu",
        "right.mark_unread": "Marquer comme non lu",
        # ===== About / Donation =====
        "about.title": "À propos",
        "about.app_name": "Lecteur RSS",
        "about.view_donation": "Soutenir l'auteur",
        "about.donation": "Don",
        "about.donation_fail": "Échec du chargement de l'image de don",
        "about.close": "Fermer",
        "about.text": "lecteur RSS multi-sources  filtrage par site  cache local  marqueurs de lecture\nConfigurez depuis la barre d'outils en haut\nVersion 1.0.0\n\nAuteur J.sky\nBlog https://www.suiyan.cc\nProjet https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "Prêt",
        "status.fetching": "Récupération des articles...",
        "status.fetching_please_wait": "Récupération des articles, patientez...",
        "status.no_feeds": "Ajoutez d'abord des sources RSS",
        "status.no_cache": "Pas de cache. Cliquez sur Actualiser pour récupérer.",
        "status.cache_expired": "Cache expiré. Cliquez sur Actualiser pour mettre à jour.",
        "status.loaded_cache": "{n} chargés depuis le cache (récupérés {fetched}, expire {expires})",
        "status.select_feed_first": "Sélectionnez d'abord une source à gauche",
        "status.refreshing_one": "Actualisation : {feed}...",
        "status.refresh_fail": "Échec de l'actualisation : {feed}",
        "status.refresh_one_done": "{feed} actualisée : {n} nouveaux",
        "status.fetching_one": "Récupération : {feed} ({pct:.0f}%)",
        "status.fetch_done": "Récupération terminée : {n} articles",
        "status.sources_failed": "{n} sources en échec (en rouge, voir le menu pour les détails)",
        "status.copied": "URL copiée dans le presse-papiers",
        "status.search": "Recherche : '{kw}'",
        "status.articles_count": "{n} articles",
        "status.unread_count": "{n} non lus",
        "status.data_incomplete": "Les données ne couvrent pas toute la période. Cliquez sur Actualiser pour plus.",
        "status.opened_in_browser": "Ouvert dans le navigateur : {title}",
        # ===== Dialogs =====
        "dlg.error": "Erreur",
        "dlg.warning": "Avertissement",
        "dlg.refresh_fail": "Échec de l'actualisation : {e}",
        "dlg.fetch_fail": "Échec de la récupération des articles : {e}",
        "dlg.failure_log_title": "Échecs de récupération",
        "dlg.no_failure_records": "Aucun registre d'échec",
        "dlg.no_read_marks": "Aucune lecture à effacer",
        "dlg.clear_read_title": "Effacer les marqueurs de lecture",
        "dlg.clear_read_confirm": "Effacer tous les articles lus ?\nTous les articles s'afficheront comme non lus.",
        "dlg.cleared_read": "Marqueurs de lecture effacés",
        "dlg.save_config_fail": "Échec de la sauvegarde de la configuration",
        "dlg.add_feed_title": "Ajouter une source RSS",
        "dlg.add_feed_hint": "Une URL par ligne, ou séparées par des virgules :",
        "dlg.cancel": "Annuler",
        "dlg.add": "Ajouter",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(sans titre)",
        "empty.no_link": "(sans lien)",
        "empty.no_body": "Cet article ne fournit ni contenu ni résumé.\n\nCliquez sur \"Ouvrir dans le navigateur\" pour voir la page originale.",
        "empty.body_truncated": "... (contenu trop long, tronqué ; ouvrez le navigateur pour la version complète)",
        "empty.detail_placeholder": "\n\n\n  ◇ Cliquez sur un titre d'article dans la liste du milieu\n  pour prévisualiser le résumé et le contenu RSS ici\n\n\n  Double-clic sur un article pour l'ouvrir dans le navigateur",
        # ===== rss_core format_time =====
        "time.just_now": "à l'instant",
        "time.minutes_ago": "il y a {n} min",
        "time.hours_ago": "il y a {n} h",
        "time.days_ago": "il y a {n} jours",
        "time.weeks_ago": "il y a {n} sem",
        # ===== rss_core print =====
        "core.config_load_fail": "Échec du chargement du fichier de configuration : {e}. Utilisation des valeurs par défaut.",
        "core.first_run": "Première exécution : config.json créé avec les sources de l'auteur. Les fichiers de données seront générés à l'usage.",
        "core.save_config_fail": "Échec de la sauvegarde de la configuration : {e}",
        "core.save_cache_fail": "Échec de la sauvegarde du cache de récupération : {e}",
        "core.save_read_fail": "Échec de la sauvegarde des marqueurs de lecture : {e}",
        "core.save_failures_fail": "Erreur lors de la sauvegarde des registres d'échec : {e}",
        "core.cache_hit": "Récupéré dans la dernière heure, utilisation du cache local (cliquez sur Actualiser pour forcer)",
        "core.batch_callback_cache_fail": "Erreur dans batch_callback(cache) (ignorée) : {e}",
        "core.batch_callback_fail": "Erreur dans batch_callback (ignorée) : {e}",
        "core.process_feed_fail": "Erreur lors du traitement du résultat de {feed} : {e}",
        "core.network_error": "Erreur réseau : {e}",
        "core.parse_error": "Erreur d'analyse : {e}",
        "core.timeout_error": "Délai de récupération dépassé (>{n}s)",
        "core.unknown_error": "Erreur inconnue",
    },

    "it_IT": {
        # ===== Menu =====
        "menu.file": "File",
        "menu.help": "Aiuto",
        "menu.about": "Info",
        "menu.refresh_articles": "Aggiorna articoli",
        "menu.show_all": "Mostra tutti gli articoli",
        "menu.failure_log": "Fallimenti recupero",
        "menu.clear_read": "Cancella letti",
        "menu.exit": "Esci",
        # ===== Toolbar =====
        "toolbar.refresh": "Aggiorna",
        "toolbar.recent": "Ultimi",
        "toolbar.days": "giorni",
        "toolbar.concurrent": "Parallelo",
        "toolbar.timeout": "Timeout",
        "toolbar.cache": "Cache",
        "toolbar.hours": "h",
        "toolbar.search": "Cerca",
        "toolbar.unread_only": "Solo non letti",
        "toolbar.language": "Lingua",
        # ===== Left column =====
        "left.blogs": "Blog",
        "left.show_all": "Mostra tutto",
        "left.add": "＋ Aggiungi",
        "left.delete": "Elimina",
        "left.refresh_feed": "Aggiorna fonte",
        "left.feed_count": "{n} fonte(i)",
        # ===== Middle (table headers) =====
        "middle.articles": "Articoli",
        "middle.title": "Titolo",
        "middle.source": "Fonte",
        "middle.time": "Ora",
        # ===== Right column =====
        "right.details": "Dettagli",
        "right.url": "URL",
        "right.refresh_list": "Aggiorna lista",
        "right.open_browser": "Apri nel browser",
        "right.copy_url": "Copia URL",
        "right.mark_read": "Segna come letto",
        "right.mark_unread": "Segna come non letto",
        # ===== About / Donation =====
        "about.title": "Info",
        "about.app_name": "Lettore RSS",
        "about.view_donation": "Sostieni l'autore",
        "about.donation": "Donazione",
        "about.donation_fail": "Caricamento dell'immagine di donazione non riuscito",
        "about.close": "Chiudi",
        "about.text": "lettore RSS multi-fonte  filtro per sito  cache locale  segnalibri di lettura\nConfigura dalla barra degli strumenti in alto\nVersione 1.0.0\n\nAutore J.sky\nBlog https://www.suiyan.cc\nProgetto https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "Pronto",
        "status.fetching": "Recupero articoli...",
        "status.fetching_please_wait": "Recupero articoli, attendere prego...",
        "status.no_feeds": "Aggiungi prima fonti RSS",
        "status.no_cache": "Nessuna cache. Clicca Aggiorna per recuperare.",
        "status.cache_expired": "Cache scaduta. Clicca Aggiorna per aggiornare.",
        "status.loaded_cache": "{n} caricati dalla cache (recuperati {fetched}, scadono {expires})",
        "status.select_feed_first": "Seleziona prima una fonte a sinistra",
        "status.refreshing_one": "Aggiornamento: {feed}...",
        "status.refresh_fail": "Aggiornamento non riuscito: {feed}",
        "status.refresh_one_done": "{feed} aggiornata: {n} nuovi",
        "status.fetching_one": "Recupero: {feed} ({pct:.0f}%)",
        "status.fetch_done": "Recupero completato: {n} articoli",
        "status.sources_failed": "{n} fonti fallite (in rosso, vedi il menu per i dettagli)",
        "status.copied": "URL copiata negli appunti",
        "status.search": "Ricerca: '{kw}'",
        "status.articles_count": "{n} articoli",
        "status.unread_count": "{n} non letti",
        "status.data_incomplete": "I dati non coprono l'intero intervallo. Clicca Aggiorna per altro.",
        "status.opened_in_browser": "Aperto nel browser: {title}",
        # ===== Dialogs =====
        "dlg.error": "Errore",
        "dlg.warning": "Avviso",
        "dlg.refresh_fail": "Aggiornamento non riuscito: {e}",
        "dlg.fetch_fail": "Recupero articoli non riuscito: {e}",
        "dlg.failure_log_title": "Fallimenti recupero",
        "dlg.no_failure_records": "Nessun registro di fallimenti",
        "dlg.no_read_marks": "Nessuna lettura da cancellare",
        "dlg.clear_read_title": "Cancella segnalibri di lettura",
        "dlg.clear_read_confirm": "Cancellare tutte le letture?\nTutti gli articoli verranno mostrati come non letti.",
        "dlg.cleared_read": "Letture cancellate",
        "dlg.save_config_fail": "Salvataggio configurazione non riuscito",
        "dlg.add_feed_title": "Aggiungi fonte RSS",
        "dlg.add_feed_hint": "Un URL per riga, o separati da virgole:",
        "dlg.cancel": "Annulla",
        "dlg.add": "Aggiungi",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(senza titolo)",
        "empty.no_link": "(senza link)",
        "empty.no_body": "Questo articolo non fornisce contenuto né sommario.\n\nClicca \"Apri nel browser\" per la pagina originale.",
        "empty.body_truncated": "... (contenuto troppo lungo, troncato; apri il browser per la versione completa)",
        "empty.detail_placeholder": "\n\n\n  ◇ Clicca su un titolo di articolo nell'elenco centrale\n  per l'anteprima del sommario e del contenuto RSS qui\n\n\n  Doppio clic su un articolo per aprirlo nel browser",
        # ===== rss_core format_time =====
        "time.just_now": "adesso",
        "time.minutes_ago": "{n} min fa",
        "time.hours_ago": "{n} h fa",
        "time.days_ago": "{n} giorni fa",
        "time.weeks_ago": "{n} sett fa",
        # ===== rss_core print =====
        "core.config_load_fail": "Caricamento file di configurazione non riuscito: {e}. Uso dei valori predefiniti.",
        "core.first_run": "Prima esecuzione: creato config.json con le fonti dell'autore. I file di dati verranno generati all'uso.",
        "core.save_config_fail": "Salvataggio configurazione non riuscito: {e}",
        "core.save_cache_fail": "Salvataggio cache di recupero non riuscito: {e}",
        "core.save_read_fail": "Salvataggio segnalibri di lettura non riuscito: {e}",
        "core.save_failures_fail": "Errore nel salvataggio dei registri di fallimento: {e}",
        "core.cache_hit": "Recuperato nell'ultima ora, uso della cache locale (clicca Aggiorna per forzare)",
        "core.batch_callback_cache_fail": "Errore in batch_callback(cache) (ignorato): {e}",
        "core.batch_callback_fail": "Errore in batch_callback (ignorato): {e}",
        "core.process_feed_fail": "Errore nell'elaborare il risultato di {feed}: {e}",
        "core.network_error": "Errore di rete: {e}",
        "core.parse_error": "Errore di analisi: {e}",
        "core.timeout_error": "Timeout di recupero (>{n}s)",
        "core.unknown_error": "Errore sconosciuto",
    },

    "ja_JP": {
        # ===== Menu =====
        "menu.file": "ファイル",
        "menu.help": "ヘルプ",
        "menu.about": "このアプリについて",
        "menu.refresh_articles": "記事を更新",
        "menu.show_all": "すべての記事を表示",
        "menu.failure_log": "取得失敗履歴",
        "menu.clear_read": "既読マークを消去",
        "menu.exit": "終了",
        # ===== Toolbar =====
        "toolbar.refresh": "リフレッシュ",
        "toolbar.recent": "最近",
        "toolbar.days": "日",
        "toolbar.concurrent": "同時",
        "toolbar.timeout": "タイムアウト",
        "toolbar.cache": "キャッシュ",
        "toolbar.hours": "時間",
        "toolbar.search": "検索",
        "toolbar.unread_only": "未読のみ",
        "toolbar.language": "言語",
        # ===== Left column =====
        "left.blogs": "ブログ",
        "left.show_all": "すべて表示",
        "left.add": "＋ 追加",
        "left.delete": "削除",
        "left.refresh_feed": "このソースを更新",
        "left.feed_count": "{n} 件のフィード",
        # ===== Middle (table headers) =====
        "middle.articles": "記事",
        "middle.title": "タイトル",
        "middle.source": "出典",
        "middle.time": "時間",
        # ===== Right column =====
        "right.details": "詳細",
        "right.url": "URL",
        "right.refresh_list": "一覧を更新",
        "right.open_browser": "ブラウザで開く",
        "right.copy_url": "URLをコピー",
        "right.mark_read": "既読にする",
        "right.mark_unread": "未読にする",
        # ===== About / Donation =====
        "about.title": "このアプリについて",
        "about.app_name": "RSS 購読リーダー",
        "about.view_donation": "支援する",
        "about.donation": "支援",
        "about.donation_fail": "支援画像の読み込みに失敗しました",
        "about.close": "閉じる",
        "about.text": "複数のRSSソースの購読 サイト別フィルタ ローカルキャッシュ 既読管理\n設定は上部のツールバーから\nバージョン 1.0.0\n\n作者 J.sky\nブログ https://www.suiyan.cc\nプロジェクト https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "準備完了",
        "status.fetching": "記事を取得中...",
        "status.fetching_please_wait": "記事を取得しています、お待ちください...",
        "status.no_feeds": "まずRSSソースを追加してください",
        "status.no_cache": "キャッシュがありません。更新ボタンを押して取得してください",
        "status.cache_expired": "キャッシュの有効期限が切れました。更新ボタンでRSSを更新してください",
        "status.loaded_cache": "キャッシュから {n} 件を読み込みました（取得 {fetched}、{expires} に失効）",
        "status.select_feed_first": "左のリストでソースを選択してください",
        "status.refreshing_one": "{feed} を更新中...",
        "status.refresh_fail": "更新失敗: {feed}",
        "status.refresh_one_done": "{feed} を更新しました：{n} 件追加",
        "status.fetching_one": "取得中: {feed} ({pct:.0f}%)",
        "status.fetch_done": "取得完了：{n} 件",
        "status.sources_failed": "{n} 件のソースで取得に失敗しました（赤色表示、メニューで詳細を確認）",
        "status.copied": "URLをクリップボードにコピーしました",
        "status.search": "検索: '{kw}'",
        "status.articles_count": "{n} 件の記事",
        "status.unread_count": "{n} 件の未読",
        "status.data_incomplete": "データが期間全体をカバーしていません。更新してください",
        "status.opened_in_browser": "ブラウザで開きました: {title}",
        # ===== Dialogs =====
        "dlg.error": "エラー",
        "dlg.warning": "警告",
        "dlg.refresh_fail": "更新失敗: {e}",
        "dlg.fetch_fail": "記事の取得に失敗しました: {e}",
        "dlg.failure_log_title": "取得失敗履歴",
        "dlg.no_failure_records": "取得失敗の記録はありません",
        "dlg.no_read_marks": "消せる既読マークがありません",
        "dlg.clear_read_title": "既読マークを消去",
        "dlg.clear_read_confirm": "すべての既読マークを消去しますか？\nすべての記事が未読として表示されます。",
        "dlg.cleared_read": "すべての既読マークを消去しました",
        "dlg.save_config_fail": "設定の保存に失敗しました",
        "dlg.add_feed_title": "RSSソースを追加",
        "dlg.add_feed_hint": "1行に1つのRSSソース、またはカンマ区切り（半角/全角）で入力してください：",
        "dlg.cancel": "キャンセル",
        "dlg.add": "追加",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(タイトルなし)",
        "empty.no_link": "(リンクなし)",
        "empty.no_body": "この記事には本文も要約も提供されていません。\n\n「ブラウザで開く」を押すと元のページを見られます。",
        "empty.body_truncated": "……（本文が長すぎるため切り詰めました、完全版はブラウザで開いてください）",
        "empty.detail_placeholder": "\n\n\n  ◇ 中央の記事一覧のタイトルをクリック\n  右のペインでRSSの要約と本文をプレビューできます\n\n\n  記事をダブルクリックでブラウザで開けます",
        # ===== rss_core format_time =====
        "time.just_now": "たった今",
        "time.minutes_ago": "{n}分前",
        "time.hours_ago": "{n}時間前",
        "time.days_ago": "{n}日前",
        "time.weeks_ago": "{n}週間前",
        # ===== rss_core print =====
        "core.config_load_fail": "設定ファイルの読み込みに失敗しました: {e}、デフォルト設定を使用します",
        "core.first_run": "初回実行：config.jsonを作成しました（作者の購読ソースを含む）、実行データファイルは使用時に生成されます",
        "core.save_config_fail": "設定の保存に失敗しました: {e}",
        "core.save_cache_fail": "取得キャッシュの保存に失敗しました: {e}",
        "core.save_read_fail": "既読状態の保存に失敗しました: {e}",
        "core.save_failures_fail": "失敗記録の保存エラー: {e}",
        "core.cache_hit": "1時間以内に取得済みのため、ローカルキャッシュを使用します（強制更新するには更新ボタンを押してください）",
        "core.batch_callback_cache_fail": "batch_callback(cache) エラー（無視）: {e}",
        "core.batch_callback_fail": "batch_callback エラー（無視）: {e}",
        "core.process_feed_fail": "{feed} の処理中にエラー: {e}",
        "core.network_error": "ネットワークエラー: {e}",
        "core.parse_error": "解析エラー: {e}",
        "core.timeout_error": "取得タイムアウト（>{n}s）",
        "core.unknown_error": "不明なエラー",
    },

    "ko_KR": {
        # ===== Menu =====
        "menu.file": "파일",
        "menu.help": "도움말",
        "menu.about": "정보",
        "menu.refresh_articles": "기사 새로고침",
        "menu.show_all": "모든 기사 보기",
        "menu.failure_log": "수집 실패 기록",
        "menu.clear_read": "읽음 표시 지우기",
        "menu.exit": "종료",
        # ===== Toolbar =====
        "toolbar.refresh": "새로고침",
        "toolbar.recent": "최근",
        "toolbar.days": "일",
        "toolbar.concurrent": "동시",
        "toolbar.timeout": "시간 초과",
        "toolbar.cache": "캐시",
        "toolbar.hours": "시간",
        "toolbar.search": "검색",
        "toolbar.unread_only": "읽지 않음만",
        "toolbar.language": "언어",
        # ===== Left column =====
        "left.blogs": "블로그",
        "left.show_all": "전체 보기",
        "left.add": "＋ 추가",
        "left.delete": "삭제",
        "left.refresh_feed": "이 소스 새로고침",
        "left.feed_count": "{n}개 소스",
        # ===== Middle (table headers) =====
        "middle.articles": "기사",
        "middle.title": "제목",
        "middle.source": "출처",
        "middle.time": "시간",
        # ===== Right column =====
        "right.details": "상세",
        "right.url": "주소",
        "right.refresh_list": "목록 새로고침",
        "right.open_browser": "브라우저로 열기",
        "right.copy_url": "주소 복사",
        "right.mark_read": "읽음으로 표시",
        "right.mark_unread": "읽지 않음으로 표시",
        # ===== About / Donation =====
        "about.title": "정보",
        "about.app_name": "RSS 구독 리더",
        "about.view_donation": "후원하기",
        "about.donation": "후원",
        "about.donation_fail": "후원 이미지를 로드하지 못했습니다",
        "about.close": "닫기",
        "about.text": "다중 RSS 구독  사이트별 필터  로컬 캐시  읽음 표시\n설정은 상단 도구 모음에서\n버전 1.0.0\n\n저자 J.sky\n블로그 https://www.suiyan.cc\n프로젝트 https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "준비됨",
        "status.fetching": "기사를 가져오는 중...",
        "status.fetching_please_wait": "기사를 가져오고 있습니다, 잠시 기다려 주세요...",
        "status.no_feeds": "먼저 RSS 소스를 추가하세요",
        "status.no_cache": "캐시가 없습니다. 새로고침 버튼을 눌러 가져오세요",
        "status.cache_expired": "캐시 유효 시간이 지났습니다. 새로고침 버튼으로 RSS를 갱신하세요",
        "status.loaded_cache": "캐시에서 {n}개 로드 (가져옴 {fetched}, {expires}에 만료)",
        "status.select_feed_first": "먼저 왼쪽 목록에서 소스를 선택하세요",
        "status.refreshing_one": "{feed} 새로고침 중...",
        "status.refresh_fail": "새로고침 실패: {feed}",
        "status.refresh_one_done": "{feed} 새로고침 완료: 신규 {n}개",
        "status.fetching_one": "가져오는 중: {feed} ({pct:.0f}%)",
        "status.fetch_done": "가져오기 완료: {n}개",
        "status.sources_failed": "{n}개 소스 수집 실패 (적색 표시, 메뉴에서 상세)",
        "status.copied": "주소를 클립보드에 복사했습니다",
        "status.search": "검색: '{kw}'",
        "status.articles_count": "{n}개 기사",
        "status.unread_count": "{n}개 읽지 않음",
        "status.data_incomplete": "데이터가 전체 기간을 다루지 못합니다. 새로고침하세요",
        "status.opened_in_browser": "브라우저로 열었습니다: {title}",
        # ===== Dialogs =====
        "dlg.error": "오류",
        "dlg.warning": "경고",
        "dlg.refresh_fail": "새로고침 실패: {e}",
        "dlg.fetch_fail": "기사 가져오기 실패: {e}",
        "dlg.failure_log_title": "수집 실패 기록",
        "dlg.no_failure_records": "수집 실패 기록이 없습니다",
        "dlg.no_read_marks": "지울 읽음 표시가 없습니다",
        "dlg.clear_read_title": "읽음 표시 지우기",
        "dlg.clear_read_confirm": "모든 읽음 표시를 지우시겠습니까?\n모든 기사가 읽지 않음으로 다시 표시됩니다.",
        "dlg.cleared_read": "모든 읽음 표시를 지웠습니다",
        "dlg.save_config_fail": "설정 저장 실패",
        "dlg.add_feed_title": "RSS 소스 추가",
        "dlg.add_feed_hint": "한 줄에 하나의 RSS 소스, 영어/중국어 쉼표로 구분 가능:",
        "dlg.cancel": "취소",
        "dlg.add": "추가",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(제목 없음)",
        "empty.no_link": "(링크 없음)",
        "empty.no_body": "이 기사에는 본문이나 요약이 제공되지 않습니다.\n\n「브라우저로 열기」를 누르면 원본 페이지를 볼 수 있습니다.",
        "empty.body_truncated": "……(본문이 너무 길어 잘랐습니다; 전체 버전은 브라우저에서 보세요)",
        "empty.detail_placeholder": "\n\n\n  ◇ 중간 목록의 기사 제목을 클릭하면\n  오른쪽에서 RSS 요약과 본문을 미리보기합니다\n\n\n  기사를 더블 클릭하면 브라우저로 열 수 있습니다",
        # ===== rss_core format_time =====
        "time.just_now": "방금",
        "time.minutes_ago": "{n}분 전",
        "time.hours_ago": "{n}시간 전",
        "time.days_ago": "{n}일 전",
        "time.weeks_ago": "{n}주 전",
        # ===== rss_core print =====
        "core.config_load_fail": "설정 파일 로드 실패: {e}, 기본 설정을 사용합니다",
        "core.first_run": "첫 실행: config.json을 생성했습니다 (저자의 구독 소스 포함), 실행 데이터 파일은 사용 시 생성됩니다",
        "core.save_config_fail": "설정 저장 실패: {e}",
        "core.save_cache_fail": "수집 캐시 저장 실패: {e}",
        "core.save_read_fail": "읽음 상태 저장 실패: {e}",
        "core.save_failures_fail": "실패 기록 저장 오류: {e}",
        "core.cache_hit": "1시간 이내에 수집한 로컬 캐시를 사용합니다 (강제 갱신하려면 새로고침 버튼을 누르세요)",
        "core.batch_callback_cache_fail": "batch_callback(cache) 오류 (무시): {e}",
        "core.batch_callback_fail": "batch_callback 오류 (무시): {e}",
        "core.process_feed_fail": "{feed} 결과 처리 오류: {e}",
        "core.network_error": "네트워크 오류: {e}",
        "core.parse_error": "파싱 오류: {e}",
        "core.timeout_error": "수집 시간 초과 (>{n}s)",
        "core.unknown_error": "알 수 없는 오류",
    },

    "pt_BR": {
        # ===== Menu =====
        "menu.file": "Arquivo",
        "menu.help": "Ajuda",
        "menu.about": "Sobre",
        "menu.refresh_articles": "Atualizar artigos",
        "menu.show_all": "Mostrar todos os artigos",
        "menu.failure_log": "Falhas de busca",
        "menu.clear_read": "Limpar lidos",
        "menu.exit": "Sair",
        # ===== Toolbar =====
        "toolbar.refresh": "Atualizar",
        "toolbar.recent": "Últimos",
        "toolbar.days": "dias",
        "toolbar.concurrent": "Paralelo",
        "toolbar.timeout": "Timeout",
        "toolbar.cache": "Cache",
        "toolbar.hours": "h",
        "toolbar.search": "Pesquisar",
        "toolbar.unread_only": "Somente não lidos",
        "toolbar.language": "Idioma",
        # ===== Left column =====
        "left.blogs": "Blogs",
        "left.show_all": "Mostrar tudo",
        "left.add": "＋ Adicionar",
        "left.delete": "Excluir",
        "left.refresh_feed": "Atualizar fonte",
        "left.feed_count": "{n} fonte(s)",
        # ===== Middle (table headers) =====
        "middle.articles": "Artigos",
        "middle.title": "Título",
        "middle.source": "Fonte",
        "middle.time": "Hora",
        # ===== Right column =====
        "right.details": "Detalhes",
        "right.url": "URL",
        "right.refresh_list": "Atualizar lista",
        "right.open_browser": "Abrir no navegador",
        "right.copy_url": "Copiar URL",
        "right.mark_read": "Marcar como lido",
        "right.mark_unread": "Marcar como não lido",
        # ===== About / Donation =====
        "about.title": "Sobre",
        "about.app_name": "Leitor RSS",
        "about.view_donation": "Apoiar o autor",
        "about.donation": "Doação",
        "about.donation_fail": "Falha ao carregar a imagem de doação",
        "about.close": "Fechar",
        "about.text": "leitor RSS de múltiplas fontes  filtro por site  cache local  marcações de lidos\nConfigure pela barra de ferramentas superior\nVersão 1.0.0\n\nAutor J.sky\nBlog https://www.suiyan.cc\nProjeto https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "Pronto",
        "status.fetching": "Buscando artigos...",
        "status.fetching_please_wait": "Buscando artigos, aguarde...",
        "status.no_feeds": "Adicione fontes RSS primeiro",
        "status.no_cache": "Sem cache. Clique em Atualizar para buscar.",
        "status.cache_expired": "Cache expirada. Clique em Atualizar para atualizar o RSS.",
        "status.loaded_cache": "{n} carregados do cache (buscados {fetched}, expiram {expires})",
        "status.select_feed_first": "Selecione uma fonte à esquerda primeiro",
        "status.refreshing_one": "Atualizando: {feed}...",
        "status.refresh_fail": "Falha ao atualizar: {feed}",
        "status.refresh_one_done": "{feed} atualizada: {n} novos",
        "status.fetching_one": "Buscando: {feed} ({pct:.0f}%)",
        "status.fetch_done": "Busca concluída: {n} artigos",
        "status.sources_failed": "{n} fontes falharam (em vermelho, veja o menu para detalhes)",
        "status.copied": "URL copiada para a área de transferência",
        "status.search": "Pesquisando: '{kw}'",
        "status.articles_count": "{n} artigos",
        "status.unread_count": "{n} não lidos",
        "status.data_incomplete": "Os dados não cobrem todo o intervalo. Clique em Atualizar para mais.",
        "status.opened_in_browser": "Aberto no navegador: {title}",
        # ===== Dialogs =====
        "dlg.error": "Erro",
        "dlg.warning": "Aviso",
        "dlg.refresh_fail": "Falha ao atualizar: {e}",
        "dlg.fetch_fail": "Falha ao buscar artigos: {e}",
        "dlg.failure_log_title": "Falhas de busca",
        "dlg.no_failure_records": "Sem registros de falha",
        "dlg.no_read_marks": "Sem marcações de leitura para limpar",
        "dlg.clear_read_title": "Limpar marcações de leitura",
        "dlg.clear_read_confirm": "Limpar todas as marcações de leitura?\nTodos os artigos serão exibidos como não lidos.",
        "dlg.cleared_read": "Marcações de leitura limpas",
        "dlg.save_config_fail": "Falha ao salvar a configuração",
        "dlg.add_feed_title": "Adicionar fonte RSS",
        "dlg.add_feed_hint": "Uma URL por linha, ou separadas por vírgulas:",
        "dlg.cancel": "Cancelar",
        "dlg.add": "Adicionar",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(sem título)",
        "empty.no_link": "(sem link)",
        "empty.no_body": "Este artigo não fornece conteúdo nem resumo.\n\nClique em \"Abrir no navegador\" para ver a página original.",
        "empty.body_truncated": "... (conteúdo muito longo, recortado; abra o navegador para a versão completa)",
        "empty.detail_placeholder": "\n\n\n  ◇ Clique em qualquer título de artigo na lista do meio\n  para pré-visualizar o resumo e o conteúdo do RSS aqui\n\n\n  Clique duas vezes em um artigo para abri-lo no navegador",
        # ===== rss_core format_time =====
        "time.just_now": "agora mesmo",
        "time.minutes_ago": "há {n} min",
        "time.hours_ago": "há {n} h",
        "time.days_ago": "há {n} dias",
        "time.weeks_ago": "há {n} sem",
        # ===== rss_core print =====
        "core.config_load_fail": "Falha ao carregar o arquivo de configuração: {e}. Usando padrões.",
        "core.first_run": "Primeira execução: config.json criado com as fontes do autor. Arquivos de dados serão gerados conforme o uso.",
        "core.save_config_fail": "Falha ao salvar a configuração: {e}",
        "core.save_cache_fail": "Falha ao salvar o cache de busca: {e}",
        "core.save_read_fail": "Falha ao salvar as marcações de leitura: {e}",
        "core.save_failures_fail": "Erro ao salvar registros de falha: {e}",
        "core.cache_hit": "Busca na última hora, usando cache local (clique em Atualizar para forçar)",
        "core.batch_callback_cache_fail": "Erro em batch_callback(cache) (ignorado): {e}",
        "core.batch_callback_fail": "Erro em batch_callback (ignorado): {e}",
        "core.process_feed_fail": "Erro ao processar o resultado de {feed}: {e}",
        "core.network_error": "Erro de rede: {e}",
        "core.parse_error": "Erro de análise: {e}",
        "core.timeout_error": "Timeout de busca (>{n}s)",
        "core.unknown_error": "Erro desconhecido",
    },

    "vi_VN": {
        # ===== Menu =====
        "menu.file": "Tệp",
        "menu.help": "Trợ giúp",
        "menu.about": "Giới thiệu",
        "menu.refresh_articles": "Làm mới bài viết",
        "menu.show_all": "Hiển thị tất cả bài viết",
        "menu.failure_log": "Lỗi lấy dữ liệu",
        "menu.clear_read": "Xóa đã đọc",
        "menu.exit": "Thoát",
        # ===== Toolbar =====
        "toolbar.refresh": "Làm mới",
        "toolbar.recent": "Gần đây",
        "toolbar.days": "ngày",
        "toolbar.concurrent": "Song song",
        "toolbar.timeout": "Hết thời gian",
        "toolbar.cache": "Bộ nhớ đệm",
        "toolbar.hours": "giờ",
        "toolbar.search": "Tìm kiếm",
        "toolbar.unread_only": "Chưa đọc",
        "toolbar.language": "Ngôn ngữ",
        # ===== Left column =====
        "left.blogs": "Blog",
        "left.show_all": "Hiển thị tất cả",
        "left.add": "＋ Thêm",
        "left.delete": "Xóa",
        "left.refresh_feed": "Làm mới nguồn",
        "left.feed_count": "{n} nguồn",
        # ===== Middle (table headers) =====
        "middle.articles": "Bài viết",
        "middle.title": "Tiêu đề",
        "middle.source": "Nguồn",
        "middle.time": "Thời gian",
        # ===== Right column =====
        "right.details": "Chi tiết",
        "right.url": "Địa chỉ",
        "right.refresh_list": "Làm mới danh sách",
        "right.open_browser": "Mở trong trình duyệt",
        "right.copy_url": "Sao chép địa chỉ",
        "right.mark_read": "Đánh dấu đã đọc",
        "right.mark_unread": "Đánh dấu chưa đọc",
        # ===== About / Donation =====
        "about.title": "Giới thiệu",
        "about.app_name": "Trình đọc RSS",
        "about.view_donation": "Ủng hộ tác giả",
        "about.donation": "Ủng hộ",
        "about.donation_fail": "Tải ảnh ủng hộ thất bại",
        "about.close": "Đóng",
        "about.text": "Trình đọc RSS nhiều nguồn  Lọc theo website  Bộ nhớ đệm cục bộ  Đánh dấu đã đọc\nCấu hình trên thanh công cụ phía trên\nPhiên bản 1.0.0\n\nTác giả J.sky\nBlog https://www.suiyan.cc\nDự án https://github.com/bosichong/python_rss_subscription",
        # ===== Status / hints =====
        "status.ready": "Sẵn sàng",
        "status.fetching": "Đang lấy bài viết...",
        "status.fetching_please_wait": "Đang lấy bài viết, vui lòng đợi...",
        "status.no_feeds": "Trước tiên hãy thêm nguồn RSS",
        "status.no_cache": "Chưa có bộ nhớ đệm. Nhấn Làm mới để lấy.",
        "status.cache_expired": "Bộ nhớ đệm đã hết hạn. Nhấn Làm mới để cập nhật RSS.",
        "status.loaded_cache": "Đã tải {n} từ bộ nhớ đệm (lấy lúc {fetched}, hết hạn {expires})",
        "status.select_feed_first": "Trước tiên chọn một nguồn bên trái",
        "status.refreshing_one": "Đang làm mới: {feed}...",
        "status.refresh_fail": "Làm mới thất bại: {feed}",
        "status.refresh_one_done": "Đã làm mới {feed}: {n} bài mới",
        "status.fetching_one": "Đang lấy: {feed} ({pct:.0f}%)",
        "status.fetch_done": "Lấy xong: {n} bài viết",
        "status.sources_failed": "{n} nguồn lấy thất bại (đỏ, xem menu để biết chi tiết)",
        "status.copied": "Đã sao chép địa chỉ vào bảng tạm",
        "status.search": "Tìm kiếm: '{kw}'",
        "status.articles_count": "{n} bài viết",
        "status.unread_count": "{n} chưa đọc",
        "status.data_incomplete": "Dữ liệu không phủ kín toàn bộ phạm vi. Nhấn Làm mới để lấy thêm.",
        "status.opened_in_browser": "Đã mở trong trình duyệt: {title}",
        # ===== Dialogs =====
        "dlg.error": "Lỗi",
        "dlg.warning": "Cảnh báo",
        "dlg.refresh_fail": "Làm mới thất bại: {e}",
        "dlg.fetch_fail": "Lấy bài viết thất bại: {e}",
        "dlg.failure_log_title": "Lỗi lấy dữ liệu",
        "dlg.no_failure_records": "Chưa có bản ghi lỗi",
        "dlg.no_read_marks": "Không có đánh dấu đã đọc nào để xóa",
        "dlg.clear_read_title": "Xóa đánh dấu đã đọc",
        "dlg.clear_read_confirm": "Xóa tất cả đánh dấu đã đọc?\nTất cả bài viết sẽ hiển thị lại là chưa đọc.",
        "dlg.cleared_read": "Đã xóa tất cả đánh dấu đã đọc",
        "dlg.save_config_fail": "Lưu cấu hình thất bại",
        "dlg.add_feed_title": "Thêm nguồn RSS",
        "dlg.add_feed_hint": "Một URL mỗi dòng, hoặc phân tách bằng dấu phẩy:",
        "dlg.cancel": "Hủy",
        "dlg.add": "Thêm",
        # ===== Empty state / placeholders =====
        "empty.no_title": "(không tiêu đề)",
        "empty.no_link": "(không liên kết)",
        "empty.no_body": "Bài viết này không cung cấp nội dung hay tóm tắt.\n\nNhấn \"Mở trong trình duyệt\" để xem trang gốc.",
        "empty.body_truncated": "... (nội dung quá dài, đã cắt ngắn; mở trình duyệt để xem bản đầy đủ)",
        "empty.detail_placeholder": "\n\n\n  ◇ Nhấn vào tiêu đề bài viết trong danh sách giữa\n  để xem trước tóm tắt và nội dung RSS bên phải\n\n\n  Nhấn đúp vào bài viết để mở trong trình duyệt",
        # ===== rss_core format_time =====
        "time.just_now": "vừa xong",
        "time.minutes_ago": "{n} phút trước",
        "time.hours_ago": "{n} giờ trước",
        "time.days_ago": "{n} ngày trước",
        "time.weeks_ago": "{n} tuần trước",
        # ===== rss_core print =====
        "core.config_load_fail": "Tệp cấu hình tải không thành công: {e}, dùng cấu hình mặc định",
        "core.first_run": "Lần chạy đầu: đã tạo config.json (các nguồn của tác giả), tệp dữ liệu sẽ tạo khi dùng",
        "core.save_config_fail": "Lưu cấu hình thất bại: {e}",
        "core.save_cache_fail": "Lưu bộ nhớ đệm lấy dữ liệu thất bại: {e}",
        "core.save_read_fail": "Lưu trạng thái đã đọc thất bại: {e}",
        "core.save_failures_fail": "Lỗi lưu bản ghi lỗi: {e}",
        "core.cache_hit": "Đã lấy trong giờ qua, dùng bộ nhớ đệm cục bộ (nhấn Làm mới để ép buộc)",
        "core.batch_callback_cache_fail": "batch_callback(cache) lỗi (bỏ qua): {e}",
        "core.batch_callback_fail": "batch_callback lỗi (bỏ qua): {e}",
        "core.process_feed_fail": "Xử lý kết quả của {feed} lỗi: {e}",
        "core.network_error": "Lỗi mạng: {e}",
        "core.parse_error": "Lỗi phân tích: {e}",
        "core.timeout_error": "Hết thời gian lấy (>{n}s)",
        "core.unknown_error": "Lỗi không rõ",
    },
}

# 支持的语言代码（config 里 'language' 字段可用的值），按 ASCII 排序保证下拉框顺序稳定
SUPPORTED_LANGS = ['de_DE', 'en_US', 'es_ES', 'fr_FR', 'it_IT', 'ja_JP', 'ko_KR', 'pt_BR', 'vi_VN', 'zh_CN', 'zh_TW']
DISPLAY_NAMES = {
    'de_DE': 'Deutsch',
    'en_US': 'English',
    'es_ES': 'Español',
    'fr_FR': 'Français',
    'it_IT': 'Italiano',
    'ja_JP': '日本語',
    'ko_KR': '한국어',
    'pt_BR': 'Português',
    'vi_VN': 'Tiếng Việt',
    'zh_CN': '简体中文',
    'zh_TW': '繁體中文',
}

# 当前语言 —— 默认 'auto'，首次调用 init() 时根据系统检测
_current_lang = 'auto'
_initialized = False


# 语言子标签（locale 前缀）→ 支持的语言代码
# zh 按子标签区分简繁；es_* 统一归 es_ES；pt_* 统一归 pt_BR（巴葡，社区更大）
_LANG_SUBTAG_MAP = {
    'zh': 'zh_CN',
    'zh_tw': 'zh_TW', 'zh_hk': 'zh_TW', 'zh_mo': 'zh_TW', 'zh_hant': 'zh_TW',
    'en': 'en_US',
    'ja': 'ja_JP',
    'ko': 'ko_KR',
    'es': 'es_ES',
    'pt': 'pt_BR',
    'fr': 'fr_FR',
    'de': 'de_DE',
    'it': 'it_IT',
    'vi': 'vi_VN',
}


def _locale_subtag(raw):
    """'zh_TW.UTF-8' / 'zh-TW' → 'zh_tw'；取前两个子标签，全部小写"""
    raw = (raw or '').replace('-', '_')
    parts = [p.split('.')[0] for p in raw.split('_') if p]
    return '_'.join(p.lower() for p in parts[:2])


def detect_system_lang():
    """根据系统 locale 推断系统语言，返回 SUPPORTED_LANGS 之一；识别不出时默认 zh_CN"""
    candidates = []
    try:
        candidates.append(locale.getlocale()[0] or '')
    except Exception:
        pass
    # 兜底：环境变量 LC_ALL / LANG / LC_CTYPE
    candidates += [os.environ.get(k, '') for k in ('LC_ALL', 'LANG', 'LC_CTYPE')]

    for raw in candidates:
        code = _locale_subtag(raw)
        if code in ('', 'c', 'posix'):
            continue
        # 先精确匹配（zh_tw 等），再回退到主语言子标签（de、ja 等）
        if code in _LANG_SUBTAG_MAP:
            return _LANG_SUBTAG_MAP[code]
        primary = code.split('_')[0]
        if primary in _LANG_SUBTAG_MAP:
            return _LANG_SUBTAG_MAP[primary]

    # 再兜底：默认中文（面向国内用户为主）
    return 'zh_CN'


def init(config=None):
    """根据 config['language'] 初始化当前语言；config 为 None 时自动检测。"""
    global _current_lang, _initialized
    if config and isinstance(config, dict):
        raw = config.get('language', 'auto')
    else:
        raw = 'auto'

    if raw == 'auto':
        _current_lang = detect_system_lang()
    elif raw in SUPPORTED_LANGS:
        _current_lang = raw
    else:
        # 不认识的值，回退自动检测
        _current_lang = detect_system_lang()

    _initialized = True


def get_current_lang():
    """返回当前实际使用的语言代码（SUPPORTED_LANGS 之一）"""
    if not _initialized:
        init()
    return _current_lang


def set_language(lang):
    """运行时切换语言；lang 必须是 SUPPORTED_LANGS 之一"""
    global _current_lang, _initialized
    if lang in SUPPORTED_LANGS:
        _current_lang = lang
        _initialized = True
        return True
    return False


def tr(key, **kwargs):
    """翻译函数。

    Args:
        key: 翻译字典中的 key（字符串）
        **kwargs: 翻译模板中的占位符变量，如 {n} / {feed} 等

    Returns:
        str: 翻译后的字符串；找不到 key 时按 zh_CN → en_US 回退，再找不到返回 key 本身
    """
    if not _initialized:
        init()

    lang = _current_lang
    # 回退链：当前语言 → zh_CN → en_US
    text = TRANSLATIONS.get(lang, {}).get(key)
    if text is None:
        text = TRANSLATIONS.get('zh_CN', {}).get(key)
    if text is None:
        text = TRANSLATIONS.get('en_US', {}).get(key)

    if text is None:
        return key

    # 若含有占位符则格式化（参数类型不匹配时回退未格式化的原文，不崩）
    if kwargs and '{' in text:
        try:
            text = text.format(**kwargs)
        except Exception:
            pass
    return text
