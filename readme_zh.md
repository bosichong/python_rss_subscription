
# Python Private RSS subscription

> 版本：1.0.0

Python 结合 feedparser 模块编写的 RSS 订阅阅读器（GUI）。

**简体中文**（本文件） | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [한국어](readme_ko.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [繁體中文](readme_zh_TW.md)

## 功能特性

- 支持多个 RSS 源订阅
- 并发获取文章，提高效率
- 显示相对时间（如"3天前"、"2小时前"）
- 支持多种时间格式（RFC 2822、ISO 8601 等）
- 图形界面（GUI），支持添加/删除 RSS 源、按需刷新
- 采集结果本地缓存，缓存时长可配置（1/2/3/5/10/24 小时）
- **任何时候都不自动采集**：缓存失效时只提示"缓存时间已过，请点击刷新按钮更新 RSS"，由用户主动点击刷新才重新采集
- 已读状态保存在本地，重启后仍然有效
- 顶部工具栏集中配置：文章时间范围（最近 N 天）、并发数、请求超时、缓存时长
- 切换时间范围/缓存时长只本地重新过滤渲染，不触发网络请求
- 采集固定保留最近 7 天的文章（采集窗口与显示天数分离），切换显示天数立即生效
- 单击文章预览即标记已读（写盘有防抖）
- 日期无法解析的文章不会被无声隐藏
- 工具栏"只看未读"开关；左栏每个源显示未读计数（如 `example.com (3)`）
- 采集失败的源在左栏标红，状态栏汇总失败数量
- 失败记录持久化保存（错误信息/时间/连续次数），重启后仍可见；菜单"采集失败记录"可查阅详情；源恢复成功后记录自动清除
- 左栏"刷新此源"：只刷新选中的一个源，不惊动其他源
- 菜单"清除已读标记"：清理已读集合，让所有文章重新显示为未读
- 界面语言支持 11 种语言：简/繁中文、英文、日文、韩文、西班牙文、葡萄牙文、法文、德文、意大利文、越南文（工具栏下拉框，首次启动按系统 locale 自动识别，选择保存在 config.json）

## 国际化（i18n）

界面开箱即用支持 11 种语言，可从工具栏下拉框切换。语言在首次启动时按系统 locale 自动识别，并保存在 `config.json`（`language` 字段）。

| 语言 | 文档 |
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
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md)（本文件） |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

翻译 key 缺失时按简体中文 → 英文回退，部分翻译也不会让程序崩。新翻译欢迎提交——见下方「贡献」。

## 截图

![gui](gui.webp)

## 在本地运行

> 以下步骤可直接交给 AI 智能体执行：环境检查 → 安装依赖 → 验证。

**前置条件**

- Python 3.8+（`python3 --version` 检查）
- pip 可用（`pip --version` 检查）

**安装步骤**

```bash
# 1. Clone 项目
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. 安装依赖
pip install -r requirements.txt
```

**智能体验证清单**（每步执行后确认通过再继续）：

- [ ] `python3 --version` 正常输出
- [ ] `pip install -r requirements.txt` 无报错（会安装 feedparser、requests）
- [ ] `python3 -c "import feedparser, requests"` 无报错
- [ ] 启动 `python3 gui.py` 窗口正常打开（首次运行自动创建 `config.json`，默认订阅源含作者博客）

**常见问题**：

- pip 安装慢：加 `-i https://pypi.tuna.tsinghua.edu.cn/simple`（国内镜像）
- 缺 tkinter（Linux）：`sudo apt install python3-tk`
- 首次运行后请提醒人类：点击“刷新”按钮采集文章，并在左栏“＋ 添加”订阅自己的源

### 启动程序

```bash
  python gui.py
```

或直接双击启动脚本（自动切到项目目录，名称与扩展名适配各系统）：

- Windows：双击 `rss-Windows.bat`
- macOS：双击 `rss-Mac.command`
- Linux：双击 `rss-Linux.sh`（已附带执行权限）

## 使用方法

1. 首次运行自动创建 `config.json`（默认订阅源含作者博客 https://www.suiyan.cc/feed.xml）
2. 之后可用左栏"＋ 添加"增删自己的 RSS 源，配置自动保存到 `config.json`（本地文件，不入库）
3. 首次启动后点击"刷新"按钮采集文章

### GUI 界面操作

- 顶部工具栏：刷新、最近 N 天、并发数、请求超时（秒）、缓存时长（小时）、搜索、语言切换
- 菜单栏：文件（刷新文章/显示全部文章/采集失败记录/清除已读标记/退出）、帮助（关于）
- 打开窗口时自动加载缓存文章，显示缓存采集时间与失效时间
- 点击左侧 RSS 源只显示该源的文章，点击"显示全部"恢复
- RSS 源列表按各站最新文章时间排序，最近的排在前面
- 左栏"＋ 添加"批量添加 RSS 源（每行一个，或用英文/中文逗号分隔），"删除"删除选中的源，"刷新此源"只刷新选中的源
- 双击文章在浏览器中打开，并标记为已读

## 项目结构

```
.
├── gui.py            # GUI 主程序
├── rss_core.py       # 核心 RSS 功能模块
├── i18n.py           # 国际化模块（11 种语言）
├── config.json       # 配置文件
├── requirements.txt  # 依赖列表
├── rss-Windows.bat     # Windows 启动脚本
├── rss-Mac.command     # macOS 启动脚本
├── rss-Linux.sh        # Linux 启动脚本
├── gui.webp          # 界面截图
├── rss.png           # 应用图标
├── zs.jpg            # 赞赏码（原图，同时以 base64 内嵌在 gui.py 中，运行不依赖此文件）
├── readme.md         # 说明文档（英文，默认）
├── readme_zh.md      # 说明文档（简体中文，本文件）
├── readme_zh_TW.md   # 说明文档（繁體中文）
├── readme_ja.md      # 说明文档（日文）
├── readme_ko.md      # 说明文档（韩文）
├── readme_es.md      # 说明文档（西班牙文）
├── readme_pt.md      # 说明文档（葡萄牙文）
├── readme_fr.md      # 说明文档（法文）
├── readme_de.md      # 说明文档（德文）
├── readme_it.md      # 说明文档（意大利文）
└── readme_vi.md      # 说明文档（越南文）
```

## 依赖

- feedparser >= 6.0.0
- requests >= 2.25.0

## 作者

- 作者：J.sky
- 博客：https://www.suiyan.cc

## 赞赏

如果这个项目对你有帮助，欢迎赞赏：

![赞赏](zs.jpg)

## 贡献

欢迎提交代码：修复问题、优化体验、增加功能都可以。欢迎提交新翻译：在 i18n.py 里加一个语言块即可（缺 key 自动回退中文）。提交前可以先提个 Issue 说明想法。
