import os
import json
import re
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime

TW_TZ = timezone(timedelta(hours=8))
HOLODEX_KEY = os.environ.get("HOLODEX_API_KEY", "").strip()

TALENTS = [
    {
        "id": "subaru",
        "name": "大空昴 (Oozora Subaru)",
        "group": "hololive 二期生",
        "color": "#facc15",
        "subs": "182 萬人訂閱",
        "channelId": "UCvzGlP9oQwU--Y0r9id_jnA",
        "keywords": ["昴", "大空", "スバル", "Subaru", "鴨子", "486"],
        "shopSlug": "oozorasubaru",
        "newsQuery": "大空スバル hololive",
        "bio": "元氣滿滿的運動社團經理，招牌企劃《大空警察》與週末晨間雜談《おはすば》。",
        "hoursThisMonth": 68.5
    },
    {
        "id": "raden",
        "name": "儒烏風亭螺鈿 (Juufuutei Raden)",
        "group": "hololive DEV_IS / ReGLOSS",
        "color": "#34d399",
        "subs": "115 萬人訂閱",
        "channelId": "UCdXAk5MpyLD8594lm_OvtGQ",
        "keywords": ["螺鈿", "儒烏風亭", "らでん", "Raden"],
        "shopSlug": "juufuuteiraden",
        "newsQuery": "儒烏風亭らでん hololive",
        "bio": "熱愛落語、美術館巡禮與傳統文化的藝文系 VTuber，近期舉辦《誰最懂螺鈿？》與東京國立博物館合作展。",
        "hoursThisMonth": 74.0
    },
    {
        "id": "sopia",
        "name": "宙科そぴあ (Sorashina Sopia)",
        "group": "hololive / アソビ★まわり隊！",
        "color": "#a78bfa",
        "subs": "35.9 萬人訂閱",
        "channelId": "UCROQtXcp2loQEmvpe5rhJzQ",
        "keywords": ["宙科", "そぴあ", "Sopia", "ソピア"],
        "shopSlug": "sorashinasopia",
        "newsQuery": "宙科そぴあ hololive",
        "bio": "物理博士、自稱天才的太空人！熱衷科學雜談與《hololive Dreams》主線攻略。",
        "hoursThisMonth": 81.5
    }
]

PINNED_EVENTS = []

def fetch_json(url, headers=None):
    hdrs = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

def fetch_xml(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return ET.fromstring(resp.read())


def fetch_url(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (HoloPulse/5.7)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")

def strip_tags(text):
    return re.sub(r"<[^>]+>", "", text or "").replace("\n", " ").strip()

def fmt_tw_time(iso_str):
    if not iso_str:
        return ""
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.astimezone(TW_TZ).strftime("%Y-%m-%d %H:%M")
    except Exception:
        return iso_str[:16].replace("T", " ")

def fmt_rfc2822_hk(date_str):
    if not date_str:
        return ""
    try:
        dt = parsedate_to_datetime(date_str)
        return dt.astimezone(TW_TZ).strftime("%Y-%m-%d %H:%M (HKT)")
    except Exception:
        return date_str[:16]



def normalize_title(title):
    t = re.sub(r"\s[-–—|｜]\s[^-–—|｜]+$", "", (title or "").strip())
    t = re.sub(r"[\s\W_]+", "", t).lower()
    return t[:22]

def is_all_member_major_event(text):
    t = (text or "").lower()
    major_kws = ["grand reception", "super expo", "hololive expo", "fes", "全員", "全体", "63名", "63位", "9周年", "9週年", "10周年", "10週年", "regloss", "dev_is", "ホロドリ", "hololive dreams", "東京駅一番街"]
    return any(k in t for k in major_kws)

def detect_talent_from_text(text):
    t = text or ""
    if any(k in t for k in ["大空スバル", "大空昴", "スバル"]):
        return "subaru"
    if any(k in t for k in ["儒烏風亭らでん", "儒烏風亭螺鈿", "らでん", "螺鈿"]):
        return "raden"
    if any(k in t for k in ["宙科そぴあ", "そぴあ", "Sopia"]):
        return "sopia"
    return "all"



def is_ended_event(title, desc="", date_str=""):
    text = f"{title} {desc}"
    # 1. 排除事後速報／回顧報導／已結束公告
    ended_kws = [
        "速報レポート", "公式レポート", "開催レポート", "ライブレポート", "イベントレポート",
        "アフターレポート", "終了いたしました", "終了しました", "閉幕しました", "大盛況のうちに",
        "盛況のうちに", "開催いたしました", "振り返りレポート"
    ]
    if any(k in text for k in ended_kws):
        return True
    # 2. 偵測標題或日期字串中所有完整年月日 (YYYY年M月D日 / YYYY.M.D / YYYY/M/D / YYYY-M-D)
    # 若偵測到明確的活動日期，且其中最晚的一天已經早於今天 (HKT)，視為已結束活動
    today_str = datetime.now(TW_TZ).strftime("%Y-%m-%d")
    scan_str = f"{title} {date_str}"
    dates = re.findall(r'(20\d{2})[年./-](\d{1,2})[月./-](\d{1,2})', scan_str)
    if dates:
        parsed = [f"{y}-{int(m):02d}-{int(d):02d}" for y, m, d in dates if 1 <= int(m) <= 12 and 1 <= int(d) <= 31]
        if parsed and max(parsed) < today_str:
            # 排除純發布日期 (例如 "2026-12-20 12:00 (HKT)")：只有當該日期出現在標題或含區間符號(~ / ～ / 開催)時才判定為活動結束日
            if any(re.search(r'20\d{2}[年./-]\d{1,2}[月./-]\d{1,2}', title) for _ in [1]) or any(s in date_str for s in ["~", "～", "まで"]):
                return True
    return False

def is_noise_news(title, expected_tid):
    low = (title or "").lower()
    # 排除烤肉轉載站或非新聞雜訊
    if any(b in low for b in ["howl.link", "切り抜きまとめ"]) or is_ended_event(title):
        return True
    # 確保標題真的與該位推角或全員大型活動相關，排除無關成員報導
    detected = detect_talent_from_text(title)
    if detected != expected_tid and not is_all_member_major_event(title):
        return True
    return False

def is_free_chat(title, status):
    if status != "upcoming":
        return False
    low = (title or "").lower()
    return any(kw in low for kw in ["フリーチャット", "free chat", "freechat", "お知らせ掲示板", "掲示板", "自由聊天", "常駐", "今週のスケジュール", "お便り応募フォーム", "応募フォーム", "schedule"])

def fmt_duration(sec, status):
    if status == "live":
        return "直播中"
    if status == "upcoming":
        return "已排定 (24H內)"
    if not sec or sec <= 0:
        return "存檔"
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h > 0 else f"{m:02d}:{s:02d}"

def main():
    streams = []
    seen_streams = set()
    clips = []
    seen_clips = set()
    events_goods = list(PINNED_EVENTS)
    seen_eg = {e["url"] for e in events_goods}
    seen_titles = set()

    ok_count = 0
    fail_count = 0

    if not HOLODEX_KEY:
        print("[ERROR] HOLODEX_API_KEY is missing! Please set it in GitHub Secrets.")

    holo_headers = {"X-APIKEY": HOLODEX_KEY} if HOLODEX_KEY else {}

    # 1. Fetch Streams (live / upcoming / past) via Holodex API
    for t in TALENTS:
        try:
            url = f"https://holodex.net/api/v2/channels/{t['channelId']}/videos?status=live,upcoming,past&limit=10&include=clips,live_info"
            data = fetch_json(url, holo_headers)
            ok_count += 1
            for v in data:
                vid = v.get("id")
                if not vid or vid in seen_streams:
                    continue
                seen_streams.add(vid)
                raw_status = v.get("status", "past")
                status = "live" if raw_status == "live" else ("upcoming" if raw_status == "upcoming" else "archived")
                title_str = v.get("title", "未命名直播")
                if is_free_chat(title_str, status):
                    continue
                if status == "upcoming":
                    raw_time = v.get("start_scheduled") or v.get("available_at") or v.get("published_at")
                else:
                    raw_time = v.get("start_actual") or v.get("start_scheduled") or v.get("available_at") or v.get("published_at")
                time_str = fmt_tw_time(raw_time)
                streams.append({
                    "id": f"yt_{vid}",
                    "talentId": t["id"],
                    "title": v.get("title", "未命名直播"),
                    "status": status,
                    "time": time_str,
                    "duration": fmt_duration(v.get("duration"), status),
                    "topic": v.get("topic_id") or "",
                    "url": f"https://www.youtube.com/watch?v={vid}"
                })

                # Also collect clips directly linked to this stream (同元配信)
                for cl in (v.get("clips") or []):
                    cid = cl.get("id")
                    if not cid or cid in seen_clips:
                        continue
                    cl_lang = cl.get("lang", "")
                    if cl_lang not in ("zh", "ja", "zh-TW", "zh-HK", ""):
                        continue
                    seen_clips.add(cid)
                    dur = cl.get("duration") or 0
                    clips.append({
                        "id": f"cl_{cid}",
                        "talentId": t["id"],
                        "sourceStreamId": f"yt_{vid}",
                        "lang": "繁中精華" if cl_lang.startswith("zh") else "日文精華",
                        "title": cl.get("title", ""),
                        "clipper": (cl.get("channel") or {}).get("name", "精華頻道"),
                        "duration": fmt_duration(dur, "archived"),
                        "time": fmt_tw_time(cl.get("published_at") or cl.get("available_at")),
                        "isShort": 0 < dur <= 61,
                        "url": f"https://www.youtube.com/watch?v={cid}"
                    })
        except Exception as e:
            fail_count += 1
            print(f"[WARN] Holodex videos failed for {t['id']}: {e}")

        # 2. Fetch latest Clips (zh & ja) via Holodex API
        try:
            clip_url = f"https://holodex.net/api/v2/channels/{t['channelId']}/clips?lang=zh,ja&limit=15"
            cdata = fetch_json(clip_url, holo_headers)
            ok_count += 1
            for cl in cdata:
                cid = cl.get("id")
                if not cid or cid in seen_clips:
                    continue
                seen_clips.add(cid)
                cl_lang = cl.get("lang", "zh")
                dur = cl.get("duration") or 0
                clips.append({
                    "id": f"cl_{cid}",
                    "talentId": t["id"],
                    "sourceStreamId": "",
                    "lang": "繁中精華" if cl_lang.startswith("zh") else "日文精華",
                    "title": cl.get("title", ""),
                    "clipper": (cl.get("channel") or {}).get("name", "精華頻道"),
                    "duration": fmt_duration(dur, "archived"),
                    "time": fmt_tw_time(cl.get("published_at") or cl.get("available_at")),
                    "isShort": 0 < dur <= 61,
                    "url": f"https://www.youtube.com/watch?v={cid}"
                })
        except Exception as e:
            fail_count += 1
            print(f"[WARN] Holodex clips failed for {t['id']}: {e}")

    # 3. Fetch Official Shop .atom & Google News RSS
    ns_atom = {"a": "http://www.w3.org/2005/Atom"}
    for t in TALENTS:
        if t.get("shopSlug"):
            try:
                shop_url = f"https://shop.hololivepro.com/collections/{t['shopSlug']}/products.json?limit=50"
                shop_data = fetch_json(shop_url)
                for p in shop_data.get("products", []):
                    variants = p.get("variants", [])
                    # 只保留至少有一個規格仍可購買 (available == True) 的商品，自動過濾已截止或售完品項
                    avail_vars = [v for v in variants if v.get("available")]
                    if not avail_vars:
                        continue
                    prices = []
                    for av in avail_vars:
                        try:
                            prices.append(int(float(av.get("price", 0))))
                        except Exception:
                            pass
                    min_price = min(prices) if prices else 0
                    title = (p.get("title") or "").strip()
                    handle = (p.get("handle") or "").strip()
                    if not title or not handle:
                        continue
                    url = f"https://shop.hololivepro.com/products/{handle}"
                    pub = (p.get("published_at") or p.get("updated_at") or "")[:10]
                    imgs = p.get("images") or []
                    img_url = imgs[0].get("src", "") if imgs else ""
                    summary = strip_tags(p.get("body_html") or "")[:90]
                    norm_t = normalize_title(title)
                    if url not in seen_eg and norm_t not in seen_titles:
                        seen_eg.add(url)
                        seen_titles.add(norm_t)
                        events_goods.append({
                            "id": f"shop_{abs(hash(url)) % 10**8}",
                            "talentId": t["id"],
                            "type": "goods",
                            "category": "🛍️ 官方商店販售中",
                            "date": f"{pub} 上架（販售中）",
                            "title": title,
                            "desc": (summary + "...") if summary else "hololive 官方商店目前仍可購買之商品。",
                            "goodsSummary": f"官方商店現正販售中：{title}",
                            "priceJpy": min_price,
                            "image": img_url,
                            "url": url
                        })
                ok_count += 1
            except Exception as e:
                print(f"[WARN] Shop JSON failed for {t['id']}: {e}")
                fail_count += 1
                print(f"[WARN] Shop {t['shopSlug']} failed: {e}")

        if t.get("newsQuery"):
            try:
                q = urllib.parse.quote(t["newsQuery"])
                root = fetch_xml(f"https://news.google.com/rss/search?q={q}&hl=zh-TW&gl=TW&ceid=TW:zh-Hant")
                ok_count += 1
                for item in root.findall("./channel/item")[:25]:
                    title = item.findtext("title", "")
                    url = item.findtext("link", "")
                    pub = fmt_rfc2822_hk(item.findtext("pubDate", "") or "")
                    if pub and len(pub) >= 10 and pub[:10] < (datetime.now(TW_TZ) - timedelta(days=45)).strftime("%Y-%m-%d"):
                        continue
                    norm_t = normalize_title(title)
                    if url and url not in seen_eg and norm_t not in seen_titles:
                        seen_eg.add(url)
                        seen_titles.add(norm_t)
                        events_goods.append({
                            "id": f"news_{abs(hash(url)) % 10**8}",
                            "talentId": t["id"],
                            "type": "news",
                            "category": "📰 最新活動快訊",
                            "date": pub,
                            "title": title,
                            "desc": "透過 Google News 雲端自動彙整之最新聯名、展覽或媒體報導。",
                            "goodsSummary": "",
                            "url": url
                        })
            except Exception as e:
                fail_count += 1
                print(f"[WARN] News {t['id']} failed: {e}")

    # Sort: live first, then upcoming, then archived by time descending
    status_rank = {"live": 0, "upcoming": 1, "archived": 2}
    streams.sort(key=lambda x: (status_rank.get(x.get("status"), 2), x.get("time", "")), reverse=False)
    # Keep live & upcoming at top, sort archived newest first
    live_up = [s for s in streams if s["status"] in ("live", "upcoming")]
    archived = sorted([s for s in streams if s["status"] == "archived"], key=lambda x: x.get("time", ""), reverse=True)
    streams = live_up + archived

    clips.sort(key=lambda x: x.get("time", ""), reverse=True)


    # 5. Google News 日文版 (每位成員各抓最新 3 筆)
    for t in TALENTS:
        try:
            q = urllib.parse.quote(f"{t['newsQuery']} ホロライブ")
            gnews_jp_url = f"https://news.google.com/rss/search?q={q}&hl=ja&gl=JP&ceid=JP:ja"
            xml_text = fetch_url(gnews_jp_url)
            root = ET.fromstring(xml_text)
            for item in root.findall(".//item")[:25]:
                title = (item.findtext("title", "") or "").strip()
                if is_noise_news(title, t["id"]):
                    continue
                url = (item.findtext("link", "") or "").strip()
                pub = fmt_rfc2822_hk(item.findtext("pubDate", "") or "")
                if pub and len(pub) >= 10 and pub[:10] < (datetime.now(TW_TZ) - timedelta(days=45)).strftime("%Y-%m-%d"):
                    continue
                norm_t = normalize_title(title)
                if url and url not in seen_eg and norm_t not in seen_titles:
                    seen_eg.add(url)
                    seen_titles.add(norm_t)
                    events_goods.append({
                        "id": f"jpnews_{abs(hash(url)) % 10**8}",
                        "talentId": t["id"],
                        "type": "news",
                        "category": "🇯🇵 日文媒體快訊",
                        "date": pub,
                        "title": title,
                        "desc": "Google News 日本版自動同步之最新聯名與活動報導。",
                        "goodsSummary": "",
                        "url": url
                    })
            ok_count += 1
        except Exception as e:
            print(f"[WARN] Google News JP failed for {t['id']}: {e}")
            fail_count += 1

    # 6. PR TIMES 官方新聞稿 (全量抓取近 90 天內所有正式合作、大型活動與線下商店新聞稿，上限 25 筆)
    try:
        pr_items = []
        cutoff_str = (datetime.now(TW_TZ) - timedelta(days=90)).strftime("%Y-%m-%d")
        collab_kws = ["コラボ", "イベント", "ストア", "ショップ", "展示", "ライブ", "発売", "販売", "グッズ", "ポップアップ", "フェア", "キャンペーン", "限定", "開催", "カフェ", "ポップアップ"]
        try:
            pr_xml = fetch_url("https://prtimes.jp/companyrdf.php?company_id=30268", timeout=15)
            pr_root = ET.fromstring(pr_xml)
            ns_rdf = {"r": "http://purl.org/rss/1.0/", "dc": "http://purl.org/dc/elements/1.1/"}
            for item in pr_root.findall(".//r:item", ns_rdf):
                title = (item.findtext("r:title", "", ns_rdf) or "").strip()
                url = (item.findtext("r:link", "", ns_rdf) or "").strip()
                pub = fmt_tw_time(item.findtext("dc:date", "", ns_rdf) or "")
                if title and url and (not pub or pub[:10] >= cutoff_str):
                    if any(kw in title for kw in collab_kws) or detect_talent_from_text(title) != "all":
                        pr_items.append((title, url, pub))
                if len(pr_items) >= 40:
                    break
        except Exception:
            q_pr = urllib.parse.quote("site:prtimes.jp カバー ホロライブ")
            pr_xml = fetch_url(f"https://news.google.com/rss/search?q={q_pr}&hl=ja&gl=JP&ceid=JP:ja")
            pr_root = ET.fromstring(pr_xml)
            for item in pr_root.findall(".//item")[:20]:
                title = (item.findtext("title", "") or "").strip()
                if is_noise_news(title, t["id"]):
                    continue
                url = (item.findtext("link", "") or "").strip()
                pub = fmt_rfc2822_hk(item.findtext("pubDate", "") or "")
                if pub and len(pub) >= 10 and pub[:10] < (datetime.now(TW_TZ) - timedelta(days=45)).strftime("%Y-%m-%d"):
                    continue
                if title and url:
                    pr_items.append((title, url, pub))

        for title, url, pub in pr_items:
            if is_ended_event(title, "", pub):
                continue
            tid = detect_talent_from_text(title)
            if tid == "all" and not is_all_member_major_event(title):
                continue
            norm_t = normalize_title(title)
            if url not in seen_eg and norm_t not in seen_titles:
                seen_eg.add(url)
                seen_titles.add(norm_t)
                events_goods.append({
                    "id": f"pr_{abs(hash(url)) % 10**8}",
                    "talentId": detect_talent_from_text(title),
                    "type": "event",
                    "category": "🏢 PR TIMES 官方合作",
                    "date": pub,
                    "title": title,
                    "desc": "COVER 株式會社（hololive）近 90 天內發布之正式合作、線下商店或大型活動新聞稿。",
                    "goodsSummary": "",
                    "url": url
                })
        ok_count += 1
    except Exception as e:
        print(f"[WARN] PR TIMES failed: {e}")
        fail_count += 1

    # 7. hololive 官方網站「所有進行中／即將舉辦」活動全量抓取 (翻頁掃描 /events/ 第 1~3 頁，含 RSS 備援)
    try:
        off_items = []
        seen_off_urls = set()
        try:
            for page_num in range(1, 6):
                page_url = "https://hololive.hololivepro.com/events/" if page_num == 1 else f"https://hololive.hololivepro.com/events/page/{page_num}/"
                try:
                    page_html = fetch_url(page_url, timeout=15)
                except Exception:
                    break
                # 萃取官網活動卡片 (<a href="https://hololive.hololivepro.com/events/..."> ... </a>)
                blocks = re.findall(r'<a[^>]+href="(https://hololive\.hololivepro\.com/events/[^"/]+/?)"[^>]*>(.*?)</a>', page_html, flags=re.S)
                found_on_page = 0
                for ev_url, inner in blocks:
                    if ev_url in seen_off_urls or "/events/page/" in ev_url:
                        continue
                    img_m = re.search(r'<img[^>]+src="([^"]+)"', inner)
                    img_url = img_m.group(1) if img_m else ""
                    txt = strip_tags(inner)
                    if not txt or len(txt) < 4:
                        continue
                    seen_off_urls.add(ev_url)
                    found_on_page += 1
                    # 嘗試擷取日期字串 (例如 2026.12.30 或 2027年3月14日)
                    date_m = re.search(r'(20\d{2}[./年]\d{1,2}[./月]\d{1,2}日?(?:\s*[~～\-]\s*(?:20\d{2}[./年])?\d{1,2}[./月]\d{1,2}日?)?)', txt)
                    date_str = date_m.group(1) if date_m else "官網進行中／即將舉辦"
                    clean_title = txt.replace(date_str, "").strip(" ・|/\n\t")
                    if not clean_title:
                        clean_title = txt
                    off_items.append((clean_title[:120], ev_url, date_str, "hololive 官方網站目前進行中／即將舉辦之大型活動或線下商店。", img_url))
                if found_on_page == 0:
                    break
        except Exception:
            pass

        # 若官網 HTML 結構變動導致未抓到，自動退回 /events/feed/ 全量 RSS
        if not off_items:
            off_xml = fetch_url("https://hololive.hololivepro.com/events/feed/", timeout=15)
            off_root = ET.fromstring(off_xml)
            for item in off_root.findall(".//item"):
                title = (item.findtext("title", "") or "").strip()
                url = (item.findtext("link", "") or "").strip()
                pub = fmt_rfc2822_hk(item.findtext("pubDate", "") or "")
                if pub and len(pub) >= 10 and pub[:10] < (datetime.now(TW_TZ) - timedelta(days=45)).strftime("%Y-%m-%d"):
                    continue
                desc = strip_tags(item.findtext("description", "") or "")[:90]
                if title and url:
                    off_items.append((title, url, pub, desc, ""))

        for title, url, pub, desc, img_url in off_items:
            if is_ended_event(title, desc, pub):
                continue
            tid = detect_talent_from_text(title + " " + desc)
            if tid == "all" and not is_all_member_major_event(title + " " + desc):
                continue
            norm_t = normalize_title(title)
            if url not in seen_eg and norm_t not in seen_titles:
                seen_eg.add(url)
                seen_titles.add(norm_t)
                events_goods.append({
                    "id": f"official_{abs(hash(url)) % 10**8}",
                    "talentId": detect_talent_from_text(title),
                    "type": "event",
                    "category": "📢 hololive 官網進行中活動",
                    "date": pub,
                    "title": title,
                    "desc": (desc + "...") if desc and not desc.endswith("。") else (desc or "hololive 官方網站進行中／即將舉辦之活動。"),
                    "goodsSummary": "",
                    "image": img_url,
                    "url": url
                })
        ok_count += 1
    except Exception as e:
        print(f"[WARN] Official hololive events failed: {e}")
        fail_count += 1


    # 8. 日本聯名專門情報源 (Collabo Cafe + JR 東海「推し旅」+ hololive 特設站，近 90 天內，僅收錄推角相關或全員大型企劃)
    collab_queries = [
        ("site:collabo-cafe.com ホロライブ", "☕ Collabo Cafe 聯名快訊"),
        ("site:recommend.jr-central.co.jp (ホロライブ OR ホロドリ)", "🚄 JR東海 推し旅聯名"),
        ("site:hololive.hololivepro.com/special ホロライブ", "✨ hololive 官方特設企劃"),
    ]
    cutoff_90 = (datetime.now(TW_TZ) - timedelta(days=90)).strftime("%Y-%m-%d")
    for raw_q, cat_label in collab_queries:
        try:
            q_enc = urllib.parse.quote(raw_q)
            c_url = f"https://news.google.com/rss/search?q={q_enc}&hl=ja&gl=JP&ceid=JP:ja"
            c_xml = fetch_url(c_url, timeout=15)
            c_root = ET.fromstring(c_xml)
            for item in c_root.findall(".//item")[:20]:
                title = (item.findtext("title", "") or "").strip()
                url = (item.findtext("link", "") or "").strip()
                pub = fmt_rfc2822_hk(item.findtext("pubDate", "") or "")
                if pub and len(pub) >= 10 and pub[:10] < cutoff_90:
                    continue
                if is_ended_event(title, "", pub):
                    continue
                tid = detect_talent_from_text(title)
                if tid == "all" and not is_all_member_major_event(title):
                    continue
                norm_t = normalize_title(title)
                if url and url not in seen_eg and norm_t not in seen_titles:
                    seen_eg.add(url)
                    seen_titles.add(norm_t)
                    events_goods.append({
                        "id": f"collab_{abs(hash(url)) % 10**8}",
                        "talentId": tid,
                        "type": "event",
                        "category": cat_label,
                        "date": pub,
                        "title": title,
                        "desc": "日本企業聯名、鐵道合作或期間限定快閃店情報。",
                        "goodsSummary": "",
                        "url": url
                    })
            ok_count += 1
        except Exception as e:
            print(f"[WARN] Collab source failed ({cat_label}): {e}")
            fail_count += 1


    # 9. 音樂與歌回專區 (透過 Holodex topic 抓取原創曲 MV、翻唱與歌回存檔)
    music_list = []
    seen_music = set()
    for t in TALENTS:
        for topic_key, m_cat in [("Original_Song", "原創曲 MV"), ("Music_Cover", "翻唱 Cover"), ("singing", "歌回存檔")]:
            try:
                m_url = f"https://holodex.net/api/v2/channels/{t['channelId']}/videos?status=past&topic={topic_key}&limit=8"
                m_data = fetch_json(m_url, headers=holo_headers)
                for v in m_data:
                    vid = v.get("id")
                    if not vid or vid in seen_music:
                        continue
                    seen_music.add(vid)
                    raw_t = v.get("start_actual") or v.get("published_at") or v.get("available_at")
                    music_list.append({
                        "id": f"m_{vid}",
                        "talentId": t["id"],
                        "category": m_cat,
                        "topic": topic_key,
                        "title": v.get("title", "未命名音樂影片"),
                        "time": fmt_tw_time(raw_t),
                        "duration": fmt_duration(v.get("duration", 0), "archived"),
                        "url": f"https://www.youtube.com/watch?v={vid}"
                    })
            except Exception as e:
                print(f"[WARN] Music fetch failed ({t['id']}/{topic_key}): {e}")
    music_list.sort(key=lambda x: x.get("time", ""), reverse=True)

    output = {
        "lastUpdated": datetime.now(TW_TZ).strftime("%Y-%m-%d %H:%M:%S (Holodex 雲端自動更新 HKT)"),
        "syncStats": {"ok": ok_count, "fail": fail_count},
        "talents": TALENTS,
        "clippers": [{"id": "holodex_auto", "name": "Holodex 全網繁中／日文精華自動彙整", "channelId": "UCJFZiqLMntJufDCHc6bQixg", "lang": "繁中精華"}],
        "streams": streams,
        "clips": clips,
        "music": music_list,
        "eventsAndGoods": events_goods
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Done! OK={ok_count}, Fail={fail_count}, Streams={len(streams)}, Clips={len(clips)}, Events={len(events_goods)}")

if __name__ == "__main__":
    main()
