"""
AB-730 勉強会のアンケート結果を、回答 Excel から作り直す（毎週の予約タスク ab730-survey-weekly から呼ぶ）。

  python scripts/update-ab730-surveys.py            # 全回を作り直す（変わった回だけ書き込む）
  python scripts/update-ab730-surveys.py --dry-run  # 書き込まずに差分だけ出す

やること
  1. OneDrive の回答 Excel（第1回＝「AB-730 勉強会 アンケート.xlsx」、第N回＝「…（第N回）.xlsx」）を読む
  2. data/surveys/ab730-NN.json を作り直す
     - 同じメールアドレスの重複回答は、あとの回答だけを数える
     - 職場の困りごとの設問は読まない
     - 載せない感想は data/surveys/exclude-ab730.json に「本文のハッシュ」で持つ（本文は公開リポに置かない）
  3. next（次の回の案内）を決める：data/announce-events.json の AB-730 の回のうち、開催日が今日以降で、
     connpass の公開ページが 200 で開くいちばん早い回（下書きの回は 404 なので選ばれない）
  4. 変わった回の結果ページと OGP、実績ページの AB-730 の枠を作り直す
  5. 前回の JSON に無かった新しい感想を、最後に一覧で出す（公開前に人が見るため）

回答 Excel は会社の OneDrive にあるので GitHub Actions では動かせない。この PC の予約タスクで回す。
git の commit・push はこのスクリプトではしない。
"""

import argparse
import collections
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
SURVEY = ROOT / "data" / "surveys"
EXCLUDE = SURVEY / "exclude-ab730.json"
ANNOUNCE = ROOT / "data" / "announce-events.json"
ACH = ROOT / "achievements" / "index.html"
ONEDRIVE = Path.home() / "OneDrive - Mazda"

Q_UND = "今日の内容は理解しやすかったですか？"
Q_USE = "今日の学びは、試験勉強や業務に役立ちそうですか？"
Q_EXAM = "AB-730 の受験予定を教えてください"
Q_COMMENT = "今日の勉強会の感想・コメントをお願いします"
EXAM_ORDER = ["1か月以内に受験する", "3か月以内に受験する", "時期は未定", "受験の予定はない", "受験済み"]
WD = ["月", "火", "水", "木", "金", "土", "日"]


def norm(t):
    return re.sub(r"\s+", " ", (t or "").strip())


def h(t):
    return hashlib.sha256(norm(t).encode("utf-8")).hexdigest()[:16]


def find_excels():
    """{回: Path}。第1回はファイル名に回が無い。"""
    out = {}
    for f in ONEDRIVE.glob("AB-730 勉強会 アンケート*.xlsx"):
        m = re.search(r"第(\d+)回", f.name)
        out[int(m.group(1)) if m else 1] = f
    return dict(sorted(out.items()))


def local_copy(src: Path) -> Path:
    """OneDrive のクラウドだけのファイルは、手元に落としてから読む。"""
    subprocess.run(["attrib", "+P", str(src)], capture_output=True)
    dst = Path(tempfile.mkdtemp(prefix="ab730-")) / f"r.xlsx"
    for _ in range(12):
        try:
            shutil.copyfile(src, dst)
            return dst
        except OSError:
            time.sleep(10)
    raise RuntimeError(f"OneDrive のファイルを手元に落とせませんでした: {src.name}")


def read_rows(path):
    rows = list(openpyxl.load_workbook(path, read_only=True).active.iter_rows(values_only=True))
    hdr = {k: i for i, k in enumerate(rows[0])}
    recs = [{k: r[i] for k, i in hdr.items()} for r in rows[1:] if r and r[0] is not None]
    # 同じメールアドレスの重複回答は、あとの回答だけを数える
    last = {}
    for r in sorted(recs, key=lambda r: r.get("完了時刻") or 0):
        key = str(r.get("メールアドレス") or r.get("メール") or f"id{r.get('Id')}").strip().lower()
        last[key] = r
    return len(recs), sorted(last.values(), key=lambda r: r.get("完了時刻") or 0)


def star(rows, q):
    v = [r[q] for r in rows if isinstance(r.get(q), (int, float))]
    c = collections.Counter(v)
    avg = sum(v) / len(v)
    return {"dist": {f"★{s}": c.get(s, 0) for s in (5, 4, 3, 2, 1)}, "avg": round(avg, 2),
            "pct": round(avg / 5 * 100, 1), "top2_pct": round((c.get(5, 0) + c.get(4, 0)) / len(v) * 100, 1),
            "answered": len(v)}


def ab730_events():
    d = json.loads(ANNOUNCE.read_text(encoding="utf-8"))
    return {e["vol"]: e for e in d["events"] if e.get("series") == "ab730"}


def md(date_iso):
    y, m, d = map(int, date_iso.split("-"))
    return f"{m}/{d}（{WD[dt.date(y, m, d).weekday()]}）"


def is_public(url):
    eid = re.search(r"/event/(\d+)/", url).group(1)
    req = urllib.request.Request(f"https://connpass.com/event/{eid}/", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200
    except Exception:
        return False


def pick_next(events, today):
    for v, e in sorted(events.items(), key=lambda kv: kv[1]["date"]):
        if e["date"] >= today and is_public(e["connpass_url"]):
            return {"label": f"第{v}回", "date": f"{md(e['date'])}20:15〜21:00", "url": e["connpass_url"]}
    return None


def build_round(n, path, old, excl, events):
    raw, rows = read_rows(local_copy(path))
    ex = excl.get(str(n), {})
    drop, replace = set(ex.get("drop", [])), ex.get("replace", {})
    comments, n_drop = [], 0
    for r in rows:
        t = (r.get(Q_COMMENT) or "").strip()
        if not t:
            continue
        k = h(t)
        if k in drop:
            n_drop += 1
            continue
        comments.append(replace.get(k, t))
    ec = collections.Counter(r[Q_EXAM] for r in rows if r.get(Q_EXAM))
    date = (old or {}).get("date") or events.get(n, {}).get("date", "")
    note = f"氏名・メールと、個人が分かる感想・質問（{n_drop}件）は載せない。職場の困りごとの設問は載せない"
    if raw > len(rows):
        note += f"。同じメールアドレスの重複回答（{raw - len(rows)}件）は、あとの回答だけを数える"
    return {
        "event": "AB-730 勉強会", "round": n, "date": date, "title": f"AB-730 勉強会 第{n}回",
        "total_responses": len(rows), "understanding": star(rows, Q_UND), "usefulness": star(rows, Q_USE),
        "exam_plan": {k: ec.get(k, 0) for k in EXAM_ORDER}, "comments": comments,
        "excluded_note": note, "next": (old or {}).get("next"),
    }


# 実績ページ（achievements/index.html）の AB-730 の枠。目印のあいだだけを書き換える
CARD = ('      <a href="insights/ab730-{nn}.html" style="display:block;background:var(--c-surface);border-radius:var(--radius-md);box-shadow:var(--shadow-card);padding:16px 18px;text-decoration:none;">\n'
        '        <div style="font-size:14px;font-weight:700;color:var(--c-text);margin-bottom:6px;">📊 第{n}回（{date}）アンケート結果</div>\n'
        '        <div style="font-size:12px;color:var(--c-muted);line-height:1.65;">回答{res}件。理解しやすかった{und}%、役立ちそう{use}%。受験予定と参加者の感想。</div>\n'
        '        <span style="font-size:11px;color:var(--c-blue-mid);margin-top:10px;display:block;">結果を見る →</span>\n'
        '      </a>\n')
NEXT = ('      <a href="{url}" target="_blank" rel="noopener" style="display:block;background:#fff7ed;border:2px solid #fb923c;border-radius:var(--radius-md);padding:16px 18px;text-decoration:none;">\n'
        '        <div style="font-size:14px;font-weight:800;color:#9a3412;margin-bottom:6px;">🗓️ 次回 {label} {date}</div>\n'
        '        <div style="font-size:12px;color:#7c2d12;line-height:1.65;">前の回に出ていなくても参加できます。オンライン・無料。</div>\n'
        '        <span style="display:inline-block;margin-top:10px;background:#ea580c;color:#fff;font-weight:800;font-size:13px;padding:8px 18px;border-radius:999px;">connpass で参加登録する →</span>\n'
        '      </a>\n')
START, END = "      <!-- AB730-CARDS:START（scripts/update-ab730-surveys.py が書き換える） -->\n", "      <!-- AB730-CARDS:END -->\n"


def ach_block(svs, nx):
    cards = "".join(CARD.format(nn=f"{s['round']:02d}", n=s["round"], date=s["date"], res=s["total_responses"],
                                und=s["understanding"]["pct"], use=s["usefulness"]["pct"])
                    for s in sorted(svs, key=lambda s: -s["round"]))
    if nx:
        cards += NEXT.format(**nx)
    return START + cards + END


def update_ach(text, block):
    if START in text:
        i, j = text.index(START), text.index(END) + len(END)
        return text[:i] + block + text[j:]
    # 初回：AB-730 の枠の grid の中身を目印つきで置き換える
    sec = text.index('<section class="section" id="ab730">')
    g = text.index('gap:12px;">\n', sec) + len('gap:12px;">\n')
    e = text.index("    </div>\n", g)
    return text[:g] + block + text[e:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    today = dt.date.today().isoformat()
    events = ab730_events()
    excl = json.loads(EXCLUDE.read_text(encoding="utf-8")) if EXCLUDE.exists() else {}
    nx = pick_next(events, today)
    print(f"次の回: {nx['label'] + ' ' + nx['date'] + ' ' + nx['url'] if nx else '（公開中の次の回なし）'}")

    changed, new_comments, svs = [], {}, []
    for n, path in find_excels().items():
        f = SURVEY / f"ab730-{n:02d}.json"
        old = json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
        sv = build_round(n, path, old, excl, events)
        if nx:
            sv["next"] = nx
        svs.append(sv)
        add = [c for c in sv["comments"] if c not in set((old or {}).get("comments", []))]
        if add:
            new_comments[n] = add
        if sv != old:
            changed.append(n)
            print(f"第{n}回: 回答{sv['total_responses']}件（前回 {old['total_responses'] if old else '-'}件）"
                  f" 理解{sv['understanding']['pct']}% 役立ち{sv['usefulness']['pct']}% 感想{len(sv['comments'])}件")
            if not a.dry_run:
                f.write_text(json.dumps(sv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    t = ACH.read_text(encoding="utf-8")
    t2 = update_ach(t, ach_block(svs, nx))
    if t2 != t:
        print("実績ページの AB-730 の枠: 更新")
        if not a.dry_run:
            ACH.write_text(t2, encoding="utf-8")

    if not a.dry_run:
        py = sys.executable
        # 結果ページは毎回作り直す（前の回で途中で止まっても、次の回で追いつくように。変わらなければ差分は出ない）
        subprocess.run([py, "-X", "utf8", str(ROOT / "scripts" / "build-ab730-survey-page.py")], check=True)
        for n in changed:
            subprocess.run([py, "-X", "utf8", str(ROOT / "scripts" / "make-insight-ogp.py"), f"ab730-{n:02d}"], check=True)

    if not changed and t2 == t:
        print("変更なし")
    for n, cs in new_comments.items():
        print(f"\n■ 第{n}回の新しい感想 {len(cs)}件（公開前に確認。載せないものは exclude-ab730.json の drop にハッシュを足す）")
        for c in cs:
            print(f"  [{h(c)}] {norm(c)}")


if __name__ == "__main__":
    main()
