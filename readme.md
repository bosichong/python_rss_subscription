# Python Private RSS subscription

> Version: 1.0.0

An RSS subscription reader (GUI) written in Python with the feedparser module.

**English** | [Deutsch](readme_de.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## Features

- Subscribe to multiple RSS feeds
- Concurrent fetching of articles for better efficiency
- Relative time display (e.g. "3 days ago", "2 hours ago")
- Supports multiple time formats (RFC 2822, ISO 8601, etc.)
- Graphical interface (GUI) with add/delete feeds and on-demand refresh
- Local cache of fetch results, cache duration configurable (1/2/3/5/10/24 hours)
- **Never fetches automatically**: when the cache expires it only prompts "Cache expired, click Refresh to update RSS" — the user must click Refresh to re-fetch
- Read state is saved locally and survives restarts
- A top toolbar centralizes configuration: article time range (last N days), worker count, request timeout, cache duration
- Changing the time range / cache duration only re-filters and re-renders locally, no network requests
- Fetching always keeps the last 7 days of articles (fetch window is separate from display days), so switching display days takes effect immediately
- Selecting an article in the list marks it as read (writes are debounced)
- Articles with unparseable dates are not silently hidden
- Toolbar "Unread only" switch; each feed in the left panel shows an unread count (e.g. `example.com (3)`)
- Failed feeds are highlighted red in the left panel, with the failure count summed in the status bar
- Failure records are persisted (error message / time / consecutive count) and visible after restart; the menu "Fetch Failures" shows details; records are cleared automatically once a feed recovers
- "Refresh Feed" in the left panel: refreshes only the selected feed without touching the others
- Menu "Clear Read Marks": clears the read set so all articles show as unread again
- Interface language switchable among 11 languages: Simplified/Traditional Chinese, English, Japanese, Korean, Spanish, Portuguese, French, German, Italian, and Vietnamese (toolbar dropdown; auto-detected from the system locale on first run, then saved in config.json)

## Internationalization (i18n)

Out of the box, the UI supports 11 languages, switchable from the toolbar dropdown. The language is auto-detected from your system locale on first run and saved in `config.json` (the `language` field).

| Language | Documentation |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) (this document) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| 한국어 (`ko_KR`) | [한국어](readme_ko.md) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

Missing translation keys fall back to Simplified Chinese, then English, so partial translations never crash the app. New translations are welcome — see Contributing below.

## Screenshot

![gui](gui.webp)

## Running locally

> The steps below can be handed directly to an AI agent: environment check → install dependencies → verify.

**Prerequisites**

- Python 3.8+ (check with `python3 --version`)
- pip available (check with `pip --version`)

**Installation steps**

```bash
# 1. Clone the repository
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. Install dependencies
pip install -r requirements.txt
```

**Agent verification checklist** (confirm each step passes before moving on):

- [ ] `python3 --version` outputs normally
- [ ] `pip install -r requirements.txt` reports no errors (installs feedparser, requests)
- [ ] `python3 -c "import feedparser, requests"` reports no errors
- [ ] Launching `python3 gui.py` opens the window normally (first run auto-creates `config.json` with the author's blog as a default feed)

**Common issues**:

- Slow pip: add `-i https://pypi.tuna.tsinghua.edu.cn/simple` (China mirror)
- Missing tkinter (Linux): `sudo apt install python3-tk`
- Remind the human after the first run: click the "Refresh" button to fetch articles, and add their own feeds via "＋ Add" in the left panel

### Starting the program

```bash
  python gui.py
```

Or just double-click a launcher script (auto-switches to the project directory, name and extension adapted per OS):

- Windows: double-click `rss-Windows.bat`
- macOS: double-click `rss-Mac.command`
- Linux: double-click `rss-Linux.sh` (already executable)

## Usage

1. The first run auto-creates `config.json` (default feeds include the author's blog https://www.suiyan.cc/feed.xml)
2. Afterwards add or remove your own RSS feeds via "＋ Add" in the left panel; config is auto-saved to `config.json` (a local file, not committed)
3. After the first launch, click the "Refresh" button to fetch articles

### GUI operations

- Top toolbar: refresh, last N days, workers, request timeout (seconds), cache duration (hours), search, language switch
- Menu bar: File (Refresh Articles / Show All Articles / Fetch Failures / Clear Read Marks / Quit), Help (About)
- On launch, cached articles are loaded automatically, showing the cache fetch time and expiry time
- Clicking a feed in the left panel shows only that feed's articles; click "Show All" to restore
- The feed list is sorted by each site's latest article time, most recent first
- "＋ Add" in the left panel batch-adds feeds (one per line, or separated by commas), "Delete" removes the selected feed, "Refresh Feed" refreshes only the selected feed
- Double-click an article to open it in the browser and mark it as read

## Project structure

```
.
├── gui.py            # GUI main program
├── rss_core.py       # Core RSS module
├── i18n.py           # Internationalization module (11 languages)
├── config.json       # Config file
├── requirements.txt  # Dependencies
├── rss-Windows.bat     # Windows launcher
├── rss-Mac.command     # macOS launcher
├── rss-Linux.sh       # Linux launcher
├── gui.webp          # Screenshot
├── rss.png           # App icon
├── zs.jpg            # Donation code (original image; also embedded as base64 in gui.py, not needed at runtime)
├── readme.md         # This document (English, default)
├── readme_zh.md      # Documentation in Simplified Chinese
├── readme_zh_TW.md   # Documentation in Traditional Chinese
├── readme_ja.md      # Documentation in Japanese
├── readme_ko.md      # Documentation in Korean
├── readme_es.md      # Documentation in Spanish
├── readme_pt.md      # Documentation in Portuguese
├── readme_fr.md      # Documentation in French
├── readme_de.md      # Documentation in German
├── readme_it.md      # Documentation in Italian
└── readme_vi.md      # Documentation in Vietnamese
```

## Dependencies

- feedparser >= 6.0.0
- requests >= 2.25.0

## Author

- Author: J.sky
- Blog: https://www.suiyan.cc

## Donation

If this project helps you, donations are welcome:

![Donation](zs.jpg)

## Contributing

Pull requests are welcome: bug fixes, UX improvements, and new features are all fine. New translations are welcome too — add a language block to i18n.py (missing keys fall back to Chinese). Feel free to open an Issue first to explain your idea.
