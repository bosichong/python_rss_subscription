import feedparser
import requests
import json
import os
from datetime import datetime, timedelta
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from email.utils import parsedate_to_datetime
import re
import threading

# 国际化翻译
from i18n import tr, init as i18n_init


CACHE_FILE = '.rss_cache.json'
CACHE_TTL = 3600  # 采集缓存有效期（秒）
READ_FILE = '.rss_read.json'  # 已读文章链接
FAILURE_FILE = '.rss_failures.json'  # 采集失败记录（源 -> 错误详情）
COLLECTION_DAYS = 7  # 采集时间窗（固定保留 7 天，与显示天数无关）

APP_VERSION = '1.0.0'  # 本地版本号，与 GitHub Release tag 对齐
RELEASES_API = ('https://api.github.com/repos/'
                'bosichong/python_rss_subscription/releases/latest')

# 部分站点对 python-requests 默认 UA 返回 403/限流，统一用浏览器 UA
USER_AGENT = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 '
              '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
HEADERS = {'User-Agent': USER_AGENT}


def load_config():
    """加载配置文件"""
    config_path = 'config.json'
    default_config = {
        'rss_feeds': [
            'https://www.suiyan.cc/feed.xml',
        ],
        'days_limit': 7,
        'max_workers': 5,
        'request_timeout': 15,
        'cache_ttl_hours': 1,
        'language': 'auto',
    }
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            # 合并默认配置和用户配置（新字段对老配置也生效）
            final_config = default_config.copy()
            final_config.update(config)
            # 初始化国际化（让后续所有 tr() 都使用 config 里的语言）
            i18n_init(final_config)
            return final_config
        except Exception as e:
            # 初始化 i18n 失败时也先用系统语言，避免 tr() 崩
            i18n_init()
            print(tr("core.config_load_fail", e=str(e)))
            return default_config
    else:
        # 首次运行：创建 config.json（默认订阅源含作者博客），运行时数据文件按需生成
        i18n_init(default_config)
        save_config(default_config)
        print(tr("core.first_run"))
        return default_config


def save_config(config):
    """保存配置文件"""
    try:
        with open('config.json', 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(tr("core.save_config_fail", e=str(e)))
        return False


def get_cache_info(feeds, cache_ttl=CACHE_TTL):
    """读取缓存信息；无缓存文件或内容损坏时返回 None

    Returns:
        dict: articles、fetched_at、expires_at、valid（是否未过期）、
              matches（订阅源是否与当前配置一致；采集窗口固定 7 天，无需比较天数）
    """
    if not os.path.exists(CACHE_FILE):
        return None
    try:
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            cache = json.load(f)
        fetched_at = datetime.fromisoformat(cache['fetched_at'])
        expires_at = fetched_at + timedelta(seconds=cache_ttl)
        return {
            'articles': cache.get('articles', []),
            'fetched_at': fetched_at,
            'expires_at': expires_at,
            'valid': datetime.now() < expires_at,
            'matches': cache.get('feeds') == feeds  # 采集窗口固定 7 天，缓存有效性只看订阅源是否一致
        }
    except Exception:
        return None


def load_article_cache(feeds, cache_ttl=CACHE_TTL):
    """读取缓存；缓存未过期且订阅源未变化时返回文章列表，否则返回 None"""
    info = get_cache_info(feeds, cache_ttl)
    if info and info['valid'] and info['matches']:
        return info['articles']
    return None


def save_article_cache(articles, feeds):
    """保存采集结果到缓存文件（采集线程可能并发调用，需加锁）"""
    try:
        with _cache_lock:
            with open(CACHE_FILE, 'w', encoding='utf-8') as f:
                json.dump({
                    'fetched_at': datetime.now().isoformat(),
                    'feeds': feeds,
                    'days_limit': COLLECTION_DAYS,
                    'articles': articles
                }, f, ensure_ascii=False)
    except Exception as e:
        print(tr("core.save_cache_fail", e=str(e)))


def load_read_links():
    """加载已读文章链接集合"""
    if not os.path.exists(READ_FILE):
        return set()
    try:
        with open(READ_FILE, 'r', encoding='utf-8') as f:
            links = json.load(f)
        return set(links) if isinstance(links, list) else set()
    except Exception:
        return set()


def save_read_links(links):
    """保存已读文章链接集合"""
    try:
        with open(READ_FILE, 'w', encoding='utf-8') as f:
            json.dump(sorted(links), f, ensure_ascii=False)
    except Exception as e:
        print(tr("core.save_read_fail", e=str(e)))


def load_failures():
    """加载采集失败记录：{feed_url: {'error': 错误信息, 'last_failed': ISO时间, 'count': 连续失败次数}}"""
    if not os.path.exists(FAILURE_FILE):
        return {}
    try:
        with open(FAILURE_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


_failures_lock = threading.Lock()
_cache_lock = threading.Lock()  # 缓存写盘锁：单源刷新与全量刷新可能并发写同一文件


def save_failures(failures):
    """保存采集失败记录，按最近失败时间倒序（采集线程会并发调用，需加锁）"""
    try:
        with _failures_lock:
            ordered = dict(sorted(failures.items(),
                                  key=lambda kv: kv[1].get('last_failed', ''), reverse=True))
            with open(FAILURE_FILE, 'w', encoding='utf-8') as f:
                json.dump(ordered, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(tr("core.save_failures_fail", e=str(e)))


def check_for_update(timeout=5):
    """查询 GitHub 最新 Release。

    Returns:
        dict: 有新版本 {'version', 'body', 'url'}；
        None: 已是最新版本；
        'error': 网络失败（手动检查时如实反馈，不自动打扰）
    """
    try:
        resp = requests.get(RELEASES_API, timeout=timeout, headers=HEADERS)
        if resp.status_code == 404:
            return None  # 仓库尚无任何 Release，视为已是最新
        resp.raise_for_status()
        data = resp.json()
        tag = (data.get('tag_name') or '').lstrip('v')
        if not tag:
            return None
        latest = tuple(int(p) for p in tag.split('.') if p.isdigit())
        current = tuple(int(p) for p in APP_VERSION.split('.'))
        if latest <= current:
            return None
        return {'version': tag, 'body': data.get('body') or '',
                'url': data.get('html_url') or RELEASES_API}
    except Exception:
        return 'error'


def get_domain(url):
    """从 URL 中提取域名"""
    if not url.startswith(('http://', 'https://')):
        parsed = urlparse('http://' + url)
    else:
        parsed = urlparse(url)
    return parsed.netloc


def format_time(published_str):
    """格式化时间为相对时间
    
    Args:
        published_str (str): 时间字符串，支持多种格式
        
    Returns:
        str: 相对时间字符串（如"3天前"、"2小时前"）或日期
    """
    if not published_str:
        return ""
        
    published_time = None
    
    # 尝试多种解析方式
    try:
        published_time = parsedate_to_datetime(published_str)
    except:
        try:
            # 尝试使用 feedparser 的时间解析
            parsed = feedparser.parse(published_str)
            if parsed and isinstance(parsed, dict) and 'published_parsed' in parsed:
                published_time = datetime(*parsed['published_parsed'][:6])
        except:
            pass
    
    # 如果所有解析方式都失败，尝试直接解析 ISO 格式
    if published_time is None:
        try:
            # 处理 ISO 8601 格式 (如: 2026-01-09T00:11:26Z)
            if 'T' in published_str:
                match = re.match(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})', published_str)
                if match:
                    published_time = datetime.fromisoformat(match.group(1))
        except:
            pass
    
    # 如果成功解析时间，计算相对时间
    if published_time:
        try:
            # 如果有时区信息，使用时区；否则使用本地时间
            if hasattr(published_time, 'tzinfo') and published_time.tzinfo:
                now = datetime.now(published_time.tzinfo)
            else:
                now = datetime.now()
            
            delta = now - published_time
            
            total_seconds = int(delta.total_seconds())
            days = total_seconds // 86400
            hours = (total_seconds % 86400) // 3600
            minutes = (total_seconds % 3600) // 60
            
            if days > 0:
                if days >= 7:
                    weeks = days // 7
                    return tr("time.weeks_ago", n=weeks)
                return tr("time.days_ago", n=days)
            elif hours > 0:
                return tr("time.hours_ago", n=hours)
            elif minutes > 0:
                return tr("time.minutes_ago", n=minutes)
            else:
                return tr("time.just_now")
        except:
            pass
    
    # 如果所有方式都失败，尝试提取日期部分
    try:
        # 尝试提取 YYYY-MM-DD 格式的日期
        match = re.search(r'(\d{4}-\d{2}-\d{2})', published_str)
        if match:
            return match.group(1)
    except:
        pass
    
    # 最后返回原始字符串，但限制长度
    if len(published_str) > 20:
        return published_str[:20] + "..."
    return published_str


def published_timestamp(published_str):
    """把发布时间字符串转换为时间戳，解析失败时返回负无穷"""
    if not published_str:
        return float('-inf')
    
    try:
        return parsedate_to_datetime(published_str).timestamp()
    except Exception:
        pass
    
    # ISO 8601（Atom 常用）
    try:
        text = published_str.strip()
        if text.endswith('Z'):
            text = text[:-1] + '+00:00'
        return datetime.fromisoformat(text).timestamp()
    except Exception:
        return float('-inf')


class RSSFetcher:
    """RSS 文章获取器"""
    
    def __init__(self, config=None):
        """
        初始化 RSS 获取器
        
        Args:
            config: 配置字典，如果为None则从文件加载
        """
        if config is None:
            self.config = load_config()
        else:
            self.config = config
            
        self.rss_feeds = self.config.get('rss_feeds', [])
        self.max_workers = self.config.get('max_workers', 5)
        self.request_timeout = self.config.get('request_timeout', 15)
        # 缓存有效期（秒），配置里按小时填写
        self.cache_ttl = int(self.config.get('cache_ttl_hours', 1)) * 3600
        
        # 进度回调函数
        self.progress_callback = None
        # 每完成一个源就调用一次，参数 (new_articles_batch, total_collected, feed_url)
        # 用于 GUI 侧边采集边渲染；调用发生在 worker 线程内，GUI 必须自己切回主线程
        self.batch_callback = None
        
        # 最近一次采集是否直接使用了缓存
        self.used_cache = False
        # 最近一次采集中失败的源（供 GUI 标红展示）
        self.failed_feeds = []
        # 持久化的采集失败记录：{feed_url: {'error', 'last_failed', 'count'}}
        # 采集成功自动清除该源记录；跨会话保留，方便查阅
        self.failures = load_failures()
    
    def set_progress_callback(self, callback):
        """设置进度回调函数
        
        Args:
            callback: 回调函数，接收参数 (feed_url, status, progress)
                     status: 'processing', 'completed', 'error'
                     progress: 进度百分比 (0-100)
        """
        self.progress_callback = callback
    
    def set_batch_callback(self, callback):
        """设置批次回调函数——每完成一个源就调用一次，让 GUI 可以边采边显示。
        
        Args:
            callback: 回调函数，接收参数 (batch, total_collected, feed_url)
                     batch          —— 这个源采到的文章列表（可能为空）
                     total_collected —— 截至目前累计采集成功的文章数
                     feed_url       —— 刚完成的源地址
        """
        self.batch_callback = callback
    
    def _update_progress(self, feed_url, status, progress):
        """更新进度"""
        if self.progress_callback:
            self.progress_callback(feed_url, status, progress)
    
    def fetch_articles_from_feed(self, feed_url, cutoff):
        """从单个 RSS 源获取文章

        Args:
            feed_url: RSS 源 URL
            cutoff: 时间截止点

        Returns:
            list: 文章列表，采集失败或超时返回 None
        """
        self._update_progress(feed_url, 'processing', 0)

        # 连接超时（随配置缩短）和读取超时分开：
        # - 连接阶段对源站响应极快才能继续，避免卡死 DNS/握手里
        # - 读取阶段给服务端时间返回完整 feed
        connect_timeout = min(5, max(2, int(self.request_timeout)))
        read_timeout = max(5, int(self.request_timeout))
        hard_deadline = connect_timeout + read_timeout + 2

        result = {}

        def _work():
            result['articles'], result['error'] = self._request_and_parse(feed_url, cutoff, connect_timeout, read_timeout)

        worker = threading.Thread(target=_work, daemon=True)
        worker.start()
        # requests 的 timeout 是"两次读之间"的超时，慢速滴流可绕过它；
        # 用子线程 join 兜底，保证单个源最多占 hard_deadline 秒，不拖累整体进度
        worker.join(hard_deadline)
        if worker.is_alive():
            error = tr("core.timeout_error", n=hard_deadline)
            articles = None
        else:
            articles = result.get('articles')
            error = result.get('error', '')

        if articles is None:
            self._record_failure(feed_url, error)
            self._update_progress(feed_url, 'error', 0)
            return None

        # 该源恢复成功，清除失败记录
        self._clear_failure(feed_url)
        self._update_progress(feed_url, 'completed', 100)
        return articles

    def _record_failure(self, feed_url, error):
        """记录一次采集失败（落盘）；同时更新内存里的 failed_feeds 供 GUI 标红"""
        if not error:
            error = tr("core.unknown_error")
        record = self.failures.get(feed_url)
        if record:
            record['error'] = error
            record['last_failed'] = datetime.now().isoformat()
            record['count'] = record.get('count', 0) + 1
        else:
            self.failures[feed_url] = {
                'error': error,
                'last_failed': datetime.now().isoformat(),
                'count': 1,
            }
            if feed_url not in self.failed_feeds:
                self.failed_feeds.append(feed_url)
        save_failures(self.failures)

    def _clear_failure(self, feed_url):
        """采集成功后清除该源的失败记录（落盘）"""
        if feed_url in self.failures:
            del self.failures[feed_url]
            save_failures(self.failures)
        self.failed_feeds = [f for f in self.failed_feeds if f != feed_url]

    def _request_and_parse(self, feed_url, cutoff, connect_timeout, read_timeout):
        """实际发请求并解析 feed（在子线程里执行）

        Returns:
            (articles, error)：成功时 error 为空字符串；失败时 articles 为 None、error 为错误信息
        """
        articles = []
        try:
            response = requests.get(feed_url, timeout=(connect_timeout, read_timeout), headers=HEADERS)
            response.raise_for_status()
            feed = feedparser.parse(response.content)
            
            if 'entries' in feed:
                for entry in feed.entries:
                    # 优先使用 published_parsed，其次使用 updated_parsed
                    published_time = None
                    if hasattr(entry, 'published_parsed') and entry.published_parsed:
                        published_time = datetime(*entry.published_parsed[:6])
                    elif hasattr(entry, 'updated_parsed') and entry.updated_parsed:
                        published_time = datetime(*entry.updated_parsed[:6])
                    
                    if published_time and published_time >= cutoff:
                        # 优先 content -> summary -> description，取最长的
                        summary = entry.get('summary', '') or ''
                        description = entry.get('description', '') or ''
                        content = ''
                        if hasattr(entry, 'content') and entry.content:
                            # content 是列表，取最长的 value
                            parts = [c.get('value', '') for c in entry.content if isinstance(c, dict)]
                            if parts:
                                content = max(parts, key=len)
                        best_body = max([summary, description, content], key=len)
                        if not best_body:
                            best_body = summary or description or content

                        published = entry.get('published', entry.get('updated', ''))
                        article = {
                            'title': entry.get('title', ''),
                            'link': entry.get('link', ''),
                            'published': published,
                            'source': get_domain(feed_url),
                            'summary': summary,          # feedparser 的 summary 字段（通常是摘要）
                            'description': description,  # description 字段
                            'content': content,          # content:encoded / Atom content，可能是正文
                            'body': best_body,           # 挑选出的最长字段，作为正文预览
                            'ts': published_timestamp(published),  # 预解析时间戳，后续排序/过滤/渲染直接复用
                        }
                        articles.append(article)
            
        except requests.RequestException as e:
            return None, tr("core.network_error", e=str(e)[:120])
        except Exception as e:
            return None, tr("core.parse_error", e=str(e)[:120])

        return articles, ''
    
    def fetch_single_feed(self, feed_url):
        """只采集一个源（单源刷新用）

        Returns:
            list: 文章列表；失败返回 None 并把该源记入 failed_feeds（成功则移出）
        """
        cutoff = datetime.now() - timedelta(days=COLLECTION_DAYS)
        articles = self.fetch_articles_from_feed(feed_url, cutoff)
        return articles

    def fetch_all_articles(self, force=False):
        """从所有 RSS 源获取文章

        Args:
            force: True 时跳过缓存强制重新采集（用户主动点刷新时使用）；
                   False 时一小时内复用缓存，避免重复采集

        Returns:
            list: 所有文章列表
        """
        if not force:
            cached_articles = load_article_cache(self.rss_feeds, self.cache_ttl)
            if cached_articles is not None:
                self.used_cache = True
                print(tr("core.cache_hit"))
                # 缓存命中也触发一次 batch_callback，让 GUI 复用增量刷新路径
                if self.batch_callback:
                    try:
                        self.batch_callback(cached_articles, len(cached_articles), '__cache__')
                        self.batch_callback([], len(cached_articles), '__all_done__')
                    except Exception as e:
                        print(tr("core.batch_callback_cache_fail", e=str(e)))
                return cached_articles
        
        self.used_cache = False
        self.failed_feeds = []
        articles = []
        # 采集窗口固定 7 天：无论显示几天，缓存里都保留 7 天的文章
        cutoff = datetime.now() - timedelta(days=COLLECTION_DAYS)
        
        total_feeds = len(self.rss_feeds)
        completed_feeds = 0
        successful_feeds = 0
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_feed = {
                executor.submit(self.fetch_articles_from_feed, feed_url, cutoff): feed_url
                for feed_url in self.rss_feeds
            }

            for future in as_completed(future_to_feed):
                feed_url = future_to_feed[future]
                completed_feeds += 1
                try:
                    feed_articles = future.result()
                except Exception as e:
                    print(tr("core.process_feed_fail", feed=feed_url, e=str(e)))
                    feed_articles = None

                if feed_articles is not None:
                    articles.extend(feed_articles)
                    successful_feeds += 1

                    # 边采边回调：把这个源的文章+累计数量推给 GUI，让它在主线程里排序并刷新
                    if self.batch_callback:
                        try:
                            self.batch_callback(feed_articles, len(articles), feed_url)
                        except Exception as e:
                            print(tr("core.batch_callback_fail", e=str(e)))

                progress = (completed_feeds / total_feeds) * 100
                self._update_progress(feed_url,
                                      'completed' if feed_articles is not None else 'error',
                                      progress)

        # 最后一次回调——给 GUI 机会做最终排序/刷新（缓存也在这之后写）
        if self.batch_callback:
            try:
                self.batch_callback([], len(articles), '__all_done__')
            except Exception as e:
                print(tr("core.batch_callback_fail", e=str(e)))

        # 按发布时间降序排序（最新的在前）；文章入库时已预解析时间戳
        articles.sort(key=lambda a: a.get('ts', float('-inf')), reverse=True)
        
        # 至少有一个源采集成功才写缓存，避免全部失败时一小时内无法重试
        if successful_feeds > 0:
            save_article_cache(articles, self.rss_feeds)
        
        return articles