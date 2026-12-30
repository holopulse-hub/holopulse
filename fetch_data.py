import json
import re
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

TW_TZ = timezone(timedelta(hours=8))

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

CLIPPERS = [
    {"id": "cp_holo_official", "name": "hololive 官方頻道（精選短片與精華）", "channelId": "UCJFZiqLMntJufDCHc6bQixg", "lang": "日文精華"},
    {"id": "cp_1", "name": "哭哭公園烤香菇攤【儒烏風亭らでん中文精華】", "channelId": "UC2WKYakMQUIotucpyohyJOA", "lang": "繁中精華"},
    {"id": "cp_2", "name": "姬同鴨講 hololive切り抜き", "channelId": "UCUjiewGYVBQe74rQSTKkiFQ", "lang": "繁中精華"},
    {"id": "cp_3", "name": "大空Production", "channelId": "UChuO0zgBu-bxz4lZ_mB44vw", "lang": "繁中精華"},
    {"id": "cp_4", "name": "單推人【野兔】【飯糰】【雪民】【座員】【眷屬】【船員】【スバ友】", "channelId": "UCER0cLGeVtJm-cETuOKoVvA", "lang": "繁中精華"},
    {"id": "cp_5", "name": "莉莉華社長的私人助理【一条莉々華 中文剪輯】", "channelId": "UCNsRcZJCpwCRlDYzLwju0ZQ", "lang": "繁中精華"},
    {"id": "cp_6", "name": "Hololive Vtuber 中譯與精華", "channelId": "UC2O_MEf6NEVX-0RZfVpji2g", "lang": "繁中精華"},
    {"id": "cp_7", "name": "飛鼠工坊 Owlcean's Ratbirb【Hololive中文烤肉】", "channelId": "UCQQZwDRzuDZwe9q0Tldtx6Q", "lang": "繁中精華"},
    {"id": "cp_8", "name": "Hololive箱推虎", "channelId": "UCFREDjq-CjYRqQPCl7qDDzQ", "lang": "繁中精華"},
    {"id": "cp_9", "name": "Hololive台灣應援烤肉屋", "channelId": "UCl1dhq2E5h2yLVRz73z540g", "lang": "繁中精華"},
    {"id": "cp_10", "name": "屍體在翻譯 Hololive Vtuber", "channelId": "UC5EnPNvbYTKwJC2NxL4OwRg", "lang": "繁中精華"},
    {"id": "cp_11", "name": "花心大叔的Holo廚房", "channelId": "UCB9PcTmdiuiZn6rPPhPKsFw", "lang": "繁中精華"},
    {"id": "cp_12", "name": "hololive小酒館", "channelId": "UCvZ_d7PI8d6I_4z-Xlm5ZHQ", "lang": "繁中精華"},
    {"id": "cp_13", "name": "杏物語【Hololive Monogatari】", "channelId": "UCRM8o1sIyqRh8qRP0Zrop7g", "lang": "繁中精華"},
    {"id": "cp_14", "name": "小恐龍烤肉屋【Vtuber中文精華】", "channelId": "UC65yxNIJ9-1i_C45JAGrjsw", "lang": "繁中精華"},
    {"id": "cp_15", "name": "YESYMD【Vtuber剪輯頻道與烤肉精華】", "channelId": "UCZpLJvOj9uIcJxDEv1iYkXA", "lang": "繁中精華"},
    {"id": "cp_16", "name": "UF烤肉莊【ゆーエフ切り抜き莊】", "channelId": "UC43Si2gldb0ZUW5xcv4ao3w", "lang": "繁中精華"},
    {"id": "cp_17", "name": "DD烤烤薑餅人【烤肉man】", "channelId": "UCDSQC_AwS35z81Qyh3qcOCw", "lang": "繁中精華"},
    {"id": "cp_18", "name": "東巴小熊與阿熊雙人烤肉組", "channelId": "UCMkXH8WS0jBxZtaZaBtQgqw", "lang": "繁中精華"},
    {"id": "cp_19", "name": "MakiQ【切り抜き屋】", "channelId": "UC6UWd4QedNXaDGi3Hk_OTsA", "lang": "日文精華"},
    {"id": "cp_20", "name": "屋上の切り抜き屋", "channelId": "UCPfB7gx9yKfzfVirTX77LFA", "lang": "日文精華"}
]

PINNED_EVENTS = [
    {
        "id": "eg_4",
        "talentId": "raden",
        "category": "博物館合作展 & 周邊",
        "date": "2027-01-13 ~ 03-22",
        "title": "儒烏風亭螺鈿 meets 東京國立博物館（上野公園）",
        "desc": "提供儒烏風亭螺鈿專屬館內導覽語音與專用謎解き解謎手冊。",
        "goodsSummary": "合作周邊：等身／迷你壓克力立牌、B2掛軸（ClaN MARKET 預約出貨），博物館現場另售隨機扇子吊飾與徽章（共7款）",
        "url": "https://raden2027.clan-entertainment.com/"
    },
    {
        "id": "eg_6",
        "talentId": "all",
        "category": "大型線下盛會 & 全員周邊",
        "date": "2027-03-12 ~ 03-14",
        "title": "hololive SUPER EXPO 2027 & 8th fes. Brand-New Fanfare",
        "desc": "千葉幕張展覽館舉辦，大空昴、儒烏風亭螺鈿、宙科そぴあ皆已列入參展名單！",
        "goodsSummary": "活動周邊：EXPO 2027 “hololive CLIPPING” 主題限定周邊與應援法被、手燈（官方商店同步預購）",
        "url": "https://hololivesuperexpo.hololivepro.com/2027/"
    }
]

def fetch_xml(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 HoloPulseBot/4.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return ET.fromstring(resp.read())

def strip_tags(text):
    return re.sub(r"<[^>]+>", "", text or "").replace("\n", " ").strip()

def extract_yt_id(url):
    m = re.search(r"(?:v=|/shorts/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else url

def main():
    streams = []
    seen_streams = set()
    clips = []
    seen_clips = set()
    events_goods = list(PINNED_EVENTS)
    seen_eg = {e["url"] for e in events_goods}

    ok_count = 0
    fail_count = 0

    # 1. Fetch official YouTube channels
    ns_atom = {"a": "http://www.w3.org/2005/Atom"}
    for t in TALENTS:
        try:
            root = fetch_xml(f"https://www.youtube.com/feeds/videos.xml?channel_id={t['channelId']}")
            ok_count += 1
            for entry in root.findall("a:entry", ns_atom)[:8]:
                title = entry.findtext("a:title", "", ns_atom)
                link_el = entry.find("a:link", ns_atom)
                url = link_el.attrib.get("href", "") if link_el is not None else ""
                pub = (entry.findtext("a:published", "", ns_atom) or "")[:16].replace("T", " ")
                vid = extract_yt_id(url)
                if vid and vid not in seen_streams:
                    seen_streams.add(vid)
                    streams.append({
                        "id": f"yt_{vid}",
                        "talentId": t["id"],
                        "title": title,
                        "status": "archived",
                        "time": pub,
                        "duration": "雲端自動同步",
                        "url": url
                    })
        except Exception as e:
            fail_count += 1
            print(f"[WARN] Talent {t['id']} failed: {e}")

    # 2. Fetch clipper channels
    for cp in CLIPPERS:
        try:
            root = fetch_xml(f"https://www.youtube.com/feeds/videos.xml?channel_id={cp['channelId']}")
            ok_count += 1
            for entry in root.findall("a:entry", ns_atom)[:10]:
                title = entry.findtext("a:title", "", ns_atom)
                link_el = entry.find("a:link", ns_atom)
                url = link_el.attrib.get("href", "") if link_el is not None else ""
                pub = (entry.findtext("a:published", "", ns_atom) or "")
                vid = extract_yt_id(url)
                if not vid or vid in seen_clips:
                    continue

                matched_talent = "all"
                low_title = title.lower()
                for t in TALENTS:
                    if any(kw.lower() in low_title for kw in t["keywords"]):
                        matched_talent = t["id"]
                        break

                if cp["id"] == "cp_holo_official" and matched_talent == "all":
                    continue

                seen_clips.add(vid)
                clips.append({
                    "id": f"cl_{vid}",
                    "talentId": matched_talent,
                    "sourceStreamId": "",
                    "lang": cp["lang"],
                    "title": title,
                    "clipper": cp["name"],
                    "duration": pub[5:10] + " 同步",
                    "time": pub[:16].replace("T", " "),
                    "isShort": "/shorts/" in url,
                    "url": url
                })
        except Exception as e:
            fail_count += 1
            print(f"[WARN] Clipper {cp['name']} failed: {e}")

    # 3. Fetch Official Shop .atom & Google News RSS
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
                    summary = strip_tags(entry.findtext("a:summary", "", ns_atom))[:90]
                    if url and url not in seen_eg:
                        seen_eg.add(url)
                        events_goods.append({
                            "id": f"shop_{abs(hash(url)) % 10**8}",
                            "talentId": t["id"],
                            "category": "🛍️ 官方商店新品",
                            "date": f"{pub} 上架／更新",
                            "title": title,
                            "desc": (summary + "...") if summary else "hololive 官方商店最新上架商品。",
                            "goodsSummary": f"官方商店同步品項：{title}",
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
                    pub = (item.findtext("pubDate", "") or "")[:16]
                    if url and url not in seen_eg:
                        seen_eg.add(url)
                        events_goods.append({
                            "id": f"news_{abs(hash(url)) % 10**8}",
                            "talentId": t["id"],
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

    # Sort streams and clips by time descending
    streams.sort(key=lambda x: x.get("time", ""), reverse=True)
    clips.sort(key=lambda x: x.get("time", ""), reverse=True)

    output = {
        "lastUpdated": datetime.now(TW_TZ).strftime("%Y-%m-%d %H:%M:%S (雲端自動更新)"),
        "syncStats": {"ok": ok_count, "fail": fail_count},
        "talents": TALENTS,
        "clippers": CLIPPERS,
        "streams": streams,
        "clips": clips,
        "eventsAndGoods": events_goods
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Done! OK={ok_count}, Fail={fail_count}, Streams={len(streams)}, Clips={len(clips)}, Events={len(events_goods)}")

if __name__ == "__main__":
    main()
