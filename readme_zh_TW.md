# Python RSS 訂閱閱讀器

> 版本：1.0.0

以 feedparser 模組為基礎、以 GUI 呈現的 RSS 訂閱閱讀器。

**繁體中文**（本文件） | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md)

## 功能特性

- 支援訂閱多個 RSS 來源
- 並行擷取文章，提升效率
- 顯示相對時間（如「3天前」、「2小時前」）
- 支援多種時間格式（RFC 2822、ISO 8601 等）
- 圖形介面（GUI），可新增/刪除 RSS 來源、依需求重新整理
- 擷取結果本機快取，快取時長可設定（1/2/3/5/10/24 小時）
- **任何時候都不自動擷取**：快取失效時僅提示「快取時間已過，請點擊重新整理按鈕更新 RSS」，由使用者點擊重新整理才重新擷取
- 已讀狀態儲存在本機，重啟後仍然有效
- 頂部工具列集中設定：文章時間範圍（最近 N 天）、並行數、請求逾時、快取時長
- 切換時間範圍/快取時長只在本機重新篩選渲染，不觸發網路請求
- 擷取固定保留最近 7 天的文章（擷取視窗與顯示天數分離），切換顯示天數立即生效
- 在列表中選取文章即標記為已讀（寫入有防抖）
- 日期無法解析的文章不會被無聲隱藏
- 工具列「只看未讀」開關；左欄每個來源顯示未讀計數（如 `example.com (3)`）
- 擷取失敗的來源在左欄標紅，状态列彙總失敗數量
- 失敗記錄持久化儲存（錯誤訊息/時間/連續次數），重啟後仍可查看；選單「採集失敗記錄」可看明細；來源恢復成功後記錄自動清除
- 左欄「重新整理此來源」：只重新整理選中的來源，不驚動其他來源
- 選單「清除已讀標記」：清空已讀集合，讓所有文章重新顯示為未讀
- 介面語言支援 11 種：簡/繁中文、英文、日文、韓文、西班牙文、葡萄牙文、法文、德文、意大利文、越南文（工具列下拉式選單，首次啟動按系統 locale 自動辨識，選擇儲存在 config.json）

## 國際化（i18n）

介面開箱即用支援 11 種語言，可從工具列下拉式選單切換。語言在首次啟動時依系統 locale 自動辨識，並儲存於 `config.json`（`language` 欄位）。

| 語言 | 說明文件 |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| **繁體中文 (`zh_TW`)** | **繁體中文**（本文件） |

翻譯 key 缺失時依序回退到簡體中文、英文，部分翻譯也不會讓程式崩潰。歡迎提交新翻譯——見下方「貢獻」。

## 截圖

![gui](gui.webp)

## 本機運行

> 以下步驟可直接交給 AI 智慧體執行：環境檢查 → 安裝依賴 → 驗證。

**前置條件**

- Python 3.8+（`python3 --version` 檢查）
- pip 可用（`pip --version` 檢查）

**安裝步驟**

```bash
# 1. Clone 專案
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. 安裝依賴
pip install -r requirements.txt
```

**智慧體驗證清單**（每步執行後確認通過再繼續）：

- [ ] `python3 --version` 正常輸出
- [ ] `pip install -r requirements.txt` 無報錯（會安裝 feedparser、requests）
- [ ] `python3 -c "import feedparser, requests"` 無報錯
- [ ] 啟動 `python3 gui.py` 窗口正常開啟（首次運行自動建立 `config.json`，預設訂閱源含作者部落格）

**常見問題**：

- pip 安裝慢：加 `-i https://pypi.tuna.tsinghua.edu.cn/simple`（國內鏡像）
- 缺 tkinter（Linux）：`sudo apt install python3-tk`
- 首次運行後請提醒人類：點擊「重新整理」按鈕擷取文章，並在左欄「＋ 新增」訂閱自己的來源

### 啟動程式

```bash
  python gui.py
```

或直接雙擊啟動腳本（自動切到專案目錄，名稱與副檔名適配各系統）：

- Windows：雙擊 `rss-Windows.bat`
- macOS：雙擊 `rss-Mac.command`
- Linux：雙擊 `rss-Linux.sh`（已附帶執行權限）

## 使用方法

1. 首次運行自動建立 `config.json`（預訂閱源含作者部落格 https://www.suiyan.cc/feed.xml）
2. 之後可用左欄「＋ 新增」增刪自己的 RSS 來源，設定自動儲存到 `config.json`（本機文件，不入庫）
3. 首次啟動後點擊「重新整理」按鈕擷取文章

### GUI 介面操作

- 頂部工具列：重新整理、最近 N 天、並行數、請求逾時（秒）、快取時長（小時）、搜尋、語言切換
- 選單列：檔案（重新整理文章/顯示全部文章/採集失敗記錄/清除已讀標記/結束）、說明（關於）
- 開啟窗口時自動載入快取文章，顯示快取擷取時間與失效時間
- 點擊左側 RSS 來源只顯示該來源的文章，點擊「顯示全部」還原
- RSS 來源列表按各站最新文章時間排序，最新的排在前面
- 左欄「＋ 新增」批次新增 RSS 來源（每行一個，或用英文/中文逗號分隔），「刪除」刪除選中的來源，「重新整理此來源」只重新整理選中的來源
- 雙擊文章在瀏覽器中開啟，並標記為已讀

## 專案結構

```
.
├── gui.py            # GUI 主程式
├── rss_core.py       # 核心 RSS 功能模組
├── i18n.py           # 國際化模組（11 種語言）
├── config.json       # 設定檔
├── requirements.txt  # 依賴列表
├── rss-Windows.bat     # Windows 啟動腳本
├── rss-Mac.command     # macOS 啟動腳本
├── rss-Linux.sh       # Linux 啟動腳本
├── gui.webp          # 介面截圖
├── rss.png           # 應用圖示
├── zs.jpg            # 贊助碼（原圖，同時以 base64 內嵌在 gui.py 中，運行不依賴此文件）
├── readme.md         # 說明文件（英文，預設）
├── readme_zh.md      # 說明文件（簡體中文）
├── readme_zh_TW.md   # 說明文件（繁體中文，本文件）
├── readme_ja.md      # 說明文件（日文）
├── readme_ko.md      # 說明文件（韓文）
├── readme_es.md      # 說明文件（西班牙文）
├── readme_pt.md      # 說明文件（葡萄牙文）
├── readme_fr.md      # 說明文件（法文）
├── readme_de.md      # 說明文件（德文）
├── readme_it.md      # 說明文件（意大利文）
└── readme_vi.md      # 說明文件（越南文）
```

## 依賴

- feedparser >= 6.0.0
- requests >= 2.25.0

## 作者

- 作者：J.sky
- 部落格：https://www.suiyan.cc

## 贊助

如果這個專案對你有幫助，歡迎贊助：

![贊助](zs.jpg)

## 貢獻

歡迎提交代碼：修復問題、優化體驗、增加功能都可以。歡迎提交新翻譯：在 i18n.py 裡加一個語言塊即可（缺 key 自動回退中文）。提交前可以先提個 Issue 說明想法。
