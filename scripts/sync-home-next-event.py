"""ホーム（index.html）の「次回」2か所と「過去回の資料」直近3回を
data/config/upcoming-event.json / data/config/links-index.json から冪等に書き換える。

対象:
  - ヒーロー下の「次回」タイトル＋ボタン（<!-- NEXT_EVENT_HERO:START/END -->）
  - 「次回講座（PA45）」カード（<!-- NEXT_EVENT_CARD:START/END -->）
  - 過去回の資料 直近3回＋「すべての回を見る」ボタン（<!-- BACKNUMBER:START/END -->）
  - ヒーロー直下の「このサイトで見られる記録」の一覧（<!-- RECORDS:START/END -->）。件数はデータから数える
  - ヒーローの実績（開催回数・累計参加者・平均理解度）を data/insights.json から
  - 参加する（sessions/index.html）の「次回講座」カード（<div class="next-event">）
  - achievements/insights/index.html の description / og / twitter の数字を data/insights.json から

upcoming-event.json を次回へ進めればホームも追従する。
PA45 以外の講座は data/config/other-events.json に足すと、開催日が近いほうが「次回」に出る。
空（{}）・開催日が過ぎている・キーが欠けている場合も落ちずに「準備中」表示にする。
夜間ジョブ（nightly-site-refresh.ps1）と GitHub Actions（post-event-auto.yml）から呼ばれる。
使い方: python scripts/sync-home-next-event.py
"""
import json
import re
import subprocess
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html import escape as html_escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
UPCOMING = ROOT / "data" / "config" / "upcoming-event.json"
LINKS_INDEX = ROOT / "data" / "config" / "links-index.json"
INSIGHTS = ROOT / "data" / "insights.json"
OTHER_EVENTS = ROOT / "data" / "config" / "other-events.json"
SESSIONS_PAGE = ROOT / "sessions" / "index.html"
INSIGHTS_PAGE = ROOT / "achievements" / "insights" / "index.html"
CONNPASS_GROUP = "https://powerautomate-create.connpass.com/"
WEEKDAYS = "月火水木金土日"


def today_jst() -> date:
    # GitHub Actions は UTC で動くので JST に寄せる
    return datetime.now(timezone(timedelta(hours=9))).date()


def tracked(path: str) -> bool:
    r = subprocess.run(["git", "ls-files", "--error-unmatch", path], cwd=ROOT,
                       capture_output=True)
    return r.returncode == 0


def load_pa45() -> dict | None:
    """表示に使える次回の PA45 を返す。無い・終わっている場合は None。"""
    try:
        ev = json.loads(UPCOMING.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    if not ev.get("vol"):
        return None
    d = None
    try:
        d = date.fromisoformat(str(ev.get("date_iso", "")))
    except ValueError:
        pass
    if d and d < today_jst():
        return None  # 開催日を過ぎた回は「次回」に出さない
    vol = ev["vol"]
    url = ev.get("connpass_url") or (
        f"{CONNPASS_GROUP}event/{ev['event_id']}/" if ev.get("event_id") else CONNPASS_GROUP)
    time = ev.get("time", "20:15")
    out = {
        "vol": vol,
        "date": d,
        "url": url,
        "time": time,
        "time_range": ev.get("time_range", f"{time}〜21:00"),
        "description": ev.get("description") or ev.get("theme", ""),
        "title": ev.get("title") or f"PA45 第{vol}回：{ev.get('theme', '')}".rstrip("："),
    }
    if d:
        out["date_label"] = ev.get("date_label") or f"{d.month}月{d.day}日（{WEEKDAYS[d.weekday()]}）"
        out["weekday"] = ev.get("weekday") or WEEKDAYS[d.weekday()]
    else:
        out["date_label"] = (ev.get("date_label") or ev.get("date") or "日程調整中") + " "
    return out


def load_other() -> dict | None:
    """PA45 以外の講座（data/config/other-events.json）のうち、これから開く一番近いもの。"""
    try:
        rows = json.loads(OTHER_EVENTS.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    rows = sorted((r for r in rows if r.get("date_iso", "") >= today_jst().isoformat()), key=lambda r: r["date_iso"])
    if not rows:
        return None
    r = rows[0]
    d = date.fromisoformat(r["date_iso"])
    w = WEEKDAYS[d.weekday()]
    return {"vol": None, "date": d, "url": r["connpass_url"], "time": r["time"], "time_range": r["time_range"],
            "title": r["title"], "description": r.get("description", ""), "label": r.get("label", ""),
            "date_label": f"{d.month}月{d.day}日（{w}）", "weekday": w}


def load_upcoming() -> dict | None:
    """PA45 とそれ以外の講座のうち、開催日が近いほう。日付が決まっていない PA45 は後に回す。"""
    evs = [e for e in (load_pa45(), load_other()) if e]
    return min(evs, key=lambda e: e["date"] or date.max) if evs else None


def past_sessions(ev: dict | None) -> list:
    rows = json.loads(LINKS_INDEX.read_text(encoding="utf-8"))
    today = today_jst().isoformat()
    return sorted((r for r in rows
                   if r.get("date", "9999") <= today and (not (ev and ev["vol"]) or r["vol"] < ev["vol"])),
                  key=lambda r: r["vol"], reverse=True)


def hero_block(ev: dict | None) -> str:
    lines = ['<!-- NEXT_EVENT_HERO:START -->']
    if ev:
        vol = ev["vol"]
        lines += [
            f'          <div class="hero-next-title">{ev["date_label"]}{ev["time"]} ── {html_escape(ev["title"])}</div>',
            '          <div class="hero-next-actions">',
            f'            <a href="{ev["url"]}" target="_blank" rel="noopener" class="btn-small">connpass で参加登録する →</a>',
        ]
        if vol and tracked(f"slides/vol-{vol}/index.html"):
            lines.append(
                f'            <a href="https://haru-powerplatform.github.io/pa45/slides/vol-{vol}/" target="_blank" rel="noopener" class="btn-small btn-small-ghost">📄 第{vol}回の解説スライドを開く →</a>')
    else:
        lines += [
            '          <div class="hero-next-title">次回の日程は準備中です（毎週木曜 20:15〜開催）</div>',
            '          <div class="hero-next-actions">',
            f'            <a href="{CONNPASS_GROUP}" target="_blank" rel="noopener" class="btn-small">connpass グループをフォローする →</a>',
        ]
    lines += ['          </div>', '          <!-- NEXT_EVENT_HERO:END -->']
    return "\n".join(lines)


def card_block(ev: dict | None, past: list) -> str:
    lines = ['<!-- NEXT_EVENT_CARD:START -->']
    if ev:
        d = ev["date"]
        day, mon = (str(d.day), f"{d.month}月") if d else ("─", "調整中")
        when = f"{d.year}年{d.month}月{d.day}日（{ev['weekday']}）" if d else "日程調整中 "
        lines += [
            f'    <a href="{ev["url"]}" target="_blank" rel="noopener" class="card event-card" style="display:flex;">',
            '      <div class="event-date-box">',
            f'        <div class="event-day">{day}</div>',
            f'        <div class="event-mon">{mon}</div>',
            '      </div>',
            '      <div class="event-info">',
            f'        <div class="event-title">{html_escape(ev["title"])}</div>',
            f'        <div class="event-meta">{when}{ev["time_range"]} · オンライン · 無料</div>',
            '      </div>',
            '      <span class="event-badge">受付中</span>',
        ]
    else:
        lines += [
            f'    <a href="{CONNPASS_GROUP}" target="_blank" rel="noopener" class="card event-card" style="display:flex;">',
            '      <div class="event-date-box">',
            '        <div class="event-day">木</div>',
            '        <div class="event-mon">毎週</div>',
            '      </div>',
            '      <div class="event-info">',
            '        <div class="event-title">次回の日程は準備中です</div>',
            '        <div class="event-meta">毎週木曜 20:15〜21:00 · オンライン · 無料 · connpass で告知します</div>',
            '      </div>',
            '      <span class="event-badge">準備中</span>',
        ]
    lines += [
        '      <span style="font-size:18px;color:var(--c-hint);margin-left:4px;">›</span>',
        '    </a>',
    ]
    btns = []
    if past:
        prev = past[0]["vol"]
        if tracked(f"slides/vol-{prev}/index.html"):
            btns.append(f'      <a href="slides/vol-{prev}/" target="_blank" rel="noopener" style="font-size:12px;font-weight:600;background:var(--c-blue-bg);color:var(--c-blue-text);padding:7px 14px;border-radius:8px;">📄 前回（第{prev}回）のスライド</a>')
        if tracked(f"slides/vol-{prev}/links.html"):
            btns.append(f'      <a href="slides/vol-{prev}/links.html" target="_blank" rel="noopener" style="font-size:12px;font-weight:600;border:1px solid rgba(42,125,212,.35);color:var(--c-blue-mid);padding:7px 14px;border-radius:8px;">📎 資料リンク集</a>')
    if btns:
        lines += ['    <div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap;">', *btns, '    </div>']
    lines.append('    <!-- NEXT_EVENT_CARD:END -->')
    return "\n".join(lines)


def backnumber_block(past: list) -> str:
    """開催済みの直近3回カード＋「すべての回を見る」大ボタン。"""
    lines = ['<!-- BACKNUMBER:START -->',
             '    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;" class="backnumber-grid">']
    for r in past[:3]:
        v = r["vol"]
        btns = []
        if tracked(f"slides/vol-{v}/index.html"):
            btns.append(f'          <a href="slides/vol-{v}/" target="_blank" rel="noopener" style="flex:1;text-align:center;font-size:12px;font-weight:600;background:var(--c-blue-bg);color:var(--c-blue-text);padding:7px 4px;border-radius:8px;">📄 スライド</a>')
        if tracked(f"slides/vol-{v}/links.html"):
            btns.append(f'          <a href="slides/vol-{v}/links.html" target="_blank" rel="noopener" style="flex:1;text-align:center;font-size:12px;font-weight:600;border:1px solid rgba(42,125,212,.35);color:var(--c-blue-mid);padding:7px 4px;border-radius:8px;">📎 資料</a>')
        lines += [
            '',
            '      <div class="card" style="padding:16px;display:flex;flex-direction:column;gap:6px;">',
            f'        <span style="align-self:flex-start;font-size:11px;font-weight:700;color:#fff;background:var(--c-blue-mid);padding:2px 9px;border-radius:20px;">Vol.{v}</span>',
            f'        <div style="font-size:13px;font-weight:700;line-height:1.5;">{html_escape(r["title"])}</div>',
            f'        <div style="font-size:11px;color:var(--c-hint);">{r["date"]}</div>',
            '        <div style="display:flex;gap:8px;margin-top:auto;padding-top:8px;">',
            *btns,
            '        </div>',
            '      </div>',
        ]
    last = past[0]["vol"] if past else 1
    lines += [
        '',
        '    </div>',
        '    <a href="sessions/#archive" class="all-sessions-cta">',
        f'      <span>📚 第1回〜第{last}回 すべての回を見る<small>全{len(past)}回ぶんの解説スライド・サンプルフロー・録画</small></span>',
        '      <span class="arrow">→</span>',
        '    </a>',
        '    <!-- BACKNUMBER:END -->',
    ]
    return "\n".join(lines)


def sync_hero_stats(html: str) -> str:
    """ヒーローの実績3つを insights.json の集計に合わせる（手書きのまま古くなるのを防ぐ）。"""
    try:
        s = json.loads(INSIGHTS.read_text(encoding="utf-8"))["summary"]
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        return html
    vals = {"PA45開催": f"{s['sessions']}回", "累計参加者": f"{s['participants_total']}名+",
            "平均理解度": f"{round(s['understanding_avg'])}%"}
    for label, v in vals.items():
        html = re.sub(rf'(<div class="hero-stat-n">)[^<]*(</div>\s*<div class="hero-stat-l">{label}</div>)',
                      lambda m: m.group(1) + v + m.group(2), html, count=1)
    # 共有カード・検索用の説明文（og:description / twitter:description / description）の「N回でのべP名が参加」も合わせる
    html = re.sub(r"\d+回でのべ[\d,]+名が参加", f"{s['sessions']}回でのべ{s['participants_total']:,}名が参加", html)
    return html


def blog_total(html: str) -> int | None:
    """公開中のブログ本数。取れないときは、いま載っている数字を残す。"""
    try:
        req = urllib.request.Request(
            "https://www.automate136.com/wp-json/wp/v2/posts?per_page=1&status=publish&_fields=id",
            headers={"User-Agent": "pa45-home-records"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return int(r.headers["X-WP-Total"])
    except Exception as e:
        print("ブログ本数: 前の値のまま", e)
        m = re.search(r'data-rec="blog">(\d+)本', html)
        return int(m.group(1)) if m else None


def records_block(html: str) -> str:
    """トップの入口一覧。何がどこに何件あるかを、データから数えて並べる。"""
    ins = json.loads(INSIGHTS.read_text(encoding="utf-8"))
    s = ins["summary"]
    comments = sum(x.get("comments") or 0 for x in ins["sessions"])
    ab = [json.loads(f.read_text(encoding="utf-8"))
          for f in sorted((ROOT / "data" / "surveys").glob("ab730-[0-9]*.json"))]
    flows = len({f["vol"] for f in json.loads((ROOT / "data" / "flows.json").read_text(encoding="utf-8"))})
    m = re.search(r"目次（全(\d+)本）", (ROOT / "slides" / "index.html").read_text(encoding="utf-8"))
    tips = m.group(1) if m else ""
    events = 0
    for f in (ROOT / "data" / "activities").glob("*.json"):
        a = json.loads(f.read_text(encoding="utf-8"))
        if a.get("type") == "Event" and a.get("public", True) and a.get("date", "") <= today_jst().isoformat():
            events += 1
    blog = blog_total(html)
    items = [
        ("slides/links.html", "sessions", "講座の資料", f"{s['sessions']}回ぶん", "各回のスライドと配布ファイル", "Session slides and files"),
        ("achievements/survey.html", "survey", "アンケート結果", f"{s['responses_total']}件", f"毎回の評価と、感想{comments}件", "Survey results and comments"),
        ("videos/", "videos", "講座の録画", f"{s['archive_videos']}本", "YouTube で見られる45分の録画", "Session recordings"),
        ("flows/", "flows", "完成フロー", f"{flows}回ぶん", "取り込んで使える ZIP ファイル", "Importable flow packages"),
        ("https://www.automate136.com", "blog", "ブログ記事", f"{blog}本" if blog else "", "作り方とつまずきの記録", "Blog posts"),
        ("slides/", "tips", "図解 Tips", f"{tips}本" if tips else "", "1テーマずつ図解にまとめた一覧", "Illustrated tips"),
        ("achievements/#ab730", "ab730", "AB-730 勉強会", f"{len(ab)}回", f"試験対策。アンケート{sum(x['total_responses'] for x in ab)}件", "Copilot certification study group"),
        ("achievements/#log", "events", "登壇・運営", f"{events}件", "社外イベントと活動の記録", "Talks and community events"),
    ]
    lines = ["<!-- RECORDS:START -->", '    <div class="rec-grid">']
    for href, key, label, n, desc, en in items:
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        lines += [
            f'      <a href="{href}"{ext} class="rec-item">',
            f'        <span class="rec-top"><span class="rec-label">{label}</span><span class="rec-n" data-rec="{key}">{n}</span></span>',
            f'        <span class="rec-desc">{desc}</span>',
            f'        <span class="rec-en" lang="en">{en}</span>',
            '      </a>',
        ]
    lines += ['    </div>', '    <!-- RECORDS:END -->']
    return "\n".join(lines)


def replace(html: str, name: str, block: str) -> str:
    pat = re.compile(rf"<!-- {name}:START -->.*?<!-- {name}:END -->", re.S)
    if not pat.search(html):
        sys.exit(f"index.html に {name} のマーカーが無い")
    return pat.sub(lambda _: block, html, count=1)


def sync_insights_meta() -> None:
    """数字で見るPA45 の共有カード・検索用説明文（meta）を insights.json の集計に合わせる。"""
    try:
        s = json.loads(INSIGHTS.read_text(encoding="utf-8"))["summary"]
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        return
    n, p, r = s["sessions"], s["participants_total"], s["responses_total"]
    u, f = s["understanding_avg"], s["usefulness_avg"]
    desc = {
        "description": f"PA45（Power Automate 45）{n}回・のべ{p}名の開催データ。参加者数の推移、理解度{u}%・役立ち度{f}%（アンケート{r}件）、全{n}回のテーマ一覧を公開しています。",
        "og:description": f"毎週木曜45分のPower Automateハンズオン。{n}回でのべ{p}名、アンケート{r}件で理解度{u}%・役立ち度{f}%。参加者数の推移と全{n}回のテーマを公開しています。",
        "twitter:description": f"{n}回でのべ{p}名、アンケート{r}件で理解度{u}%・役立ち度{f}%。参加者数の推移と全{n}回のテーマを公開しています。",
    }
    raw = INSIGHTS_PAGE.read_bytes()
    html = raw.decode("utf-8")
    new = html
    for key, text in desc.items():
        attr = "property" if key.startswith("og:") else "name"
        new = re.sub(rf'(<meta {attr}="{re.escape(key)}" content=")[^"]*(")',
                     lambda m: m.group(1) + text + m.group(2), new, count=1)
    if new != html:
        INSIGHTS_PAGE.write_bytes(new.encode("utf-8"))
        print(f"数字で見るPA45 meta: {n}回・{p}名・理解度{u}% に更新")


def sync_about_meta() -> None:
    """About の共有カード・検索用説明文の「N回でのべP名が参加」を insights.json の集計に合わせる。"""
    try:
        s = json.loads(INSIGHTS.read_text(encoding="utf-8"))["summary"]
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        return
    about = ROOT / "about" / "index.html"
    if not about.exists():
        return
    html = about.read_bytes().decode("utf-8")
    new = re.sub(r"\d+回でのべ[\d,]+名が参加", f"{s['sessions']}回でのべ{s['participants_total']:,}名が参加", html)
    if new != html:
        about.write_bytes(new.encode("utf-8"))
        print(f"About meta: {s['sessions']}回・のべ{s['participants_total']:,}名 に更新")


def sync_sessions_next(ev: dict | None) -> None:
    """参加するページの「次回講座」。開催日を過ぎたら、ホームと同じ「準備中」にする。"""
    if ev:
        label, when, title = "Next Session", f'{ev["date_label"].strip()} {ev["time"]} 開催', ev["title"]
        desc, url, btn = ev["description"], ev["url"], "connpassで参加登録する →"
    else:
        label, when, title = "Next Session — 準備中", "次回の日程は準備中です", "毎週木曜 20:15〜21:00 に開催しています"
        desc, url, btn = "日程が決まったら、connpass とこのページでお知らせします。", CONNPASS_GROUP, "connpassグループをフォローする →"
    block = f"""<div class="next-event">
  <div class="next-label">{label}</div>
  <div class="next-date">{when}</div>
  <div class="next-title">{html_escape(title)}</div>
  <div class="next-meta">オンライン（Microsoft Teams）· 約45分 · 無料</div>
  <p>{html_escape(desc)}</p>
  <a href="{url}" class="btn-connpass">
    {btn}
  </a>
</div>"""
    raw = SESSIONS_PAGE.read_bytes().decode("utf-8")
    html = raw.replace("\r\n", "\n")
    new, n = re.subn(r'<div class="next-event">.*?</a>\s*</div>', lambda _: block, html, count=1, flags=re.S)
    if not n:
        print("参加するページ: 次回講座のカードが見つからない")
        return
    if new != html:
        SESSIONS_PAGE.write_bytes((new.replace("\n", "\r\n") if "\r\n" in raw else new).encode("utf-8"))
        print(f"参加するページ 次回講座: {when} に更新")


def main():
    sync_insights_meta()
    sync_about_meta()
    ev = load_upcoming()
    sync_sessions_next(ev)
    past = past_sessions(ev)
    raw = INDEX.read_bytes()
    crlf = b"\r\n" in raw
    html = raw.decode("utf-8").replace("\r\n", "\n")
    new = replace(html, "NEXT_EVENT_HERO", hero_block(ev))
    new = replace(new, "NEXT_EVENT_CARD", card_block(ev, past))
    new = replace(new, "BACKNUMBER", backnumber_block(past))
    new = replace(new, "RECORDS", records_block(new))
    new = sync_hero_stats(new)
    label = ev["title"] if ev else "準備中"
    if new == html:
        print(f"ホーム次回欄: 変更なし（{label}）")
        return
    if crlf:
        new = new.replace("\n", "\r\n")
    INDEX.write_bytes(new.encode("utf-8"))
    print(f"ホーム次回欄: {label} に更新")


if __name__ == "__main__":
    main()
