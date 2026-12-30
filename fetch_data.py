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

PINNED_EVENTS = [
    {
        "id": "eg_4",
        "talentId": "raden",
        "type": "event",
        "category": "博物館合作展 & 周邊",
        "date": "2027-01-13 ~ 2027-03-22",
        "endDate": "2027-03-22",
        "title": "儒烏風亭螺鈿 meets 東京國立博物館（上野公園）",
        "desc": "提供儒烏風亭螺鈿專屬館內導覽語音與專用謎解き解謎手冊。",
        "goodsSummary": "合作周邊：等身／迷你壓克力立牌、B2掛軸（ClaN MARKET 預約出貨），博物館現場另售隨機扇子吊飾與徽章（共7款）",
        "url": "https://raden2027.clan-entertainment.com/"
    },
    {
        "id": "eg_6",
        "talentId": "all",
        "type": "event",
        "category": "大型線下盛會 & 全員周邊",
        "date": "2027-03-12 ~ 2027-03-14",
        "endDate": "2027-03-14",
        "title": "hololive SUPER EXPO 2027 & 8th fes. Brand-New Fanfare",
        "desc": "千葉幕張展覽館舉辦，大空昴、儒烏風亭螺鈿、宙科そぴあ皆已列入參展名單！",
        "goodsSummary": "活動周邊：EXPO 2027 “hololive CLIPPING” 主題限定周邊與應援法被、手燈（官方商店同步預購）",
        "url": "https://hololivesuperexpo.hololivepro.com/2027/"
    }
]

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

def is_free_chat(title, status):
    if status != "upcoming":
        return False
    low = (title or "").lower()
    return any(kw in low for kw in ["フリーチャット", "free chat", "freechat", "お知らせ掲示板", "掲示板", "自由聊天", "常駐"])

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
                root = fetch_xml(f"https://shop.hololivepro.com/collections/{t['shopSlug']}.atom")
                ok_count += 1
                for entry in root.findall("a:entry", ns_atom)[:4]:
                    title = entry.findtext("a:title", "", ns_atom)
                    link_el = entry.find("a:link[@rel='alternate']", ns_atom) or entry.find("a:link", ns_atom)
                    url = link_el.attrib.get("href", "") if link_el is not None else ""
                    pub = (entry.findtext("a:published", "", ns_atom) or entry.findtext("a:updated", "", ns_atom) or "")[:10]
                    raw_summary = entry.findtext("a:summary", "", ns_atom) or ""
                    img_m = re.search(r'<img[^>]+src="([^"]+)"', raw_summary)
                    img_url = img_m.group(1) if img_m else ""
                    summary = strip_tags(raw_summary)[:90]
                    if url and url not in seen_eg:
                        seen_eg.add(url)
                        events_goods.append({
                            "id": f"shop_{abs(hash(url)) % 10**8}",
                            "talentId": t["id"],
                            "type": "goods",
                            "category": "🛍️ 官方商店新品",
                            "date": f"{pub} 上架／更新",
                            "title": title,
                            "desc": (summary + "...") if summary else "hololive 官方商店最新上架商品。",
                            "goodsSummary": f"官方商店同步品項：{title}",
                            "image": img_url,
                            "url": url
                        })
            except Exception as e:
                fail_count += 1
                print(f"[WARN] Shop {t['shopSlug']} failed: {e}")

        if t.get("newsQuery"):
            try:
                q = urllib.parse.quote(t["newsQuery"])
                root = fetch_xml(f"https://news.google.com/rss/search?q={q}&hl=zh-TW&gl=TW&ceid=TW:zh-Hant")
                ok_count += 1
                for item in root.findall("./channel/item")[:3]:
                    title = item.findtext("title", "")
                    url = item.findtext("link", "")
                    pub = fmt_rfc2822_hk(item.findtext("pubDate", "") or "")
                    if url and url not in seen_eg:
                        seen_eg.add(url)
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

    output = {
        "lastUpdated": datetime.now(TW_TZ).strftime("%Y-%m-%d %H:%M:%S (Holodex 雲端自動更新 HKT)"),
        "syncStats": {"ok": ok_count, "fail": fail_count},
        "talents": TALENTS,
        "clippers": [{"id": "holodex_auto", "name": "Holodex 全網繁中／日文精華自動彙整", "channelId": "UCJFZiqLMntJufDCHc6bQixg", "lang": "繁中精華"}],
        "streams": streams,
        "clips": clips,
        "eventsAndGoods": events_goods
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Done! OK={ok_count}, Fail={fail_count}, Streams={len(streams)}, Clips={len(clips)}, Events={len(events_goods)}")

if __name__ == "__main__":
    main()
