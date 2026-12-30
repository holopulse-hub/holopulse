<!DOCTYPE html>
<html lang="zh-Hant-HK">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HoloPulse 推活整合觀測站 v6.4 — 智能班表與安全強化版</title>
<style>
  :root {
    --bg: #0f1117;
    --card: #181c26;
    --border: #2a3142;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --subaru: #facc15;
    --raden: #34d399;
    --sopia: #a78bfa;
    --danger: #f43f5e;
    --warn: #f59e0b;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", "PingFang HK", "PingFang TC", sans-serif; }
  body { background: var(--bg); color: var(--text); line-height: 1.5; padding-bottom: 60px; }
  header { background: rgba(24, 28, 38, 0.96); border-bottom: 1px solid var(--border); position: sticky; top: 0; z-index: 100; padding: 12px 20px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; }
  .brand { font-size: 1.2rem; font-weight: 800; letter-spacing: 0.5px; display: flex; align-items: center; gap: 8px; }
  .brand span { color: var(--accent); }
  .controls { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
  button, select, input, textarea { background: #1e2433; color: var(--text); border: 1px solid var(--border); border-radius: 8px; padding: 7px 12px; font-size: 0.875rem; outline: none; }
  input:focus, select:focus, textarea:focus { border-color: var(--accent); }
  button { cursor: pointer; font-weight: 600; transition: 0.15s; }
  button:hover { background: #2a3347; border-color: var(--accent); }
  button.primary { background: var(--accent); color: #0f1117; border: none; }
  button.primary:hover { opacity: 0.9; }
  button.danger-btn { background: rgba(244, 63, 94, 0.18); border-color: var(--danger); color: #fda4af; }
  .container { max-width: 1240px; margin: 0 auto; padding: 20px; }

  .talent-bar { display: flex; gap: 10px; overflow-x: auto; padding-bottom: 10px; margin-bottom: 16px; }
  .talent-pill { display: flex; align-items: center; gap: 8px; padding: 8px 16px; border-radius: 999px; background: var(--card); border: 2px solid var(--border); cursor: pointer; white-space: nowrap; font-weight: 700; transition: 0.2s; }
  .talent-pill.active { border-color: var(--accent); background: rgba(56, 189, 248, 0.12); }
  .dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }

  .profile-banner { background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 16px 20px; margin-bottom: 20px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 14px; }
  .profile-info h2 { font-size: 1.3rem; display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
  .badge { font-size: 0.74rem; padding: 2px 8px; border-radius: 6px; background: rgba(255,255,255,0.1); font-weight: 600; }
  .live-tag { background: var(--danger); color: #fff; animation: pulse 1.6s infinite; }
  .upcoming-tag { background: rgba(56, 189, 248, 0.22); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.4); }
  .stale-tag { background: rgba(245, 158, 11, 0.22); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.45); }
  .conflict-tag { background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.45); }
  @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.65; } }

  .tabs { display: flex; gap: 6px; border-bottom: 1px solid var(--border); margin-bottom: 20px; overflow-x: auto; }
  .tab { padding: 10px 18px; border: none; background: transparent; color: var(--muted); border-bottom: 3px solid transparent; border-radius: 0; font-size: 0.95rem; white-space: nowrap; }
  .tab.active { color: var(--accent); border-bottom-color: var(--accent); }

  .sub-section-title { font-size: 1.05rem; font-weight: 800; margin: 22px 0 12px; display: flex; align-items: center; gap: 8px; }
  .sub-section-title:first-child { margin-top: 4px; }

  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
  .card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; display: flex; flex-direction: column; transition: 0.18s; }
  .card:hover { border-color: #475569; transform: translateY(-2px); }
  .card.live-card { border-color: rgba(244, 63, 94, 0.7); box-shadow: 0 0 16px rgba(244, 63, 94, 0.15); }
  .card-body { padding: 14px; display: flex; flex-direction: column; gap: 8px; flex: 1; }

  .thumb-wrap { position: relative; width: 100%; aspect-ratio: 16 / 9; background: #0b0e14; overflow: hidden; display: block; }
  .thumb-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; transition: 0.25s; }
  .card:hover .thumb-wrap img { transform: scale(1.03); }
  .thumb-dur { position: absolute; right: 8px; bottom: 8px; background: rgba(0,0,0,0.82); color: #fff; font-size: 0.75rem; font-weight: 700; padding: 2px 6px; border-radius: 4px; }
  .thumb-badge { position: absolute; left: 8px; top: 8px; }

  .shop-img-wrap { width: 100%; aspect-ratio: 16 / 10; background: #0b0e14; overflow: hidden; display: flex; align-items: center; justify-content: center; }
  .shop-img-wrap img { width: 100%; height: 100%; object-fit: contain; background: #111520; transition: 0.25s; }
  .card:hover .shop-img-wrap img { transform: scale(1.03); }

  .card-header { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .card-title { font-weight: 700; font-size: 0.96rem; color: #fff; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
  .meta { font-size: 0.8rem; color: var(--muted); display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
  .countdown-pill { font-size: 0.78rem; font-weight: 700; color: #fbbf24; background: rgba(251, 191, 36, 0.12); padding: 2px 8px; border-radius: 6px; display: inline-block; }
  .tag { font-size: 0.74rem; padding: 2px 8px; border-radius: 6px; background: #262e40; color: #cbd5e1; }
  .goods-box { background: rgba(255,255,255,0.04); border-left: 3px solid var(--accent); padding: 8px 10px; border-radius: 6px; font-size: 0.83rem; color: #e2e8f0; }
  .card-actions { margin-top: auto; padding-top: 10px; border-top: 1px solid rgba(255,255,255,0.06); display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; }

  .section-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 16px; }
  .filter-bar { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px; margin-bottom: 18px; display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between; }
  .search-input { min-width: 240px; flex: 1; max-width: 380px; }

  /* Sync Status Banner (Green / Yellow / Red) */
  .status-msg { background: rgba(52, 211, 153, 0.12); border: 1px solid rgba(52, 211, 153, 0.4); color: #6ee7b7; padding: 10px 14px; border-radius: 8px; margin-bottom: 16px; font-size: 0.85rem; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; transition: 0.2s; }
  .status-msg.status-warn { background: rgba(245, 158, 11, 0.14); border-color: rgba(245, 158, 11, 0.55); color: #fcd34d; }
  .status-msg.status-danger { background: rgba(244, 63, 94, 0.16); border-color: rgba(244, 63, 94, 0.65); color: #fda4af; }

  /* Reminder Toast */
  .reminder-banner { background: rgba(56, 189, 248, 0.16); border: 1px solid var(--accent); color: #e0f2fe; padding: 12px 16px; border-radius: 10px; margin-bottom: 16px; display: none; justify-content: space-between; align-items: center; gap: 12px; }

  /* Schedule Builder */
  .planner-box { background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 16px 18px; margin-bottom: 20px; }
  .planner-form { display: grid; grid-template-columns: 150px 115px 1fr 1fr auto; gap: 10px; align-items: center; margin-top: 12px; }
  @media (max-width: 820px) { .planner-form { grid-template-columns: 1fr 1fr; } .planner-form .full-span { grid-column: 1 / -1; } }
  .timeline-item { display: flex; align-items: center; gap: 14px; background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 12px 16px; margin-bottom: 10px; transition: 0.15s; flex-wrap: wrap; }
  .timeline-item.done { opacity: 0.55; }
  .timeline-item.done .tl-title { text-decoration: line-through; }
  .timeline-item.ended-item { opacity: 0.52; border-style: dashed; }
  .tl-time { font-size: 1.05rem; font-weight: 800; color: var(--accent); min-width: 64px; font-variant-numeric: tabular-nums; }
  .tl-content { flex: 1; min-width: 200px; }
  .tl-title { font-weight: 700; font-size: 0.96rem; color: #fff; }

  .wish-btn { padding: 4px 9px; font-size: 0.78rem; border-radius: 6px; }
  .wish-btn.want { background: rgba(244, 63, 94, 0.2); border-color: #f43f5e; color: #fda4af; }
  .wish-btn.bought { background: rgba(52, 211, 153, 0.2); border-color: #34d399; color: #6ee7b7; }
  details.archived-events { margin-top: 24px; background: rgba(24, 28, 38, 0.6); border: 1px dashed var(--border); border-radius: 12px; padding: 12px 16px; }
  details.archived-events summary { cursor: pointer; font-weight: 700; color: var(--muted); font-size: 0.92rem; }
  details.archived-events[open] summary { margin-bottom: 14px; color: var(--text); }

  /* Modal for Import Preview */
  .modal-backdrop { position: fixed; inset: 0; background: rgba(0,0,0,0.72); z-index: 999; display: none; align-items: center; justify-content: center; padding: 20px; }
  .modal-backdrop.open { display: flex; }
  .modal-box { background: var(--card); border: 1px solid var(--border); border-radius: 14px; max-width: 520px; width: 100%; padding: 20px 22px; box-shadow: 0 20px 50px rgba(0,0,0,0.5); }
  .modal-box h3 { margin-bottom: 10px; font-size: 1.1rem; }
  .preview-list { background: #111520; border: 1px solid var(--border); border-radius: 8px; padding: 12px 14px; margin: 12px 0; font-size: 0.88rem; line-height: 1.8; }

  a.link-btn { text-decoration: none; color: var(--accent); font-size: 0.84rem; font-weight: 600; }
  a.link-btn:hover { text-decoration: underline; }
  .load-more-wrap { text-align: center; margin-top: 22px; }
  footer { text-align: center; margin-top: 40px; font-size: 0.78rem; color: var(--muted); opacity: 0.8; }
</style>
</head>
<body>

<header>
  <div class="brand">✦ <span>HoloPulse</span> 推活觀測站 <span class="badge" style="color:var(--accent)">v6.4 HKT 安全智能版</span></div>
  <div class="controls">
    <button class="primary" onclick="loadCloudData(true)">☁️ 重新載入雲端資料</button>
    <button onclick="exportJSON()">💾 匯出備份</button>
    <button onclick="document.getElementById('importFile').click()">📂 匯入還原</button>
    <button id="undoRestoreBtn" style="display:none;" onclick="undoLastRestore()">↩️ 復原還原前快照</button>
    <input type="file" id="importFile" accept=".json" style="display:none" onchange="handleImportFile(event)">
  </div>
</header>

<div class="container">
  <div id="syncStatus" class="status-msg">
    <span id="syncText">⏳ 正在連線讀取雲端最新推活資料（香港時間 HKT）...</span>
    <span id="lastUpdated" style="font-size:0.78rem; opacity:0.9;"></span>
  </div>

  <div id="reminderBanner" class="reminder-banner">
    <span id="reminderText"></span>
    <button onclick="document.getElementById('reminderBanner').style.display='none'">知道了</button>
  </div>

  <!-- 成員切換列 -->
  <div class="talent-bar" id="talentBar"></div>

  <!-- 成員資訊橫幅 -->
  <div class="profile-banner" id="profileBanner"></div>

  <!-- 四大功能分頁 -->
  <div class="tabs" id="mainTabs">
    <button class="tab active" data-tab="streams" onclick="switchTab('streams')">📡 直播觀測與行程</button>
    <button class="tab" data-tab="planner" onclick="switchTab('planner')">🗓️ 今日班表規劃</button>
    <button class="tab" data-tab="clips" onclick="switchTab('clips')">🎬 精華剪輯與搜尋</button>
    <button class="tab" data-tab="events_goods" onclick="switchTab('events_goods')">🎪 活動情報與周邊</button>
  </div>

  <!-- 動態內容區 -->
  <div id="tabContent"></div>

  <footer>
    HoloPulse v6.4 · 香港時間 (HKT / UTC+8) · XSS 防護與智能同步監控 · Data powered by <a class="link-btn" href="https://holodex.net/" target="_blank" rel="noopener noreferrer">Holodex</a>
  </footer>
</div>

<!-- 匯入預覽與合併/覆蓋選擇 Modal -->
<div id="importModal" class="modal-backdrop">
  <div class="modal-box">
    <h3>📂 備份還原預覽與確認</h3>
    <p style="font-size:0.85rem; color:var(--muted);">已通過 JSON 結構驗證。執行還原前，系統會自動建立「還原前本機快照」，隨時可一鍵復原。</p>
    <div id="importPreviewBox" class="preview-list"></div>
    <div style="margin:12px 0; display:flex; gap:14px; font-size:0.88rem;">
      <label style="cursor:pointer;"><input type="radio" name="importMode" value="merge" checked> <b>🔀 合併模式</b>（保留現有＋補入新項）</label>
      <label style="cursor:pointer;"><input type="radio" name="importMode" value="overwrite"> <b>♻️ 覆蓋模式</b>（以備份檔取代）</label>
    </div>
    <div style="display:flex; justify-content:flex-end; gap:10px; margin-top:16px;">
      <button onclick="closeImportModal()">取消</button>
      <button class="primary" onclick="confirmImportRestore()">確認執行還原</button>
    </div>
  </div>
</div>

<script>
const STORAGE_KEY = "holopulse_offline_hub_v5";
const PLANNER_KEY = "holopulse_custom_schedule_v5";
const WISHLIST_KEY = "holopulse_wishlist_v5";
const CUSTOM_EG_KEY = "holopulse_custom_events_v5";
const REMINDER_CFG_KEY = "holopulse_reminder_cfg_v6";
const SNAPSHOT_KEY = "holopulse_pre_restore_snapshot_v6";

// --- 4. 安全防護：XSS 轉義與外部網址協議驗證 ---
function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function safeUrl(url) {
  if (!url) return "";
  try {
    const u = new URL(String(url).trim());
    if (u.protocol === "https:" || u.protocol === "http:") return u.href;
  } catch (e) {}
  return "";
}

function getHKTodayStr(offsetDays = 0) {
  const now = new Date();
  const hk = new Date(now.toLocaleString("en-US", { timeZone: "Asia/Hong_Kong" }));
  hk.setDate(hk.getDate() + offsetDays);
  return `${hk.getFullYear()}-${String(hk.getMonth() + 1).padStart(2, "0")}-${String(hk.getDate()).padStart(2, "0")}`;
}

function extractYTId(url) {
  const m = String(url || "").match(/(?:v=|\/shorts\/)([A-Za-z0-9_-]{11})/);
  return m ? m[1] : "";
}

function parseCloudTimeMs(str) {
  const m = String(str || "").match(/(20\d{2}-\d{2}-\d{2})\s+(\d{2}:\d{2})(?::(\d{2}))?/);
  if (!m) return null;
  const iso = `${m[1]}T${m[2]}:${m[3] || "00"}+08:00`;
  const d = new Date(iso);
  return isNaN(d.getTime()) ? null : d.getTime();
}

function getDataStaleMinutes() {
  const cloudMs = parseCloudTimeMs(appData.lastUpdated);
  if (!cloudMs) return null;
  return Math.max(0, Math.floor((Date.now() - cloudMs) / 60000));
}

function getCountdownText(timeStr) {
  if (!timeStr) return "";
  const target = new Date(String(timeStr).replace(" ", "T") + ":00+08:00");
  if (isNaN(target.getTime())) return "";
  const diffMin = Math.round((target.getTime() - Date.now()) / 60000);
  if (diffMin <= 0) return "⏳ 即將開播";
  const h = Math.floor(diffMin / 60);
  const m = diffMin % 60;
  if (h >= 24) return `⏳ ${Math.floor(h / 24)} 天 ${h % 24} 小時後開播`;
  return h > 0 ? `⏳ ${h} 小時 ${m} 分後開播` : `⏳ ${m} 分鐘後開播`;
}

function buildGoogleCalendarUrl(title, dateStr, timeStr, url) {
  // dateStr: YYYY-MM-DD, timeStr: HH:MM (HKT +08:00)
  const start = new Date(`${dateStr}T${timeStr || "20:00"}:00+08:00`);
  if (isNaN(start.getTime())) return "";
  const end = new Date(start.getTime() + 60 * 60 * 1000);
  const fmt = d => d.toISOString().replace(/[-:]/g, "").replace(/\.\d{3}Z$/, "Z");
  const params = new URLSearchParams({
    action: "TEMPLATE",
    text: title || "hololive 直播行程",
    dates: `${fmt(start)}/${fmt(end)}`,
    details: url ? `觀看連結：${url}\n(由 HoloPulse 加入)` : "由 HoloPulse 加入之推活行程"
  });
  return `https://calendar.google.com/calendar/render?${params.toString()}`;
}

const DEFAULT_DATA = {
  lastUpdated: "尚未同步",
  talents: [
    { id: "subaru", name: "大空昴 (Oozora Subaru)", group: "hololive 二期生", color: "#facc15", subs: "182 萬人訂閱", channelId: "UCvzGlP9oQwU--Y0r9id_jnA", shopSlug: "oozorasubaru", bio: "元氣滿滿的運動社團經理，招牌企劃《大空警察》與週末晨間雜談《おはすば》。" },
    { id: "raden", name: "儒烏風亭螺鈿 (Juufuutei Raden)", group: "hololive DEV_IS / ReGLOSS", color: "#34d399", subs: "115 萬人訂閱", channelId: "UCdXAk5MpyLD8594lm_OvtGQ", shopSlug: "juufuuteiraden", bio: "熱愛落語、美術館巡禮與傳統文化的藝文系 VTuber。" },
    { id: "sopia", name: "宙科そぴあ (Sorashina Sopia)", group: "hololive / アソビ★まわり隊！", color: "#a78bfa", subs: "35.9 萬人訂閱", channelId: "UCROQtXcp2loQEmvpe5rhJzQ", shopSlug: "sorashinasopia", bio: "物理博士、自稱天才的太空人！" }
  ],
  streams: [],
  clips: [],
  eventsAndGoods: []
};

let appData = JSON.parse(localStorage.getItem(STORAGE_KEY)) || JSON.parse(JSON.stringify(DEFAULT_DATA));
let customSchedule = JSON.parse(localStorage.getItem(PLANNER_KEY)) || [];
let wishlistMap = JSON.parse(localStorage.getItem(WISHLIST_KEY)) || {};
let customEvents = JSON.parse(localStorage.getItem(CUSTOM_EG_KEY)) || [];
let reminderCfg = JSON.parse(localStorage.getItem(REMINDER_CFG_KEY)) || { enabled: false, leadMinutes: 15 };
let notifiedIds = new Set();

let lastSyncSuccessMs = null;
let lastSyncFailed = false;
let pendingImportData = null;

let selectedTalent = "all";
let currentTab = "streams";
let clipLangFilter = "all";
let clipFormatFilter = "all";
let clipSearchQuery = "";
let clipVisibleCount = 24;
let sourceStreamFilter = "all";
let eventCatFilter = "all";
let eventSearchQuery = "";
let showAddEventForm = false;
let plannerDate = getHKTodayStr(0);

function getTalent(id) {
  if (id === "all") return { name: "hololive 全體", color: "#38bdf8", group: "hololive", subs: "-", bio: "" };
  if (id === "other") return { name: "其他／自訂", color: "#94a3b8", group: "自訂", subs: "-", bio: "" };
  return appData.talents.find(t => t.id === id) || { name: "hololive 成員", color: "#38bdf8", group: "hololive", subs: "-", bio: "" };
}

function isFreeChat(s) {
  if (!s || s.status !== "upcoming") return false;
  const t = String(s.title || "").toLowerCase();
  const kws = ["フリーチャット", "free chat", "freechat", "お知らせ掲示板", "掲示板", "自由聊天", "常駐", "今週のスケジュール", "お便り応募フォーム", "応募フォーム", "schedule"];
  return kws.some(kw => t.includes(kw));
}

// --- 1. 雲端同步狀態與新鮮度分級 ---
function updateSyncBanner() {
  const box = document.getElementById("syncStatus");
  const textEl = document.getElementById("syncText");
  const rightEl = document.getElementById("lastUpdated");
  const staleMin = getDataStaleMinutes();
  const syncAgeMin = lastSyncSuccessMs ? Math.floor((Date.now() - lastSyncSuccessMs) / 60000) : null;

  box.classList.remove("status-warn", "status-danger");
  const worstMin = Math.max(staleMin ?? 0, syncAgeMin ?? 0);

  if (worstMin > 60) {
    box.classList.add("status-danger");
    textEl.textContent = `🚨 警告：雲端資料已超過 ${worstMin} 分鐘未更新（可能排程延遲或離線）`;
  } else if (worstMin > 30 || lastSyncFailed) {
    box.classList.add("status-warn");
    textEl.textContent = lastSyncFailed
      ? `⚠️ 背景同步失敗，目前顯示上次成功資料（雲端資料已過 ${staleMin ?? '?'} 分鐘）`
      : `⚠️ 提醒：雲端資料已 ${staleMin} 分鐘未更新，直播狀態可能略有延遲`;
  } else {
    const st = appData.syncStats || {};
    textEl.textContent = `☁️ 雲端同步正常（影片 ${appData.streams.length}、精華 ${appData.clips.length}、活動周邊 ${appData.eventsAndGoods.length}｜成功 ${st.ok ?? '-'} 來源）`;
  }

  const lastSyncStr = lastSyncSuccessMs
    ? new Date(lastSyncSuccessMs).toLocaleTimeString("zh-HK", { timeZone: "Asia/Hong_Kong", hour12: false })
    : "尚未成功";
  const agoStr = staleMin !== null ? `（${staleMin} 分鐘前）` : "";
  rightEl.textContent = `最後同步：${lastSyncStr} HKT｜雲端產出：${appData.lastUpdated} ${agoStr}`;
}

function renderTalentBar() {
  const bar = document.getElementById("talentBar");
  let html = `<div class="talent-pill ${selectedTalent === 'all' ? 'active' : ''}" onclick="selectTalent('all')">
    <span class="dot" style="background:var(--accent)"></span> 🌟 全部推角 (${appData.talents.length})
  </div>`;
  appData.talents.forEach(t => {
    html += `<div class="talent-pill ${selectedTalent === t.id ? 'active' : ''}" onclick="selectTalent('${escapeHtml(t.id)}')">
      <span class="dot" style="background:${escapeHtml(t.color)}"></span> ${escapeHtml(t.name.split(" ")[0])}
    </div>`;
  });
  bar.innerHTML = html;
}

function renderProfileBanner() {
  const banner = document.getElementById("profileBanner");
  const liveStreams = appData.streams.filter(s => s.status === "live" && (selectedTalent === "all" || s.talentId === selectedTalent));
  const staleMin = getDataStaleMinutes();
  const staleWarn = (staleMin !== null && staleMin > 30) ? `<span class="badge stale-tag">⚠️ 資料延遲 ${staleMin} 分</span>` : "";

  if (selectedTalent === "all") {
    const liveUrl = liveStreams.length ? safeUrl(liveStreams[0].url) : "";
    banner.innerHTML = `
      <div class="profile-info">
        <h2>📡 hololive 跨成員整合觀測台 <span class="badge">大空昴 · 螺鈿 · 宙科そぴあ</span></h2>
        <p style="color:var(--muted); font-size:0.88rem; margin-top:4px;">香港時間 (HKT) 顯示｜背景每 10 分鐘同步，並即時監測資料新鮮度。</p>
      </div>
      ${liveStreams.length ? `<div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;"><span class="badge live-tag">● ${liveStreams.length} 場直播中</span>${staleWarn} ${liveUrl ? `<a class="link-btn" href="${liveUrl}" target="_blank" rel="noopener noreferrer">${escapeHtml(liveStreams[0].title.slice(0,26))}... ↗</a>` : ""}</div>` : `<span class="badge">目前無成員開播</span>`}
    `;
  } else {
    const t = getTalent(selectedTalent);
    const ytUrl = t.channelId ? safeUrl(`https://www.youtube.com/channel/${t.channelId}`) : "";
    const shopUrl = t.shopSlug ? safeUrl(`https://shop.hololivepro.com/collections/${t.shopSlug}`) : "";
    banner.innerHTML = `
      <div class="profile-info">
        <h2 style="color:${escapeHtml(t.color)}">${escapeHtml(t.name)} <span class="badge">${escapeHtml(t.group)}</span> <span class="badge">${escapeHtml(t.subs)}</span></h2>
        <p style="color:var(--muted); font-size:0.88rem; margin-top:4px;">${escapeHtml(t.bio)}</p>
      </div>
      <div style="display:flex; gap:12px; flex-wrap:wrap;">
        ${ytUrl ? `<a class="link-btn" href="${ytUrl}" target="_blank" rel="noopener noreferrer">YouTube 頻道 ↗</a>` : ""}
        ${shopUrl ? `<a class="link-btn" href="${shopUrl}" target="_blank" rel="noopener noreferrer">官方周邊商店 ↗</a>` : ""}
      </div>
    `;
  }
}

function selectTalent(id) {
  selectedTalent = id;
  sourceStreamFilter = "all";
  clipVisibleCount = 24;
  renderAll();
}

function switchTab(tab) {
  currentTab = tab;
  document.querySelectorAll(".tab").forEach(el => el.classList.toggle("active", el.dataset.tab === tab));
  renderTabContent();
}

function filterByTalent(list, includeAllTag = false) {
  if (selectedTalent === "all") return list;
  return list.filter(item => item.talentId === selectedTalent || (includeAllTag && item.talentId === "all"));
}

function lookupClipsFromStream(streamId) {
  sourceStreamFilter = streamId;
  clipVisibleCount = 24;
  switchTab("clips");
}

// --- 2. 直播卡片：保留來源狀態並標示資料新鮮度 ---
function renderStreamCard(s) {
  const t = getTalent(s.talentId);
  const href = safeUrl(s.url);
  const vid = extractYTId(href);
  const thumb = vid ? `https://i.ytimg.com/vi/${vid}/mqdefault.jpg` : "";
  const clipCount = appData.clips.filter(c => c.sourceStreamId === s.id).length;
  const staleMin = getDataStaleMinutes();
  const isStale = staleMin !== null && staleMin > 30;

  const statusBadge = s.status === "live"
    ? `<span class="badge live-tag thumb-badge">● 直播中</span>`
    : s.status === "upcoming"
      ? `<span class="badge upcoming-tag thumb-badge">🕒 即將開播</span>`
      : `<span class="badge thumb-badge" style="background:rgba(15,17,23,0.8)">📼 存檔</span>`;
  const countdown = s.status === "upcoming" ? getCountdownText(s.time) : "";

  return `
    <div class="card ${s.status === 'live' ? 'live-card' : ''}">
      ${thumb ? `
        <a class="thumb-wrap" href="${href}" target="_blank" rel="noopener noreferrer">
          <img src="${thumb}" loading="lazy" alt="thumbnail">
          ${statusBadge}
          <span class="thumb-dur">${escapeHtml(s.duration || "")}</span>
        </a>` : ""}
      <div class="card-body">
        <div class="card-header">
          <span class="tag" style="border-left:3px solid ${escapeHtml(t.color)}">${escapeHtml(t.name.split(" ")[0])}</span>
          ${countdown ? `<span class="countdown-pill">${escapeHtml(countdown)}</span>` : `<span class="meta">🇭🇰 ${escapeHtml(s.time)}</span>`}
        </div>
        <div class="card-title" title="${escapeHtml(s.title)}">${escapeHtml(s.title)}</div>
        <div class="meta">
          ${countdown ? `<span>🗓️ 預定時間：${escapeHtml(s.time)} (HKT)</span>` : ""}
          ${(s.status === "live" || s.status === "upcoming") && isStale ? `<span class="badge stale-tag">⚠️ 資料已延遲 ${staleMin} 分</span>` : ""}
        </div>
        <div class="card-actions">
          <button onclick="lookupClipsFromStream('${escapeHtml(s.id)}')">🔍 同元配信 (${clipCount})</button>
          ${href ? `<a class="link-btn" href="${href}" target="_blank" rel="noopener noreferrer">開啟影片 ↗</a>` : ""}
        </div>
      </div>
    </div>
  `;
}

// --- 3. 今日班表：提醒設定、衝突偵測、Google Calendar、已結束淡化 ---
async function toggleReminder(enabled) {
  reminderCfg.enabled = enabled;
  if (enabled && "Notification" in window && Notification.permission === "default") {
    try { await Notification.requestPermission(); } catch (e) {}
  }
  localStorage.setItem(REMINDER_CFG_KEY, JSON.stringify(reminderCfg));
  renderTabContent();
}

function setReminderLead(mins) {
  reminderCfg.leadMinutes = Number(mins) || 15;
  localStorage.setItem(REMINDER_CFG_KEY, JSON.stringify(reminderCfg));
  renderTabContent();
}

function checkUpcomingReminders() {
  if (!reminderCfg.enabled) return;
  const today = getHKTodayStr(0);
  const nowMs = Date.now();
  const lead = reminderCfg.leadMinutes || 15;

  const cloudToday = appData.streams.filter(s => !isFreeChat(s) && s.status === "upcoming" && String(s.time || "").startsWith(today));
  const customToday = customSchedule.filter(x => x.date === today && !x.done);
  const candidates = [
    ...cloudToday.map(s => ({ id: s.id, title: s.title, time: String(s.time).slice(11, 16) })),
    ...customToday.map(x => ({ id: x.id, title: x.title, time: x.time }))
  ];

  candidates.forEach(item => {
    const key = `${today}_${item.id}_${lead}`;
    if (notifiedIds.has(key)) return;
    const targetMs = new Date(`${today}T${item.time}:00+08:00`).getTime();
    if (isNaN(targetMs)) return;
    const diffMin = (targetMs - nowMs) / 60000;
    if (diffMin > 0 && diffMin <= lead) {
      notifiedIds.add(key);
      const msg = `🔔 開播提醒：${item.title} 將於 ${Math.ceil(diffMin)} 分鐘後（${item.time} HKT）開始！`;
      const banner = document.getElementById("reminderBanner");
      document.getElementById("reminderText").textContent = msg;
      banner.style.display = "flex";
      if ("Notification" in window && Notification.permission === "granted") {
        new Notification("HoloPulse 開播提醒", { body: msg });
      }
    }
  });
}

function addCustomSchedule() {
  const talentId = document.getElementById("pl_talent").value;
  const time = document.getElementById("pl_time").value || "20:00";
  const title = document.getElementById("pl_title").value.trim();
  const url = safeUrl(document.getElementById("pl_url").value.trim());
  if (!title) { alert("請輸入簡易直播標題或備忘內容！"); return; }
  customSchedule.push({ id: "pl_" + Date.now(), date: plannerDate, time, talentId, title, url, done: false });
  localStorage.setItem(PLANNER_KEY, JSON.stringify(customSchedule));
  renderTabContent();
}

function togglePlannerDone(id) {
  const item = customSchedule.find(x => x.id === id);
  if (item) {
    item.done = !item.done;
    localStorage.setItem(PLANNER_KEY, JSON.stringify(customSchedule));
    renderTabContent();
  }
}

function deletePlannerItem(id) {
  customSchedule = customSchedule.filter(x => x.id !== id);
  localStorage.setItem(PLANNER_KEY, JSON.stringify(customSchedule));
  renderTabContent();
}

function timeToMinutes(hhmm) {
  const p = String(hhmm || "00:00").split(":");
  return (parseInt(p[0], 10) || 0) * 60 + (parseInt(p[1], 10) || 0);
}

function renderTabContent() {
  const container = document.getElementById("tabContent");

  if (currentTab === "streams") {
    const list = filterByTalent(appData.streams).filter(s => !isFreeChat(s));
    const liveList = list.filter(s => s.status === "live");
    const upList = list.filter(s => s.status === "upcoming");
    const archList = list.filter(s => s.status === "archived");

    container.innerHTML = `
      ${liveList.length ? `<div class="sub-section-title" style="color:#fb7185;">🔴 正在直播中（${liveList.length}）</div><div class="grid">${liveList.map(renderStreamCard).join("")}</div>` : ""}
      <div class="sub-section-title" style="color:#7dd3fc;">🕒 即將開播行程（${upList.length}）</div>
      ${upList.length ? `<div class="grid">${upList.map(renderStreamCard).join("")}</div>` : `<p style="color:var(--muted); font-size:0.88rem; margin-bottom:14px;">目前尚未偵測到已開待機室的排定直播。</p>`}
      <div class="sub-section-title">📼 近期直播存檔（${archList.length}）</div>
      <div class="grid">${archList.map(renderStreamCard).join("")}</div>
    `;
  } else if (currentTab === "planner") {
    const todayStr = getHKTodayStr(0);
    const tomorrowStr = getHKTodayStr(1);

    const cloudForDate = filterByTalent(appData.streams)
      .filter(s => !isFreeChat(s) && String(s.time || "").startsWith(plannerDate))
      .map(s => ({ id: s.id, isCloud: true, time: String(s.time || "").slice(11, 16) || "00:00", talentId: s.talentId, title: s.title, status: s.status, url: safeUrl(s.url) }));

    const customForDate = customSchedule
      .filter(item => item.date === plannerDate && (selectedTalent === "all" || item.talentId === selectedTalent || item.talentId === "other"))
      .map(item => ({ ...item, isCloud: false, url: safeUrl(item.url) }));

    const merged = [...cloudForDate, ...customForDate].sort((a, b) => a.time.localeCompare(b.time));

    // 行程衝突偵測（同日開始時間相差 <= 60 分鐘）
    const conflictSet = new Set();
    for (let i = 0; i < merged.length; i++) {
      for (let j = i + 1; j < merged.length; j++) {
        if (Math.abs(timeToMinutes(merged[i].time) - timeToMinutes(merged[j].time)) <= 60) {
          conflictSet.add(merged[i].id);
          conflictSet.add(merged[j].id);
        }
      }
    }

    const talentOpts = appData.talents.map(t => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.name.split(" ")[0])}</option>`).join("") + `<option value="other">📌 其他／自訂</option>`;

    container.innerHTML = `
      <div class="planner-box">
        <div class="section-bar" style="margin-bottom:8px;">
          <h3>🗓️ 智能推活班表（香港時間 HKT）</h3>
          <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
            <button class="${plannerDate === todayStr ? 'primary' : ''}" onclick="plannerDate='${todayStr}'; renderTabContent()">今天 (${todayStr.slice(5)})</button>
            <button class="${plannerDate === tomorrowStr ? 'primary' : ''}" onclick="plannerDate='${tomorrowStr}'; renderTabContent()">明天 (${tomorrowStr.slice(5)})</button>
            <input type="date" value="${escapeHtml(plannerDate)}" onchange="plannerDate=this.value; renderTabContent()">
          </div>
        </div>
        <div style="display:flex; flex-wrap:wrap; gap:12px; align-items:center; margin-bottom:10px; font-size:0.84rem; color:var(--muted);">
          <label style="cursor:pointer; display:flex; align-items:center; gap:6px; color:var(--text);">
            <input type="checkbox" ${reminderCfg.enabled ? 'checked' : ''} onchange="toggleReminder(this.checked)"> 🔔 啟用開播前提醒
          </label>
          <select onchange="setReminderLead(this.value)" style="padding:4px 8px;">
            <option value="5" ${reminderCfg.leadMinutes === 5 ? 'selected' : ''}>開播前 5 分鐘</option>
            <option value="15" ${reminderCfg.leadMinutes === 15 ? 'selected' : ''}>開播前 15 分鐘</option>
            <option value="30" ${reminderCfg.leadMinutes === 30 ? 'selected' : ''}>開播前 30 分鐘</option>
          </select>
          <span>自動偵測衝突、已結束自動淡化，並支援一鍵加入 Google Calendar。</span>
        </div>
        <div class="planner-form">
          <select id="pl_talent">${talentOpts}</select>
          <input type="time" id="pl_time" value="20:00">
          <input type="text" id="pl_title" class="full-span" placeholder="輸入簡易直播標題或備忘（例：大空警察連動、搶周邊）">
          <input type="text" id="pl_url" class="full-span" placeholder="相關連結（選填，僅限 http/https）">
          <button class="primary" onclick="addCustomSchedule()">➕ 加入班表</button>
        </div>
      </div>

      <div class="sub-section-title">📋 ${escapeHtml(plannerDate)} 時間軸（共 ${merged.length} 項）</div>
      ${merged.length ? merged.map(item => {
        const t = getTalent(item.talentId);
        const isConflict = conflictSet.has(item.id);
        const itemMs = new Date(`${plannerDate}T${item.time}:00+08:00`).getTime();
        const isEnded = (item.isCloud && item.status === "archived") || (!item.isCloud && !isNaN(itemMs) && Date.now() - itemMs > 2 * 3600 * 1000);
        const gcalUrl = buildGoogleCalendarUrl(item.title, plannerDate, item.time, item.url);
        return `
          <div class="timeline-item ${item.done ? 'done' : ''} ${isEnded ? 'ended-item' : ''}">
            <div class="tl-time">${escapeHtml(item.time)}</div>
            <span class="tag" style="border-left:3px solid ${escapeHtml(t.color)}; white-space:nowrap;">${escapeHtml(t.name.split(" ")[0])}</span>
            <div class="tl-content">
              <div class="tl-title">${escapeHtml(item.title)}</div>
              <div class="meta">
                ${item.isCloud
                  ? `<span class="badge ${item.status === 'live' ? 'live-tag' : item.status === 'upcoming' ? 'upcoming-tag' : ''}">${item.status === 'live' ? '● 雲端直播中' : item.status === 'upcoming' ? '🕒 雲端待機室' : '📼 已結束存檔'}</span>`
                  : `<span class="badge">📝 手動自訂行程</span>`}
                ${isConflict ? `<span class="badge conflict-tag">⚠️ 行程衝突／接近</span>` : ""}
              </div>
            </div>
            <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
              ${gcalUrl ? `<a class="link-btn" href="${gcalUrl}" target="_blank" rel="noopener noreferrer" title="加入 Google Calendar">📅 日曆</a>` : ""}
              ${item.url ? `<a class="link-btn" href="${item.url}" target="_blank" rel="noopener noreferrer">開啟 ↗</a>` : ""}
              ${!item.isCloud ? `
                <button onclick="togglePlannerDone('${escapeHtml(item.id)}')" title="標記完成">${item.done ? '↩️' : '✅'}</button>
                <button onclick="deletePlannerItem('${escapeHtml(item.id)}')" title="刪除">✕</button>
              ` : ""}
            </div>
          </div>
        `;
      }).join("") : `<p style="color:var(--muted); padding:20px 0;">這一天目前還沒有排定直播或自訂行程，可直接在上方快速新增！</p>`}
    `;
  } else if (currentTab === "clips") {
    const activeStreamObj = appData.streams.find(s => s.id === sourceStreamFilter);
    container.innerHTML = `
      <div class="filter-bar">
        <input type="text" class="search-input" placeholder="🔎 搜尋精華標題、企劃名或烤肉頻道..." value="${escapeHtml(clipSearchQuery)}" oninput="clipSearchQuery=this.value; clipVisibleCount=24; renderClipsGridOnly()">
        <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
          <button class="${clipLangFilter === 'all' ? 'primary' : ''}" onclick="clipLangFilter='all'; clipVisibleCount=24; renderTabContent()">全部語言</button>
          <button class="${clipLangFilter === '繁中精華' ? 'primary' : ''}" onclick="clipLangFilter='繁中精華'; clipVisibleCount=24; renderTabContent()">🇹🇼 繁中</button>
          <button class="${clipLangFilter === '日文精華' ? 'primary' : ''}" onclick="clipLangFilter='日文精華'; clipVisibleCount=24; renderTabContent()">🇯🇵 日文</button>
          <span style="color:var(--border);">|</span>
          <button class="${clipFormatFilter === 'all' ? 'primary' : ''}" onclick="clipFormatFilter='all'; clipVisibleCount=24; renderTabContent()">全部格式</button>
          <button class="${clipFormatFilter === 'long' ? 'primary' : ''}" onclick="clipFormatFilter='long'; clipVisibleCount=24; renderTabContent()">🎬 橫式</button>
          <button class="${clipFormatFilter === 'short' ? 'primary' : ''}" onclick="clipFormatFilter='short'; clipVisibleCount=24; renderTabContent()">📱 Shorts</button>
        </div>
      </div>
      ${activeStreamObj ? `
        <div style="margin-bottom:14px;">
          <span class="tag" style="background:rgba(56,189,248,0.2); color:#38bdf8; padding:6px 12px;">
            🎯 同元配信篩選：${escapeHtml(activeStreamObj.title)}
            <b style="cursor:pointer; margin-left:8px; color:#f87171;" onclick="sourceStreamFilter='all'; renderTabContent()">✕ 清除篩選</b>
          </span>
        </div>` : ""}
      <div id="clipsGridArea"></div>
    `;
    renderClipsGridOnly();
  } else if (currentTab === "events_goods") {
    const talentOpts = `<option value="all">🌟 全體 / 多人</option>` + appData.talents.map(t => `<option value="${escapeHtml(t.id)}">${escapeHtml(t.name.split(" ")[0])}</option>`).join("");
    container.innerHTML = `
      <div class="filter-bar">
        <input type="text" class="search-input" placeholder="🔎 搜尋周邊品項、展覽或新聞..." value="${escapeHtml(eventSearchQuery)}" oninput="eventSearchQuery=this.value; renderEventsGridOnly()">
        <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
          <button class="${eventCatFilter === 'all' ? 'primary' : ''}" onclick="eventCatFilter='all'; renderTabContent()">全部</button>
          <button class="${eventCatFilter === 'goods' ? 'primary' : ''}" onclick="eventCatFilter='goods'; renderTabContent()">🛍️ 官方周邊</button>
          <button class="${eventCatFilter === 'event' ? 'primary' : ''}" onclick="eventCatFilter='event'; renderTabContent()">🎪 線下展覽</button>
          <button class="${eventCatFilter === 'news' ? 'primary' : ''}" onclick="eventCatFilter='news'; renderTabContent()">📰 媒體快訊</button>
          <button class="${eventCatFilter === 'wishlist' ? 'primary' : ''}" onclick="eventCatFilter='wishlist'; renderTabContent()">❤️ 想買／已預購</button>
          <button onclick="showAddEventForm=!showAddEventForm; renderTabContent()">${showAddEventForm ? '✕ 收合表單' : '➕ 新增活動／周邊'}</button>
        </div>
      </div>

      ${showAddEventForm ? `
        <div class="planner-box" style="margin-bottom:18px;">
          <h4 style="margin-bottom:10px;">➕ 手動新增活動情報或周邊（自動保存於本機）</h4>
          <div class="planner-form">
            <select id="eg_talent">${talentOpts}</select>
            <select id="eg_type">
              <option value="event">🎪 線下展覽／活動</option>
              <option value="goods">🛍️ 官方／聯名周邊</option>
              <option value="news">📰 其他情報</option>
            </select>
            <input type="text" id="eg_title" class="full-span" placeholder="活動或周邊標題（例：香港快閃店 / 誕生日紀念套組）">
            <input type="date" id="eg_end" title="結束／預購截止日期（選填）">
            <button class="primary" onclick="addCustomEvent()">儲存新增</button>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:10px;">
            <input type="text" id="eg_desc" placeholder="地點、時間或重點說明（選填）">
            <input type="text" id="eg_url" placeholder="官方網址或商店連結（選填，僅限 http/https）">
          </div>
        </div>` : ""}

      <div id="eventsGridArea"></div>
    `;
    renderEventsGridOnly();
  }
}

function getEventType(e) {
  if (e.type) return e.type;
  const cat = String(e.category || "");
  if (cat.includes("商店") || cat.includes("周邊")) return "goods";
  if (cat.includes("快訊") || cat.includes("新聞")) return "news";
  return "event";
}

function isEventEnded(e) {
  const today = getHKTodayStr(0);
  return !!(e.endDate && /^\d{4}-\d{2}-\d{2}$/.test(e.endDate) && e.endDate < today);
}

function toggleWishStatus(id, status) {
  if (wishlistMap[id] === status) delete wishlistMap[id];
  else wishlistMap[id] = status;
  localStorage.setItem(WISHLIST_KEY, JSON.stringify(wishlistMap));
  renderEventsGridOnly();
}

function addCustomEvent() {
  const title = document.getElementById("eg_title").value.trim();
  if (!title) { alert("請輸入活動或周邊標題！"); return; }
  const type = document.getElementById("eg_type").value;
  const endDate = document.getElementById("eg_end").value;
  customEvents.unshift({
    id: "ceg_" + Date.now(),
    isCustom: true,
    talentId: document.getElementById("eg_talent").value,
    type,
    category: type === "goods" ? "🛍️ 自訂周邊" : type === "event" ? "🎪 自訂活動" : "📰 自訂情報",
    date: endDate ? `截止／結束日：${endDate}` : "手動新增",
    endDate: endDate || "",
    title,
    desc: document.getElementById("eg_desc").value.trim() || "個人手動登錄之活動／周邊情報。",
    goodsSummary: "",
    url: safeUrl(document.getElementById("eg_url").value.trim())
  });
  localStorage.setItem(CUSTOM_EG_KEY, JSON.stringify(customEvents));
  showAddEventForm = false;
  renderTabContent();
}

function deleteCustomEvent(id) {
  customEvents = customEvents.filter(x => x.id !== id);
  localStorage.setItem(CUSTOM_EG_KEY, JSON.stringify(customEvents));
  renderEventsGridOnly();
}

function renderEventCard(e) {
  const t = getTalent(e.talentId);
  const wState = wishlistMap[e.id] || "";
  const href = safeUrl(e.url);
  const imgSrc = safeUrl(e.image);
  return `
    <div class="card">
      ${imgSrc ? `
        <a class="shop-img-wrap" href="${href || '#'}" target="_blank" rel="noopener noreferrer">
          <img src="${imgSrc}" loading="lazy" alt="product">
        </a>` : ""}
      <div class="card-body">
        <div class="card-header">
          <span class="tag" style="border-left:3px solid ${escapeHtml(t.color)}">${escapeHtml(t.name.split(" ")[0])}</span>
          <div style="display:flex; gap:6px; align-items:center;">
            <span class="badge">${escapeHtml(e.category)}</span>
            ${e.isCustom ? `<span style="cursor:pointer; color:var(--muted); font-size:0.8rem;" title="刪除" onclick="deleteCustomEvent('${escapeHtml(e.id)}')">✕</span>` : ""}
          </div>
        </div>
        <div class="card-title">${escapeHtml(e.title)}</div>
        <div class="meta">🗓️ ${escapeHtml(e.date)}</div>
        <p style="font-size:0.85rem; color:#cbd5e1;">${escapeHtml(e.desc)}</p>
        ${e.goodsSummary ? `<div class="goods-box">🛍️ <b>${escapeHtml(e.goodsSummary)}</b></div>` : ""}
        <div class="card-actions">
          <div style="display:flex; gap:6px;">
            <button class="wish-btn ${wState === 'want' ? 'want' : ''}" onclick="toggleWishStatus('${escapeHtml(e.id)}', 'want')">❤️ 想買</button>
            <button class="wish-btn ${wState === 'bought' ? 'bought' : ''}" onclick="toggleWishStatus('${escapeHtml(e.id)}', 'bought')">✅ 已預購</button>
          </div>
          ${href ? `<a class="link-btn" href="${href}" target="_blank" rel="noopener noreferrer">前往查看 ↗</a>` : ""}
        </div>
      </div>
    </div>
  `;
}

function renderEventsGridOnly() {
  const area = document.getElementById("eventsGridArea");
  if (!area) return;
  let list = filterByTalent([...customEvents, ...appData.eventsAndGoods], true);
  if (eventCatFilter === "wishlist") list = list.filter(e => wishlistMap[e.id] === "want" || wishlistMap[e.id] === "bought");
  else if (eventCatFilter !== "all") list = list.filter(e => getEventType(e) === eventCatFilter);

  if (eventSearchQuery.trim()) {
    const q = eventSearchQuery.trim().toLowerCase();
    list = list.filter(e =>
      String(e.title || "").toLowerCase().includes(q) ||
      String(e.desc || "").toLowerCase().includes(q) ||
      String(e.goodsSummary || "").toLowerCase().includes(q)
    );
  }

  const activeList = list.filter(e => !isEventEnded(e));
  const endedList = list.filter(e => isEventEnded(e));

  area.innerHTML = `
    <div style="font-size:0.84rem; color:var(--muted); margin-bottom:12px;">進行中／最新情報共 ${activeList.length} 筆${endedList.length ? `（另有 ${endedList.length} 筆已結束收納於下方）` : ""}</div>
    <div class="grid">
      ${activeList.length ? activeList.map(renderEventCard).join("") : `<p style="color:var(--muted);">目前篩選條件下尚無符合的活動或周邊資料。</p>`}
    </div>
    ${endedList.length ? `
      <details class="archived-events">
        <summary>📦 已結束的活動與過期周邊（共 ${endedList.length} 筆，點擊展開）</summary>
        <div class="grid">${endedList.map(renderEventCard).join("")}</div>
      </details>` : ""}
  `;
}

function renderClipsGridOnly() {
  const area = document.getElementById("clipsGridArea");
  if (!area) return;
  let list = filterByTalent(appData.clips, true);
  if (clipLangFilter !== "all") list = list.filter(c => c.lang === clipLangFilter);
  if (clipFormatFilter === "long") list = list.filter(c => !c.isShort);
  if (clipFormatFilter === "short") list = list.filter(c => c.isShort);
  if (sourceStreamFilter !== "all") list = list.filter(c => c.sourceStreamId === sourceStreamFilter);
  if (clipSearchQuery.trim()) {
    const q = clipSearchQuery.trim().toLowerCase();
    list = list.filter(c => String(c.title || "").toLowerCase().includes(q) || String(c.clipper || "").toLowerCase().includes(q));
  }

  const shownList = list.slice(0, clipVisibleCount);
  const remainCount = Math.max(0, list.length - shownList.length);

  area.innerHTML = `
    <div style="font-size:0.84rem; color:var(--muted); margin-bottom:12px;">共找到 ${list.length} 筆精華（目前顯示 ${shownList.length} 筆）</div>
    <div class="grid">
      ${shownList.length ? shownList.map(c => {
        const t = getTalent(c.talentId);
        const href = safeUrl(c.url);
        const vid = extractYTId(href);
        const thumb = vid ? `https://i.ytimg.com/vi/${vid}/mqdefault.jpg` : "";
        const src = appData.streams.find(s => s.id === c.sourceStreamId);
        return `
          <div class="card">
            ${thumb ? `
              <a class="thumb-wrap" href="${href}" target="_blank" rel="noopener noreferrer">
                <img src="${thumb}" loading="lazy" alt="clip">
                <span class="badge thumb-badge" style="background:rgba(15,17,23,0.85)">${c.lang === '繁中精華' ? '🇹🇼 繁中' : '🇯🇵 日文'}${c.isShort ? ' · Shorts' : ''}</span>
                <span class="thumb-dur">${escapeHtml(c.duration || "")}</span>
              </a>` : ""}
            <div class="card-body">
              <div class="card-header">
                <span class="tag" style="border-left:3px solid ${escapeHtml(t.color)}">${escapeHtml(t.name.split(" ")[0])}</span>
                <span class="meta">${escapeHtml(c.time ? String(c.time).slice(5,16) : "")}</span>
              </div>
              <div class="card-title" title="${escapeHtml(c.title)}">${escapeHtml(c.title)}</div>
              <div class="meta"><span>✂️ ${escapeHtml(c.clipper)}</span></div>
              <div class="card-actions">
                ${src ? `<button onclick="lookupClipsFromStream('${escapeHtml(src.id)}')">🔗 同元配信</button>` : "<span></span>"}
                ${href ? `<a class="link-btn" href="${href}" target="_blank" rel="noopener noreferrer">觀看精華 ↗</a>` : ""}
              </div>
            </div>
          </div>
        `;
      }).join("") : `<p style="color:var(--muted);">找不到符合條件的精華影片，請嘗試更換搜尋關鍵字或篩選條件。</p>`}
    </div>
    ${remainCount > 0 ? `<div class="load-more-wrap"><button class="primary" onclick="clipVisibleCount += 24; renderClipsGridOnly()">⬇️ 載入更多精華（尚餘 ${remainCount} 筆）</button></div>` : ""}
  `;
}

async function loadCloudData(manual = false) {
  const textEl = document.getElementById("syncText");
  if (manual) textEl.textContent = "⏳ 正在從 GitHub 雲端讀取最新 data.json...";
  try {
    const res = await fetch(`./data.json?t=${Date.now()}`);
    if (!res.ok) throw new Error("HTTP " + res.status);
    const cloud = await res.json();
    if (cloud && Array.isArray(cloud.streams)) {
      appData.lastUpdated = String(cloud.lastUpdated || "").replace("台灣", "香港");
      appData.syncStats = cloud.syncStats || {};
      appData.talents = cloud.talents || appData.talents;
      appData.streams = cloud.streams;
      appData.clips = cloud.clips || [];
      appData.eventsAndGoods = cloud.eventsAndGoods || [];
      localStorage.setItem(STORAGE_KEY, JSON.stringify(appData));
      lastSyncSuccessMs = Date.now();
      lastSyncFailed = false;
      renderAll();
      updateSyncBanner();
      return;
    }
    throw new Error("Invalid data.json structure");
  } catch (err) {
    lastSyncFailed = true;
    updateSyncBanner();
  }
}

// --- 5. 安全備份匯出與匯入預覽／合併／覆蓋／快照 ---
function exportJSON() {
  const payload = { version: "6.4", exportedAt: new Date().toISOString(), customSchedule, wishlistMap, customEvents, reminderCfg };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `holopulse_v6_backup_${getHKTodayStr(0)}.json`;
  a.click();
}

function validateBackupSchema(obj) {
  if (!obj || typeof obj !== "object") return "檔案內容不是合法的 JSON 物件。";
  const hasAny = ("customSchedule" in obj) || ("wishlistMap" in obj) || ("customEvents" in obj) || ("appData" in obj);
  if (!hasAny) return "缺少 HoloPulse 備份欄位（customSchedule / wishlistMap / customEvents）。";
  if (obj.customSchedule !== undefined && !Array.isArray(obj.customSchedule)) return "customSchedule 格式必須為陣列。";
  if (obj.customEvents !== undefined && !Array.isArray(obj.customEvents)) return "customEvents 格式必須為陣列。";
  if (obj.wishlistMap !== undefined && (typeof obj.wishlistMap !== "object" || Array.isArray(obj.wishlistMap))) return "wishlistMap 格式必須為物件。";
  return null;
}

function handleImportFile(event) {
  const file = event.target.files[0];
  event.target.value = "";
  if (!file) return;
  const reader = new FileReader();
  reader.onload = e => {
    try {
      const parsed = JSON.parse(e.target.result);
      const errMsg = validateBackupSchema(parsed);
      if (errMsg) { alert("❌ 備份檔驗證失敗：" + errMsg); return; }
      pendingImportData = parsed;
      const scLen = (parsed.customSchedule || []).length;
      const wlLen = Object.keys(parsed.wishlistMap || {}).length;
      const ceLen = (parsed.customEvents || []).length;
      document.getElementById("importPreviewBox").innerHTML = `
        <div>🗓️ 手動班表行程：<b>${scLen}</b> 筆</div>
        <div>❤️ 願望／已預購標記：<b>${wlLen}</b> 筆</div>
        <div>🎪 自訂活動／周邊：<b>${ceLen}</b> 筆</div>
      `;
      document.getElementById("importModal").classList.add("open");
    } catch (err) {
      alert("❌ JSON 解析失敗，請確認檔案未損毀。");
    }
  };
  reader.readAsText(file);
}

function closeImportModal() {
  pendingImportData = null;
  document.getElementById("importModal").classList.remove("open");
}

function confirmImportRestore() {
  if (!pendingImportData) return;
  const mode = document.querySelector('input[name="importMode"]:checked')?.value || "merge";

  // 自動建立還原前快照
  localStorage.setItem(SNAPSHOT_KEY, JSON.stringify({ customSchedule, wishlistMap, customEvents, reminderCfg }));
  document.getElementById("undoRestoreBtn").style.display = "inline-block";

  if (mode === "overwrite") {
    if (pendingImportData.customSchedule) customSchedule = pendingImportData.customSchedule;
    if (pendingImportData.wishlistMap) wishlistMap = pendingImportData.wishlistMap;
    if (pendingImportData.customEvents) customEvents = pendingImportData.customEvents;
  } else {
    // 合併模式：依 id 去重合併
    const scIds = new Set(customSchedule.map(x => x.id));
    (pendingImportData.customSchedule || []).forEach(x => { if (!scIds.has(x.id)) customSchedule.push(x); });
    wishlistMap = { ...wishlistMap, ...(pendingImportData.wishlistMap || {}) };
    const ceIds = new Set(customEvents.map(x => x.id));
    (pendingImportData.customEvents || []).forEach(x => { if (!ceIds.has(x.id)) customEvents.push(x); });
  }

  localStorage.setItem(PLANNER_KEY, JSON.stringify(customSchedule));
  localStorage.setItem(WISHLIST_KEY, JSON.stringify(wishlistMap));
  localStorage.setItem(CUSTOM_EG_KEY, JSON.stringify(customEvents));
  closeImportModal();
  renderAll();
  alert(`✅ 已以「${mode === 'merge' ? '合併' : '覆蓋'}模式」完成還原！（如需反悔，可點右上角「↩️ 復原還原前快照」）`);
}

function undoLastRestore() {
  const snapRaw = localStorage.getItem(SNAPSHOT_KEY);
  if (!snapRaw) { alert("目前沒有可用的還原前快照。"); return; }
  const snap = JSON.parse(snapRaw);
  customSchedule = snap.customSchedule || [];
  wishlistMap = snap.wishlistMap || {};
  customEvents = snap.customEvents || [];
  localStorage.setItem(PLANNER_KEY, JSON.stringify(customSchedule));
  localStorage.setItem(WISHLIST_KEY, JSON.stringify(wishlistMap));
  localStorage.setItem(CUSTOM_EG_KEY, JSON.stringify(customEvents));
  document.getElementById("undoRestoreBtn").style.display = "none";
  renderAll();
  alert("↩️ 已復原至上次還原前的狀態！");
}

function renderAll() {
  renderTalentBar();
  renderProfileBanner();
  renderTabContent();
}

if (localStorage.getItem(SNAPSHOT_KEY)) {
  document.getElementById("undoRestoreBtn").style.display = "inline-block";
}
renderAll();
updateSyncBanner();
loadCloudData(false);

// 每 10 分鐘背景重載雲端資料、每 1 分鐘更新同步新鮮度、每 30 秒檢查開播提醒
setInterval(() => loadCloudData(false), 10 * 60 * 1000);
setInterval(() => updateSyncBanner(), 60 * 1000);
setInterval(() => checkUpcomingReminders(), 30 * 1000);
</script>
</body>
</html>
