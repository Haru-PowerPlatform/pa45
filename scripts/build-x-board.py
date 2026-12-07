r"""
X投稿ボード生成スクリプト

Documents\pa45-x-drafts.html を組み立てます。タブは2枚:
  - PA45（切り口ローテ）… data/drafts/x-pa45-rotation.md から
  - X技術Tips          … data/x-tips-board.json から（スライドPNG2枚つき）

どちらも「本文をコピー」と「Xの下書きを開く（本文入りでcomposerが開く）」ボタンつき。
技術Tipsは画像2枚のパスをまとめてコピーできるので、Xのファイル選択に貼れば2枚同時に選べます。

使い方:
  python scripts/build-x-board.py
"""

import html
import io
import json
import re
import shutil
import urllib.parse
from datetime import datetime, timezone, timedelta, date
from pathlib import Path

# ビルド時刻（JST）。「開いている板が最新か」を一目で分かるようにする。
BUILT_AT = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d %H:%M")

ROOT = Path(__file__).resolve().parent.parent          # ...\Documents\pa45
OUT = ROOT.parent / "pa45-x-drafts.html"               # ...\Documents\pa45-x-drafts.html
OGP_BASE = "https://haru-powerplatform.github.io/pa45/assets/ogp/"


def load_extra_tab() -> dict:
    """リポジトリの外（Documents\\pa45-local\\board_extra_tab.py）に置いたローカル専用タブを読み込む。
    公開リポジトリに載せない運営メモ用。ファイルが無ければタブは出さない。"""
    f = ROOT.parent / "pa45-local" / "board_extra_tab.py"
    if not f.exists():
        return {}
    import importlib.util
    spec = importlib.util.spec_from_file_location("board_extra_tab", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.build(ROOT)


def x_len(body: str) -> int:
    """Xの重み付き文字数（上限280）。URLは一律23、半角は1、日本語などは2で数える。"""
    s = re.sub(r"https?://\S+", "x" * 23, body)
    n = 0
    for ch in s:
        c = ord(ch)
        light = (c <= 0x10FF or 0x2000 <= c <= 0x200A or 0x2028 <= c <= 0x202F
                 or 0x2060 <= c <= 0x206F)
        n += 1 if light else 2
    return n


def intent(body: str) -> str:
    return "https://x.com/intent/post?text=" + urllib.parse.quote(body)


# LinkedInは本文の事前入力ができないので、composerを開くだけ（コピー→貼付運用）
LI_COMPOSE = "https://www.linkedin.com/feed/?shareActive=true"


def c140(body: str) -> int:
    """告知ツイート用の文字数（URLは23、それ以外は1文字＝1で数える。上限140）。"""
    s = re.sub(r"https?://\S+", "x" * 23, body)
    return len(s)


# ── タブ1：PA45 切り口ローテ ────────────────────────────────
def _insight_tokens():
    """data/insights.json の集計値を {{...}} トークンとして返す。
    rotation.md の累計数字はハードコードせずこのトークンで書き、ビルド時に流し込む
    ＝毎週 build-insights.py が走れば、ボードの数字は自動で最新になる。"""
    f = ROOT / "data" / "insights.json"
    if not f.exists():
        return {}
    s = json.loads(f.read_text(encoding="utf-8")).get("summary", {})
    tp = json.loads(f.read_text(encoding="utf-8")).get("time_preference_pcts", {})
    slot = tp.get("20:15～21:00") or tp.get("20:15〜21:00") or 0
    def d1(x):  # 小数1桁（例 91.0）
        return f"{float(x):.1f}"
    return {
        "{{N}}":    str(s.get("sessions", "")),
        "{{PT}}":   str(s.get("participants_total", "")),
        "{{PTC}}":  f'{int(s.get("participants_total", 0) or 0):,}',   # 1,497 の形
        "{{RT}}":   str(s.get("responses_total", "")),
        "{{UND}}":  d1(s.get("understanding_avg", 0)),
        "{{USE}}":  d1(s.get("usefulness_avg", 0)),
        "{{AVG}}":  d1(s.get("participants_avg", 0)),
        "{{AVGI}}": str(round(float(s.get("participants_avg", 0)))),
        "{{MAX}}":  str(s.get("participants_max", "")),
        "{{TIME}}": str(round(float(slot))),
        "{{VID}}":  str(s.get("archive_videos", "")),
        # 1回45分 → 「20時間15分」の形にする（講座ぜんぶ／録画ぶん）
        "{{HRS}}":  _hm(int(s.get("sessions", 0) or 0) * 45),
        "{{VHRS}}": _hm(int(s.get("archive_videos", 0) or 0) * 45),
    }


def _hm(minutes):
    """分を「N時間M分」にする。0分のときは「N時間」。"""
    h, m = divmod(int(minutes), 60)
    return f"{h}時間{m}分" if m else f"{h}時間"


def _apply_tokens(text, tokens):
    for k, v in tokens.items():
        text = text.replace(k, v)
    return text


def load_pa45(name="x-pa45-rotation.md"):
    """切り口ローテの原稿（## 見出し＋```本文```＋OGP表）を読む。
    AB-730 勉強会のタブも同じ形の data/drafts/x-ab730-rotation.md から読む（PA45 の集計とは混ぜない）。"""
    src = (ROOT / "data" / "drafts" / name).read_text(encoding="utf-8")
    src = _apply_tokens(src, _insight_tokens())
    titles = re.findall(r"\n## (.+)", src)
    bodies = re.findall(r"\n```\n(.*?)```", src, re.S)
    rows = re.findall(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", src)
    ogp = {int(r[0]): r[3].strip() for r in rows if r[0].isdigit()}
    out = []
    for i, (t, b) in enumerate(zip(titles, bodies), 1):
        out.append({
            "no": i,
            "title": t.split(". ", 1)[-1],
            "body": b.rstrip("\n"),
            "ogp": ogp.get(i, ""),
        })
    return out


def card_pa45(p, key="pa45", pid="p", ogp_base=None):
    """key＝投稿済みチェックの保存キーの頭（PA45 は既存の pa45-N を保つ）／pid＝本文の要素IDの頭。
    ogp_base を渡すと、そこから画像を読む（AB-730 はまだ公開前の画像もあるので手元の画像を見る）。"""
    ogp_base = ogp_base or OGP_BASE
    if p["ogp"].endswith(".png"):
        thumb = f'<img class="og" src="{ogp_base}{p["ogp"]}" alt="" loading="lazy">'
    elif p["ogp"] == "connpass":
        thumb = '<div class="og yt">connpassのOGPカードが出ます</div>'
    else:
        thumb = '<div class="og yt">▶ YouTubeのサムネイルが出ます</div>'
    # 見出しに【公開前】がある投稿（connpass がまだ下書きの回）は、カードに印を付ける
    if p["title"].startswith("【公開前】"):
        thumb = ('<div class="sub" style="color:#b3261e;font-weight:700">connpass はまだ下書き。'
                 'はるが公開するまで URL は開けません</div>') + thumb
    return f'''
<article class="card">
  <div class="head"><span class="no">{p['no']:02d}</span><h2>{html.escape(p['title'])}</h2>
    <span class="len">{x_len(p['body'])}</span></div>
  {thumb}
  <pre class="body" id="{pid}{p['no']}">{html.escape(p['body'])}</pre>
  <div class="acts">
    <button class="btn copy" data-t="{pid}{p['no']}">本文をコピー</button>
    <a class="btn go" href="{html.escape(intent(p['body']))}" target="_blank" rel="noopener">Xの下書きを開く →</a>
  </div>
  <label class="done-row"><input type="checkbox" class="donebox" data-k="{key}-{p['no']}"> 投稿済みにする</label>
</article>'''


# ── タブ2：X技術Tips ───────────────────────────────────────
STATUS = {
    "draft_saved": ("下書き保存済", "st-done"),
    "ready":       ("下書きまだ", "st-todo"),
    "posted":      ("投稿済", "st-posted"),
}


SERIES = {
    "tips":    ("#", "tips", "時短ワザ"),
    "copasta": ("コパスタ #", "cs", "コパスタ入門"),
    # Microsoft 365 Copilot 技術Tips（別ライン・ティール）。フォルダは mc-vol-NN / mc-vol-NNb
    "m365copilot": ("M365 #", "mc", "M365 Copilot 時短ワザ"),
    # 旧在庫（2026-11-19 に別タブへ退避）。投稿済みチェックの保存キーは DONE_KEY で元のまま引き継ぐ。
    "tips_old": ("旧 #", "tipso", "時短ワザ（旧在庫）"),
    "m365copilot_old": ("旧 M365 #", "mco", "M365 Copilot 時短ワザ（旧在庫）"),
}

# 「投稿済みにする」チェックの保存キー（ブラウザの localStorage）。
# 旧在庫は退避前と同じキー（tips-NN / mc-NN）のままにして、付けたチェックを消さない。
# 新しい M365 Copilot は番号を10から振り直したので、旧 mc-NN とぶつからないよう mcn-NN にする。
DONE_KEY = {"tips": "tips", "copasta": "cs", "m365copilot": "mcn",
            "tips_old": "tips", "m365copilot_old": "mc"}


# 投稿用の画像まとめフォルダ（リポジトリの外。公開サイトには載らない）
POST_IMG_ROOT = ROOT.parent / "pa45-x-images"              # ...\Documents\pa45-x-images


def sync_post_image(img: Path, post_dir: Path) -> bool:
    """img を post_dir にコピー（無い・サイズか更新時刻が違うときだけ）。img が無ければ False。"""
    if not img.exists():
        return False
    dst = post_dir / img.name
    st = img.stat()
    if not dst.exists() or dst.stat().st_size != st.st_size or int(dst.stat().st_mtime) != int(st.st_mtime):
        post_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(img, dst)
    return True


# LinkedIn用の本文（li_body）には、最後のハッシュタグの前に MCT としての一言と受注ページを足す。
# x-tips-board.json 側は変えず、ボードに出すときだけ付ける（MCTを外すときはここを空にする）。
LI_MCT_FOOTER = ("Microsoft 認定トレーナー（MCT）として、Power Automate・Copilot Studio の研修とハンズオンをしています。\n"
                 "研修のご相談：https://haru-powerplatform.github.io/pa45/work/")


def li_with_mct(body):
    if not body or not LI_MCT_FOOTER or "認定トレーナー" in body:
        return body
    head, sep, tags = body.rpartition("\n\n#")
    if not sep:
        return f"{body}\n\n{LI_MCT_FOOTER}"
    tags = "#" + tags
    if "#MCT" not in tags:
        tags += " #MCT"
    return f"{head}\n\n{LI_MCT_FOOTER}\n\n{tags}"


def tip_images(f):
    """Tipsの画像（1〜4枚目）を探す。card_tips と LinkedIn のTips紹介カードで共用。
    戻り値＝(img1, rel1, img2, rel2, extras[(img, rel, lbl)])"""
    img1 = ROOT / "assets" / "x" / "html" / f / f"{f.replace('-', '')}.png"
    rel1 = f"pa45/assets/x/html/{f}/{img1.name}"
    # 2枚目は「同じフォルダ(vol-NN/…b.png)」を優先。無ければ旧構成(vol-NNb/…)にフォールバック
    img2_same = ROOT / "assets" / "x" / "html" / f / f"{f.replace('-', '')}b.png"
    img2_old = ROOT / "assets" / "x" / "html" / f"{f}b" / f"{f.replace('-', '')}b.png"
    if img2_same.exists():
        img2 = img2_same
        rel2 = f"pa45/assets/x/html/{f}/{img2.name}"
    else:
        img2 = img2_old
        rel2 = f"pa45/assets/x/html/{f}b/{img2.name}"
    # 3枚目・4枚目（4枚組Tips対応）。同フォルダの …c.png / …d.png があれば追加。
    extras = []
    for suf, lbl in (("c", "3枚目"), ("d", "4枚目")):
        same = ROOT / "assets" / "x" / "html" / f / f"{f.replace('-', '')}{suf}.png"
        sep = ROOT / "assets" / "x" / "html" / f"{f}{suf}" / f"{f.replace('-', '')}{suf}.png"
        if same.exists():
            imgx, relx = same, f"pa45/assets/x/html/{f}/{same.name}"
        elif sep.exists():
            imgx, relx = sep, f"pa45/assets/x/html/{f}{suf}/{sep.name}"
        else:
            continue
        extras.append((imgx, relx, lbl))
    return img1, rel1, img2, rel2, extras


def card_tips(it):
    prefix, key, sname = SERIES.get(it.get("series", "tips"), SERIES["tips"])
    dkey = DONE_KEY.get(it.get("series", "tips"), key)
    f = it["folder"]
    img1, rel1, img2, rel2, extras = tip_images(f)
    # 投稿用に、その回の画像を全部 Documents\pa45-x-images\<フォルダ名>\ にまとめる。
    # 元のスライドフォルダ（vol-NN / vol-NNb）は render-x-slide.py の書き出し先なので動かさずコピーする。
    post_dir = POST_IMG_ROOT / f
    pd = html.escape(str(post_dir))
    copied = [sync_post_image(img, post_dir) for img in [img1, img2] + [e[0] for e in extras]]
    label, cls = STATUS.get(it["status"], ("―", "st-todo"))
    # スライドPNGがまだ無い回は、壊れた画像アイコンではなく「未作成」の枠を出す。
    # （ネタだけ先に board へ登録した回が上に並ぶので、画像が全滅したように見えるのを防ぐ）
    # 画像クリックは画像を開かず、まとめフォルダのパスをコピーする。
    def shot(img, rel, lbl):
        if img.exists():
            return (f'\n    <a href="{rel}" class="copyf" data-p="{pd}" title="クリックで画像フォルダのパスをコピー">'
                    f'<img src="{rel}" alt="{lbl}" loading="lazy"></a>')
        return (f'\n    <div class="noimg">{lbl}'
                '<span>スライド未作成</span></div>')

    shot1 = shot(img1, rel1, "1枚目")
    shot2 = shot(img2, rel2, "2枚目")
    extra_shots = "".join(shot(i, r, l) for i, r, l in extras)
    folder_btn = (f'\n    <button class="btn copyp" data-p="{pd}">画像フォルダをコピー</button>'
                  if any(copied) else "")
    if img1.exists() and img2.exists():
        miss = ""
    else:
        miss = ('<div class="warn">スライドPNGがまだありません'
                f'（assets/x/html/{f}/ に作成してください）</div>')
        label, cls = ("スライド未作成", "st-miss")

    # LinkedIn用の詳しい本文（作り方をXより丁寧に）。あればコピー用の隠しpreと専用ボタンを出す。
    li_body = li_with_mct(it.get("li_body"))
    li_pre = li_copy = ""
    li_flag = ""
    if li_body:
        liid = f"li{key}{it['vol']}"
        li_pre = (f'<pre class="body libody" id="{liid}">'
                  f'{html.escape(li_body)}</pre>')
        li_copy = f'<button class="btn copy li" data-t="{liid}">LinkedIn用をコピー</button>'
        li_flag = '<span class="badge st-li">LinkedIn詳細あり</span>'
    return f'''
<article class="card">
  <div class="head"><span class="no">{prefix}{it['vol']}</span><h2>{html.escape(it['title'])}</h2>
    <span class="badge {cls}">{label}</span>{li_flag}<span class="len">{x_len(it['body'])}</span></div>
  <div class="sub">{html.escape(it['sub'])}</div>
  <div class="shots">
{shot1}{shot2}{extra_shots}
  </div>
  {miss}
  <pre class="body" id="{key}{it['vol']}">{html.escape(it['body'])}</pre>
  {li_pre}
  <div class="acts">
    <button class="btn copy" data-t="{key}{it['vol']}">X用をコピー</button>
{folder_btn}
    <a class="btn go" href="{html.escape(intent(it['body']))}" target="_blank" rel="noopener">Xの下書きを開く →</a>
    {li_copy}<a class="btn li" href="{LI_COMPOSE}" target="_blank" rel="noopener">LinkedInを開く →</a>
  </div>
  <label class="done-row"><input type="checkbox" class="donebox" data-k="{dkey}-{it['vol']}"> 投稿済みにする</label>
</article>'''


# ── タブ4：ブログ（automate136.com）────────────────────────
BSTATUS = {
    "draft":   ("下書き", "st-todo"),
    "pending": ("下書き（確認待ち）", "st-todo"),
    "future":  ("予約投稿ずみ", "st-done"),
    "publish": ("公開済み", "st-done"),
    "idea":    ("ネタ（未着手）", "st-posted"),
    "private": ("非公開", "st-posted"),
}


# ブログ記事を「PA（Power Automate）」と「コパスタ（Copilot Studio）」に振り分ける。
# blog-board.json の項目に "series": "pa" / "cs" があればそれを最優先（手動で直せる逃げ道）。
# 無いときはスラッグ→タイトルの順で判定する。
#   ・スラッグに copilot-studio / copilotstudio / -cs- が入っていれば コパスタ
#   ・タイトルに "Copilot Studio" / "コパスタ" が入っていれば コパスタ
#   ・それ以外は PA（Copilot単体の記事・Cowork記事・書評などは PA 側に置く）
CS_SLUG_RE = re.compile(r"copilot[-_]?studio|(?:^|[-_])cs[-_]", re.I)
CS_TITLE_RE = re.compile(r"copilot\s*studio|コパスタ", re.I)


def blog_series(b):
    s = str(b.get("series") or "").lower()
    if s in ("pa", "cs"):
        return s
    if CS_SLUG_RE.search(b.get("slug") or ""):
        return "cs"
    if CS_TITLE_RE.search(b.get("title") or ""):
        return "cs"
    return "pa"


def blog_x_intent(post_id):
    """ブログタブのカード用。記事IDから「ブログ紹介」タブと同じX本文を作り、Xの投稿画面を開くURLを返す。
    2026-11-13 はる依頼「ブログのタブにも Xに投稿ボタンをいれて」。押すのは投稿画面を開くところまで（投稿は本人）。"""
    if not hasattr(blog_x_intent, "_c"):
        items, site, ov = {}, "https://www.automate136.com", {}
        if BX_LIST.exists():
            data = json.loads(BX_LIST.read_text(encoding="utf-8"))
            site = data.get("site", site).rstrip("/")
            items = {it["id"]: it for it in data.get("items", [])}
        if BX_OVERRIDES.exists():
            ov = {k: v for k, v in json.loads(BX_OVERRIDES.read_text(encoding="utf-8")).items()
                  if not k.startswith("_")}
        blog_x_intent._c = (items, site, ov)
    items, site, ov = blog_x_intent._c
    it = items.get(post_id)
    if not it or not bx_url(it, site):
        return ""
    return intent(bx_body(it, site, ov))


def card_blog(b):
    label, cls = BSTATUS.get(b["status"], (b["status"], "st-posted"))
    meta = []
    if b.get("chars"):
        meta.append(f'{b["chars"]:,}字')
    if b.get("modified"):
        meta.append(f'更新 {b["modified"]}')
    if b.get("post_id"):
        meta.append(f'ID {b["post_id"]}')
    if b.get("scheduled"):
        meta.append(f'公開予定 {b["scheduled"]}')

    acts = []
    if b.get("edit_url"):
        verb = "公開記事を編集" if b["status"] == "publish" else "WordPressの下書きを開く"
        acts.append(f'<a class="btn go" href="{html.escape(b["edit_url"])}" target="_blank" '
                    f'rel="noopener">{verb} →</a>')
    if b.get("preview_url") and b["status"] != "publish":
        acts.append(f'<a class="btn" href="{html.escape(b["preview_url"])}" target="_blank" '
                    f'rel="noopener">プレビュー</a>')
    if b["status"] == "publish" and b.get("public_url"):
        acts.append(f'<a class="btn" href="{html.escape(b["public_url"])}" target="_blank" '
                    f'rel="noopener">公開ページ</a>')
    x_url = blog_x_intent(b.get("post_id")) if b.get("post_id") else ""
    if x_url:
        # 公開済み＝そのまま投稿できる。公開前＝URLがまだ開けないので、Xでは下書き保存まで。
        x_label = "Xに投稿" if b["status"] == "publish" else "Xに投稿（公開前）"
        acts.append(f'<a class="btn xpost" href="{html.escape(x_url)}" target="_blank" '
                    f'rel="noopener">{x_label} →</a>')
    if not acts:
        acts.append('<span class="btn" style="opacity:.5;cursor:default;">WordPress未作成</span>')
    if b.get("folder"):
        acts.append(f'<button class="btn copy3" data-p="{html.escape(str(ROOT / b["folder"][5:]))}">'
                    f'記事フォルダのパス</button>')

    # 仕上げチェック：★＝直さないと出せない／△＝できれば直したい
    todos = b.get("todos") or []
    n_must = sum(1 for t in todos if t.startswith("★"))
    n_nice = len(todos) - n_must
    if b["status"] in ("draft", "pending", "future"):
        if todos:
            lis = "".join(
                f'<li class="{"t-must" if t.startswith("★") else "t-nice"}">{html.escape(t[1:])}</li>'
                for t in todos)
            head = (f'直すところ {n_must}件（要）' if n_must else 'あと少し（任意）')
            todo_html = f'<div class="todo"><b>{head}</b><ul>{lis}</ul></div>'
        else:
            todo_html = '<div class="todo ok"><b>チェックOK — 読み直して予約投稿へ</b></div>'
    else:
        todo_html = ""

    return f'''
<article class="card blogcard" data-mod="{b.get("modified") or ""}" data-chars="{b.get("chars") or 0}"
  data-must="{n_must}" data-nice="{n_must * 100 + n_nice}" data-pid="{b.get("post_id") or 0}">
  <div class="head"><span class="badge {cls}">{label}</span>
    <h2>{html.escape(b["title"])}</h2></div>
  <div class="sub">{" ／ ".join(meta) if meta else "WordPressにはまだ作っていません"}</div>
  <pre class="body">{html.escape(b["summary"] or "（内容メモなし）")}</pre>
  {todo_html}
  <div class="acts">{"".join(acts)}</div>
  <div class="slug">{html.escape(b["slug"])}</div>
</article>'''


# ── タブ：ブログ紹介（ブログ記事を X で紹介する。カテゴリで切り替え）────────────
# 2026-11-12 はる依頼「ブログ記事を、投稿したいタイミングでいつでも X に投稿できるように並べて。
#   M365 Copilot・Copilot Studio・Power Automate・PA45 で切り替えられるように。未投稿でも投稿済みでもいい」。
# 元データ＝Documents\\pa45-local\\blog-x-list.json（fetch-blog-status.py が WordPress から書き出す）。
# 本文は「タイトル → 抜粋の1文目 → URL → タグ」を140字に収めて自動で作る。
# 書き直したい記事は data/blog-x-overrides.json に {"スラッグ": "本文"} を置くと、そちらが優先される。
BX_LIST = ROOT.parent / "pa45-local" / "blog-x-list.json"
BX_OVERRIDES = ROOT / "data" / "blog-x-overrides.json"
# 2026-11-13 はる依頼「投稿文をもう少し充実させて」。タイトルとURLだけだった本文に、記事の中身が分かる一文を足す。
# data/blog-x-blurbs.json ＝ {"記事ID": {"title": 目印用, "blurb": "紹介の一文"}}。あれば抜粋の1文目より優先する。
# 一文は記事の抜粋・見出しに書いてあることだけで作る（140字に収まらない長さだと自動で外れる）。
BX_BLURBS = ROOT / "data" / "blog-x-blurbs.json"
BX_LABEL = "【ブログ記事】"   # ブログ紹介の投稿文の1行目。何の投稿かを最初に伝える。


def bx_blurbs():
    if not hasattr(bx_blurbs, "_c"):
        bx_blurbs._c = json.loads(BX_BLURBS.read_text(encoding="utf-8")) if BX_BLURBS.exists() else {}
    return bx_blurbs._c
# (id, タブ名, WordPressのカテゴリID, タグ)。上から順に当てはめる（複数カテゴリの記事は先に当たったほう）。
BX_GROUPS = [
    ("cs", "Copilot Studio", {92}, "#CopilotStudio #PA45"),
    ("mc", "M365 Copilot", {96}, "#M365Copilot #PA45"),
    ("pa", "Power Automate", {76}, "#PowerAutomate #PA45"),
    ("pa45", "PA45", {93, 77, 94}, "#PA45"),
    ("etc", "登壇・社内DX ほか", set(), "#PA45"),
]
BX_STATUS = {
    "publish": ("公開済み", "st-done"),
    "future": ("予約投稿ずみ", "st-posted"),
    "draft": ("下書き", "st-todo"),
    "pending": ("下書き", "st-todo"),
}


# カテゴリだけでは分けきれない（2026-11-12 時点で M365 Copilot のカテゴリ96が付いた記事は0本、
# Copilot Studio の記事の一部は Power Automate のカテゴリ76に入っている）ので、タイトルでも見る。
#   ・Copilot Studio／コパスタ がタイトルにあれば Copilot Studio
#   ・Cowork／M365 Copilot／Copilot Chat／AB-730・AB-900、または Studio ではない Copilot の記事は M365 Copilot
#     （PA45各回・登壇・書評〔Power Automate for desktop〕・PowerApps の記事は除く）
# 振り分けを直したい記事は data/blog-x-overrides.json の "_group" に {"スラッグ": "cs|mc|pa|pa45|etc"} を書く。
BX_CS_RE = re.compile(r"copilot\s*studio|コパスタ", re.I)
BX_MC_RE = re.compile(r"cowork|m365\s*copilot|microsoft\s*365\s*copilot|copilot\s*chat|ab-?730|ab-?900", re.I)
BX_MC_NOT_RE = re.compile(r"studio|power\s*automate\s*for\s*desktop|powerapps|pa45|なんでもcopilot", re.I)
BX_GROUP_FIX = {}


def bx_group(it):
    if it.get("slug") in BX_GROUP_FIX:
        return BX_GROUP_FIX[it["slug"]]
    cats = set(it.get("categories") or [])
    title = it.get("title") or ""
    if 92 in cats or BX_CS_RE.search(title):
        return "cs"
    if 96 in cats or BX_MC_RE.search(title):
        return "mc"
    if "copilot" in title.lower() and not BX_MC_NOT_RE.search(title) and not cats & {93, 95, 77}:
        return "mc"
    for gid, _, ids, _ in BX_GROUPS:
        if ids & cats:
            return gid
    return "etc"


def bx_url(it, site):
    """公開済みは実URL。予約・下書きは公開後のURL（サイト直下のスラッグ）を入れておく。"""
    if it["status"] == "publish" and it.get("link"):
        return it["link"]
    return f'{site}/{it["slug"]}/' if it.get("slug") else ""


def bx_body(it, site, overrides):
    if it.get("slug") in overrides:
        return overrides[it["slug"]]
    tags = next(g[3] for g in BX_GROUPS if g[0] == bx_group(it))
    url = bx_url(it, site)
    title = it["title"]
    lead = ""
    m = re.match(r"(.+?。)", (it.get("excerpt") or "").replace("\n", ""))
    if m:
        lead = m.group(1)
    ent = bx_blurbs().get(str(it.get("id"))) or {}
    blurb = ent.get("blurb")
    if blurb:
        # 2026-11-13 はる「もう少し分かりやすく説明して。文字数制限は超えてよい」「読みやすく、分かりやすく」
        # ＝説明つきの本文は140字で切らない。【短い見出し】／短い文＋箇条書き／URL＋タグ を空行で区切る。
        # 見出し(head)は記事タイトルを短く言い直したもの。長いタイトルはURLのカードに出るので本文では繰り返さない。
        # 2026-11-13 はる「見出しから始まると、読む人は何の投稿か分からない。最初に『ブログ記事』と入れて」
        # ＝1行目は必ず【ブログ記事】。2行目に見出し（かっこなし）。
        head = ent.get("head") or title
        return f"{BX_LABEL}\n{head}\n\n{blurb}\n\n{url}\n{tags}"
    title = f"{BX_LABEL}\n{title}"
    # 140字に収まる形を、情報の多い順に試す
    for parts in ([title, lead, url, tags], [title, lead, url, "#PA45"], [title, url, tags], [title, url, "#PA45"], [title, url]):
        body = "\n".join(x for x in parts if x)
        if c140(body) <= 140:
            return body
    return body


def card_blogx(it, site, overrides):
    label, cls = BX_STATUS.get(it["status"], (it["status"], "st-posted"))
    body = bx_body(it, site, overrides)
    n = c140(body)
    bid = f'bx{it["id"]}'
    when = {"publish": "公開", "future": "公開予定"}.get(it["status"], "作成")
    acts = [f'<button class="btn copy" data-t="{bid}">X用をコピー</button>']
    if it["status"] == "publish":
        acts.append(f'<a class="btn go" href="{html.escape(intent(body))}" target="_blank" rel="noopener">Xの下書きを開く →</a>')
        acts.append(f'<a class="btn" href="{html.escape(it["link"])}" target="_blank" rel="noopener">公開ページ</a>')
    else:
        acts.append('<span class="btn" style="opacity:.5;cursor:default;">公開されたら投稿できます</span>')
        acts.append(f'<a class="btn" href="{site}/wp-admin/post.php?post={it["id"]}&amp;action=edit" target="_blank" rel="noopener">WordPressで開く</a>')
    over = ' <span class="badge st-li">本文は手書き</span>' if it.get("slug") in overrides else ""
    if it.get("slug") not in overrides and str(it.get("id")) in bx_blurbs():
        # 説明つきの本文はXの重み付き文字数（上限280）で表示。超えたものは長文投稿の印を付ける。
        xn = x_len(body)
        if xn > 280:
            over += ' <span class="badge st-li">長文（280超）</span>'
        len_html = f'<span class="len">{xn}</span>'
    else:
        len_html = f'<span class="len len140{" over" if n > 140 else ""}">{n}</span>'
    return f'''
<article class="card bxcard" data-date="{it.get("date") or ""}">
  <div class="head"><span class="badge {cls}">{label}</span><h2>{html.escape(it["title"])}</h2>{over}
    {len_html}</div>
  <div class="sub">{when} {html.escape(it.get("date") or "")} ／ ID {it["id"]}</div>
  <pre class="body" id="{bid}">{html.escape(body)}</pre>
  <div class="acts">{"".join(acts)}</div>
  <label class="done-row"><input type="checkbox" class="donebox nocount" data-k="blogx-{it["id"]}"> Xに投稿済みにする</label>
</article>'''


def build_blogx():
    """ブログ紹介タブの (サブタブHTML, 中身HTML, 公開済み本数) を返す。元データが無ければ空。"""
    if not BX_LIST.exists():
        return "", '<p class="lead">記事一覧がまだありません。<code>python scripts/fetch-blog-status.py</code> を実行してください。</p>', 0
    data = json.loads(BX_LIST.read_text(encoding="utf-8"))
    site = data.get("site", "https://www.automate136.com").rstrip("/")
    items = data.get("items", [])
    overrides = json.loads(BX_OVERRIDES.read_text(encoding="utf-8")) if BX_OVERRIDES.exists() else {}
    BX_GROUP_FIX.clear()
    BX_GROUP_FIX.update(overrides.get("_group") or {})
    overrides = {k: v for k, v in overrides.items() if not k.startswith("_")}
    subtabs = panes = ""
    for gi, (gid, gname, _, _) in enumerate(BX_GROUPS):
        rows = [it for it in items if bx_group(it) == gid]
        if gid == "etc" and not rows:
            continue
        pub = sorted((r for r in rows if r["status"] == "publish"), key=lambda r: r["date"], reverse=True)
        fut = sorted((r for r in rows if r["status"] == "future"), key=lambda r: r["date"])
        dra = sorted((r for r in rows if r["status"] in ("draft", "pending")), key=lambda r: r["date"], reverse=True)

        def grp(title, note, rs):
            if not rs:
                return ""
            return (f'<div class="bgroup"><div class="bhead"><b>{title}</b><span class="th">{note}</span>'
                    f'<span class="th">{len(rs)}本</span></div>'
                    f'<div class="grid">{"".join(card_blogx(r, site, overrides) for r in rs)}</div></div>')
        on = " on" if gi == 0 else ""
        subtabs += (f'<button class="subtab{on}" data-sub="bx-{gid}">{gname}'
                    f'<span class="c">公開{len(pub)}本</span></button>')
        inner = (grp("公開済み", "新しい順。いつでも投稿できる", pub)
                 + grp("予約投稿ずみ", "公開予定の早い順。公開されたら投稿", fut)
                 + grp("下書き", "まだ公開していない。本文の準備だけ", dra))
        panes += f'<div class="subpane{on}" id="bx-{gid}">{inner or "<p class=lead>この区分の記事はありません。</p>"}</div>'
    return subtabs, panes, sum(1 for it in items if it["status"] == "publish")


# ── タブ：PA45 開催告知（1回につき4本を自動生成）──────────────
# ① 前回終了直後に出す「次回の案内」
# ② 開催週の月曜に出す「リマインド」
# ③ 当日の昼に出す「今夜です」
# ④ 開催15分前に出す「まもなく」
# それぞれ connpass URL を必ず入れる（貼るとOGPカードが出る）＆140字以内。
# PA45＝Power Automateを45分で学ぶハンズオン講座、と毎回わかるようにする。
# 本文でPower Automateを明記するので #PowerAutomate ハッシュタグは付けない（重複回避＆字数確保）。
ANN_SLOTS = [
    {
        "n": 1, "when": "① 前回終了直後", "hint": "前回の回が終わった直後（約1週間前）に",
        "tpl": ("【{short} 第{vol}回】{md}（{wd}）{time}〜\n"
                "{about}\n"
                "テーマは「{topic}」。{line}\n"
                "見るだけ参加もOK。申込はこちら👇\n{url}"),
    },
    {
        "n": 2, "when": "② 開催週の月曜", "hint": "開催週の月曜あたりに",
        "tpl": ("今週{wd}曜 {time}〜、{short} 第{vol}回です。\n"
                "{about}\n"
                "テーマは「{topic}」。{line}\n"
                "{s2}詳細は👇\n{url}"),
    },
    {
        "n": 3, "when": "③ 当日の昼", "hint": "開催当日の昼に",
        "tpl": ("本日 {time}〜、{short} 第{vol}回です。\n"
                "{about}\n"
                "テーマは「{topic}」。\n"
                "見るだけ参加もOK。申込はこちら👇\n{url}"),
    },
    {
        "n": 4, "when": "④ 開催15分前", "hint": "開催15分前（20:00ごろ）に",
        "tpl": ("まもなく {time}〜、{short} 第{vol}回です。\n"
                "{about}\n"
                "テーマは「{topic}」。\n"
                "オンライン開催、参加はこちら👇\n{url}"),
    },
]


def ann_bodies(ev):
    m, d = ev["date"].split("-")[1:]
    md = f"{int(m)}/{int(d)}"
    ctx = {
        "vol": ev["vol"], "md": md, "wd": ev.get("wd", "木"),
        "time": ev.get("time", "20:15"), "topic": ev["topic"],
        "line": ev.get("line", ""), "url": ev["connpass_url"],
        # シリーズ（PA45 以外の勉強会も同じ型で告知する）。省略時は PA45。
        "short": ev.get("short", "PA45"),
        "about": ev.get("about", "PA45＝Power Automateの45分ハンズオン講座。"),
        "s2": ev.get("s2", "実際の画面を見ながら進めます。"),
    }
    out = [(s, s["tpl"].format(**ctx)) for s in ANN_SLOTS]
    # PA45 以外の勉強会（AB-730 など）は絵文字を使わない書き方にそろえる（2026-12-07）
    if ev.get("series"):
        out = [(s, b.replace("👇", "")) for s, b in out]
    return out


_WD = ["月", "火", "水", "木", "金", "土", "日"]


def _short_topic(theme):
    t = (theme or "").strip()
    for suf in ("する回", "します", "しよう", "する", "編"):
        if t.endswith(suf):
            t = t[:-len(suf)]
            break
    return t[:20].strip()


def _short_line(desc):
    if not desc:
        return ""
    first = re.split(r"[。．\n]", desc.strip())[0]
    return first[:24].strip()


def _fit_announce(ev):
    """4スロットすべて c140<=140 に収まるよう line→topic の順に自動で詰める。"""
    for _ in range(60):
        if all(c140(b) <= 140 for _s, b in ann_bodies(ev)):
            return ev
        if ev.get("line"):
            ev["line"] = ev["line"][:-2].rstrip("、。 ")
        elif len(ev.get("topic", "")) > 6:
            ev["topic"] = ev["topic"][:-1]
        else:
            return ev
    return ev


def derive_announce_from_upcoming(up):
    """upcoming-event.json から告知1件を自動生成（announce-events.json に手動エントリが無いとき用）。"""
    di = up.get("date_iso", "")
    try:
        import datetime as _dt
        y, m, d = map(int, di.split("-"))
        wd = _WD[_dt.date(y, m, d).weekday()]
    except Exception:
        wd = "木"
    tm = re.search(r"(\d{1,2}:\d{2})", up.get("date", "") or "")
    ev = {
        "vol": int(up["vol"]),
        "date": di,
        "wd": wd,
        "time": tm.group(1) if tm else "20:15",
        "topic": _short_topic(up.get("theme", "")),
        "line": _short_line(up.get("description", "")),
        "connpass_url": up.get("connpass_url", ""),
        "_auto": True,
    }
    return _fit_announce(ev)


def cards_announce(ev):
    if ev.get("og_image"):
        thumb = f'<img class="og" src="{html.escape(ev["og_image"])}" alt="" loading="lazy">'
    else:
        thumb = '<div class="og yt">connpassのOGPカードが出ます</div>'
    cards = []
    for slot, body in ann_bodies(ev):
        n = c140(body)
        over = ' style="color:#b3261e"' if n > 140 else ""
        pre = f"{ev['series']}-" if ev.get("series") else ""
        key = f"ann-{pre}{ev['vol']}-{slot['n']}"
        cards.append(f'''
<article class="card">
  <div class="head"><span class="no">{slot['when']}</span>
    <span class="len len140"{over}>{n}</span></div>
  <div class="sub">{html.escape(slot['hint'])}投稿</div>
  {thumb}
  <pre class="body" id="{key}">{html.escape(body)}</pre>
  <div class="acts">
    <button class="btn copy" data-t="{key}">本文をコピー</button>
    <a class="btn go" href="{html.escape(intent(body))}" target="_blank" rel="noopener">Xの下書きを開く →</a>
  </div>
  <label class="done-row"><input type="checkbox" class="donebox" data-k="{key}"> 投稿済みにする</label>
</article>''')
    return cards


def group_announce(ev):
    m, d = ev["date"].split("-")[1:]
    md = f"{int(m)}/{int(d)}"
    return f'''
<div class="evgroup">
  <div class="evhead"><b>{'【公開前】' if ev.get('draft') else ''}{html.escape(ev.get('short', 'PA45'))} 第{ev['vol']}回</b>
    <span class="th">{md}（{ev.get('wd','木')}）{ev.get('time','20:15')}〜 ／ {html.escape(ev['topic'])}</span>
    <a href="{html.escape(ev['connpass_url'])}" target="_blank" rel="noopener">connpassを開く →</a></div>
  <div class="grid">{"".join(cards_announce(ev))}</div>
</div>'''


# ── タブ：LinkedIn（切り口ローテ）─────────────────────────────
# これまでの活動を少しずつ、いろんな角度で投稿するための在庫。
# LinkedInは本文の事前入力ができないため、「本文をコピー」→「LinkedInを開く」→貼り付け。
# 文字数上限は3000（Xの280とは別物）。
# data/linkedin-board.json の1件：
#   no / group（サブタブのid）/ angle / title / sub / body
#   link {title, url}  … ブログ紹介。本文の最後にURLを入れてあるので、貼るとリンクカードが出る
#   tips_folder "vol-151" … Tips紹介。X技術Tipsと同じ画像を添付する
#   video_file "Downloads/xxx.mp4" … 動画を添付する投稿（Documents からの相対パス）。image_file は一覧の見た目用
# 本文の {{N}} {{PTC}} {{UND}} などは data/insights.json の最新値に置き換わる。
# 集客の優先度（data/linkedin-board.json の lead：A/B/C と lead_why）。ブログ紹介はこの順に並べる。
LEAD_LABEL = {"A": "集客 優先A", "B": "集客 B", "C": "集客 C"}
def lead_badge(p):
    l = p.get("lead")
    return f'<span class="lead-b lead-{l}">{LEAD_LABEL[l]}</span>' if l in LEAD_LABEL else ""
def lead_why(p):
    w = p.get("lead_why")
    return f'<div class="leadwhy">{html.escape(w)}</div>' if w else ""
def lead_key(p):
    return ({"A": 0, "B": 1, "C": 2}.get(p.get("lead"), 3), -p.get("no", 0))

def card_linkedin(p, tokens):
    body = _apply_tokens(p["body"], tokens)
    n = len(body)
    over = ' style="color:#b3261e"' if n > 3000 else ""
    key = f"li-{p['no']}"
    sub = f'<div class="sub">{html.escape(p["sub"])}</div>' if p.get("sub") else ""

    shots = folder_btn = ""
    f = p.get("tips_folder")
    if f:
        img1, rel1, img2, rel2, extras = tip_images(f)
        post_dir = POST_IMG_ROOT / f
        pd = html.escape(str(post_dir))
        imgs = [(img1, rel1, "1枚目"), (img2, rel2, "2枚目")] + list(extras)
        copied = [sync_post_image(i, post_dir) for i, _, _ in imgs]
        cells = "".join(
            (f'<a href="{r}" class="copyf" data-p="{pd}" title="クリックで画像フォルダのパスをコピー">'
             f'<img src="{r}" alt="{l}" loading="lazy"></a>') if i.exists()
            else f'<div class="noimg">{l}<span>スライド未作成</span></div>'
            for i, r, l in imgs)
        shots = f'<div class="shots">{cells}</div>'
        if any(copied):
            folder_btn = f'<button class="btn copyp" data-p="{pd}">画像フォルダをコピー</button>'

    # images：Documents からの相対パスの一覧（プロフィール画像など）。クリックでフォルダのパスをコピー。
    imgs_rel = p.get("images") or ([p["image_file"]] if p.get("image_file") and not f else [])
    if imgs_rel:
        cells = ""
        for rel in imgs_rel:
            img = ROOT.parent / rel
            pd = html.escape(str(img.parent))
            cells += (f'<a href="{html.escape(rel)}" class="copyf" data-p="{pd}" title="クリックで画像フォルダのパスをコピー">'
                      f'<img src="{html.escape(rel)}" alt="{html.escape(img.name)}" loading="lazy"></a>'
                      if img.exists() else f'<div class="noimg">{html.escape(img.name)}<span>画像がありません</span></div>')
        shots = f'<div class="shots one">{cells}</div>'
        folder_btn = (f'<button class="btn copyp" data-p="{html.escape(str(ROOT.parent / imgs_rel[0]))}">'
                      f"画像の場所をコピー</button>")

    # video_file：Documents からの相対パス。動画を添付する投稿は、画像の代わりに動画の場所をコピーする
    vf = p.get("video_file")
    if vf:
        vpath = (ROOT.parent / vf).resolve()
        vp = html.escape(str(vpath))
        state = "" if vpath.exists() else "（ファイルがありません）"
        shots += (f'<div class="lilink"><b>添付する動画{state}</b><code>{vp}</code>'
                  f'<span>画像は付けず、この動画を添付します</span></div>')
        folder_btn = f'<button class="btn copyp" data-p="{vp}">動画の場所をコピー</button>'

    link_box = link_btns = ""
    lk = p.get("link")
    if lk:
        u = html.escape(lk["url"])
        link_box = (f'<div class="lilink"><b>紹介する記事</b>'
                    f'<a href="{u}" target="_blank" rel="noopener">{html.escape(lk["title"])}</a>'
                    f'<code>{u}</code></div>')
        link_btns = (f'<a class="btn" href="{u}" target="_blank" rel="noopener">記事を開く</a>'
                     f'<button class="btn copyu" data-p="{u}">URLをコピー</button>')
    return f'''
<article class="card">
  <div class="head"><span class="no">LI-{p['no']:02d}</span><h2>{html.escape(p['title'])}</h2>
    <span class="ser ser-li">{html.escape(p.get('angle', ''))}</span>{lead_badge(p)}
    <span class="len len3000"{over}>{n}</span></div>
  {lead_why(p)}
  {sub}
  {shots}
  {link_box}
  <pre class="body" id="{key}">{html.escape(body)}</pre>
  <div class="acts">
    <button class="btn copy go" data-t="{key}">本文をコピー</button>
    {folder_btn}{link_btns}
    <a class="btn li" href="{LI_COMPOSE}" target="_blank" rel="noopener">LinkedInを開く →</a>
  </div>
  <label class="done-row"><input type="checkbox" class="donebox" data-k="{key}"> 投稿済みにする</label>
</article>'''


# ── タブ：アンケート考察（開催後の振り返り。ネガも正直に＋運営の改善視点）──
def card_insight(p, idx):
    key = f"ins-{p['vol']}-{idx}"
    n = x_len(p["body"])
    angle = html.escape(p.get("angle", ""))
    return f'''
<article class="card">
  <div class="head"><span class="no">第{p['vol']}回</span><h2>{html.escape(p['title'])}</h2>
    {f'<span class="ser ser-li">{angle}</span>' if angle else ''}
    <span class="len">{n}</span></div>
  <pre class="body" id="{key}">{html.escape(p['body'])}</pre>
  <div class="acts">
    <button class="btn copy" data-t="{key}">本文をコピー</button>
    <a class="btn go" href="{html.escape(intent(p['body']))}" target="_blank" rel="noopener">Xの下書きを開く →</a>
  </div>
  <label class="done-row"><input type="checkbox" class="donebox" data-k="{key}"> 投稿済みにする</label>
</article>'''


CSS = """
:root{--bg:#f6f7f9;--card:#fff;--tx:#15202b;--mu:#5b6b7b;--ln:#e3e9f0;--ac:#1d9bf0;--li:#0a66c2;}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Noto Sans JP","Yu Gothic UI",sans-serif;background:var(--bg);color:var(--tx);
  line-height:1.7;padding:26px 16px 60px}
.wrap{max-width:1180px;margin:0 auto}
h1{font-size:24px;font-weight:900;margin-bottom:4px}
.lead{font-size:13px;color:var(--mu)}
.tabs{display:flex;gap:8px;margin:18px 0 14px;border-bottom:1px solid var(--ln)}
.tab{font-size:14px;font-weight:700;color:var(--mu);background:none;border:none;cursor:pointer;
  padding:11px 18px;border-bottom:3px solid transparent;font-family:inherit}
.tab.on{color:var(--ac);border-bottom-color:var(--ac)}
.tab .c{font-size:11px;color:var(--mu);font-family:ui-monospace,monospace;margin-left:6px}
.note{font-size:12px;color:var(--mu);background:#fff;border-left:3px solid var(--ac);
  padding:12px 14px;border-radius:8px;margin-bottom:20px}
.pane{display:none}.pane.on{display:block}
.subtabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.subtab{font-size:13.5px;font-weight:700;color:var(--mu);background:#fff;border:1px solid var(--ln);
  border-radius:999px;padding:7px 16px;cursor:pointer;line-height:1.4}
.subtab.on{color:#fff;background:var(--ac);border-color:var(--ac)}
.subtab .c{font-size:11px;font-family:ui-monospace,monospace;margin-left:7px;color:var(--mu)}
.subtab.on .c{color:rgba(255,255,255,.85)}
.subpane{display:none}.subpane.on{display:block}
.sortbar{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:0 0 16px;
  background:#eef3f8;border-radius:10px;padding:9px 14px;font-size:13px;font-weight:700}
.sortbar select{font:inherit;font-weight:700;padding:5px 10px;border:1px solid #cbd5e1;
  border-radius:8px;background:#fff;color:var(--tx)}
.sortbar .th{color:var(--mu);font-weight:500;font-size:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--ln);border-radius:14px;padding:14px;
  display:flex;flex-direction:column;gap:10px}
.head{display:flex;align-items:center;gap:8px}
.no{font-family:ui-monospace,monospace;font-size:11px;background:#eef3f8;color:var(--mu);
  padding:2px 7px;border-radius:6px;white-space:nowrap}
.head h2{font-size:14px;font-weight:700;flex:1}
.len{font-size:11px;color:var(--mu);font-family:ui-monospace,monospace;white-space:nowrap}
.len::after{content:"/280";opacity:.55}
.sub{font-size:11.5px;color:var(--mu);margin-top:-4px}
.badge{font-size:10px;font-weight:700;padding:2px 8px;border-radius:999px;margin-left:4px;white-space:nowrap}
.st-todo{background:#fff3d6;color:#8a5a00}.st-done{background:#e2f7ee;color:#0b7a4b}
.st-posted{background:#eceff3;color:#5b6b7b}
.og{width:100%;border-radius:10px;border:1px solid var(--ln);display:block}
.og.yt{background:#111;color:#bbb;font-size:12px;text-align:center;padding:34px 8px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.shots.one{grid-template-columns:1fr}
.shots img{width:100%;border-radius:8px;border:1px solid var(--ln);display:block}
.shots a.copyf{position:relative;display:block;cursor:copy}
.shots a.copyf.done::after{content:'フォルダのパスをコピー';position:absolute;inset:0;display:flex;
  align-items:center;justify-content:center;background:rgba(0,0,0,.6);color:#fff;font-weight:700;
  font-size:13px;border-radius:8px}
.noimg{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;
  aspect-ratio:16/9;border-radius:8px;border:1px dashed #d9c49a;background:#fffaf0;
  color:#8a5a00;font-size:11px;font-weight:700}
.noimg span{font-weight:400;font-size:10.5px;color:#a58455}
.st-miss{background:#fdeceb;color:#b3261e}
.warn{font-size:11px;color:#b3261e}
.todo{font-size:12px;background:#fffaf0;border:1px solid #f0e0c0;border-radius:10px;padding:9px 11px}
.todo b{display:block;font-size:11.5px;color:#8a5a00;margin-bottom:5px}
.todo ul{margin:0;padding-left:16px}
.todo li{margin:2px 0;line-height:1.6}
.todo li.t-must{color:#b3261e}
.todo li.t-nice{color:#5b6b7b}
.todo.ok{background:#f2fbf6;border-color:#cfe9dc}
.todo.ok b{color:#0b7a4b;margin:0}
.bgroup{margin-bottom:28px}
.bhead{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px;background:#eef3f8;
  border-radius:10px;padding:9px 12px;margin-bottom:12px}
.bhead b{font-size:15px}
.bhead .th{color:var(--mu);font-size:12px}
.body{white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word;font-family:inherit;
  font-size:13px;background:#fafbfc;border:1px solid var(--ln);border-radius:10px;padding:11px 12px;flex:1}
.acts{display:flex;gap:8px;flex-wrap:wrap}
.btn{font-size:12.5px;font-weight:700;border-radius:9px;padding:9px 12px;border:1px solid var(--ln);
  background:#fff;color:var(--tx);cursor:pointer;text-decoration:none;text-align:center;font-family:inherit}
.btn.go{background:var(--ac);border-color:var(--ac);color:#fff;flex:1;min-width:140px}
.btn.li{background:var(--li);border-color:var(--li);color:#fff}
.btn.done{background:#0e9f6e;border-color:#0e9f6e;color:#fff}
.done-row{font-size:11.5px;color:var(--mu);display:flex;align-items:center;gap:6px;cursor:pointer;
  user-select:none;margin-top:-2px}
.card.posted{opacity:.42}
.card.posted .og,.card.posted .shots{filter:grayscale(1)}
.filter{display:flex;align-items:center;gap:14px;margin-bottom:14px;font-size:12.5px;color:var(--mu)}
.filter label{display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none}
.filter .cnt{font-family:ui-monospace,monospace}
body.hide-posted .card.posted{display:none}
.btn.xpost{background:#111;color:#fff;border-color:#111}
.blogcard .head{align-items:flex-start}
.blogcard .head h2{font-size:13.5px;line-height:1.5}
.blogcard .body{font-size:12px;color:var(--mu);max-height:150px;overflow:auto}
.slug{font-family:ui-monospace,monospace;font-size:10px;color:#9db0c2}
.ser{font-size:10px;font-weight:700;padding:1px 7px;border-radius:5px;margin-right:6px}
.ser-tips{background:#e8f1fb;color:#0b3e72}
.ser-cs{background:#efeafd;color:#4b31a8}
.ser-li{background:#e5eff9;color:#0a66c2}
.lead-b{font-size:10px;font-weight:800;padding:1px 7px;border-radius:5px;margin-right:6px}
.lead-A{background:#0a66c2;color:#fff}.lead-B{background:#e5eff9;color:#0a66c2}.lead-C{background:#eee;color:#666}
.leadwhy{font-size:12px;color:#0a66c2;background:#f3f8fd;border-left:3px solid #0a66c2;padding:4px 8px;margin:4px 0 6px}
.st-li{background:#e5eff9;color:#0a66c2}
.libody{background:#f2f7fc;border-color:#cfe0f2}
.libody::before{content:"LinkedIn用（作り方くわしめ）";display:block;font-size:10.5px;font-weight:800;
  color:#0a66c2;margin:-2px 0 6px}
.lilink{font-size:12px;background:#f2f7fc;border:1px solid #cfe0f2;border-radius:10px;padding:9px 11px;
  display:flex;flex-direction:column;gap:3px}
.lilink b{font-size:10.5px;font-weight:800;color:#0a66c2}
.lilink a{color:var(--tx);font-weight:700;text-decoration:none;line-height:1.5}
.lilink a:hover{text-decoration:underline}
.lilink code{font-size:10.5px;color:var(--mu);overflow-wrap:anywhere}
.len140::after{content:"/140"}
.len3000::after{content:"/3000";opacity:.55}
.evgroup{margin-bottom:28px}
.evhead{display:flex;flex-wrap:wrap;align-items:center;gap:10px;background:#eef3f8;
  border-radius:10px;padding:10px 14px;margin-bottom:12px;font-size:13px}
.evhead b{font-size:15px}
.evhead .th{color:var(--mu)}
.evhead a{margin-left:auto;color:var(--ac);font-weight:700;font-size:12px;text-decoration:none;white-space:nowrap}
"""

JS = """
function show(pane){
  document.querySelectorAll('.tab').forEach(x=>x.classList.toggle('on', x.dataset.pane===pane));
  document.querySelectorAll('.pane').forEach(x=>x.classList.toggle('on', x.id===pane));
}
const HASH={'pane-pa45':'#pa45','pane-ab730':'#ab730','pane-announce':'#announce','pane-tips':'#tips','pane-cs':'#cs','pane-mc':'#mc','pane-old':'#old','pane-blog':'#blog','pane-linkedin':'#linkedin','pane-insight':'#insight'};
document.querySelectorAll('.tab').forEach(t=>t.addEventListener('click',()=>{
  show(t.dataset.pane);
  history.replaceState(null,'', HASH[t.dataset.pane]||'#pa45');
}));
for(const [pane,h] of Object.entries(HASH)){ if(location.hash===h) show(pane); }

// localStorage が使えない開き方（data: URL など）でも他の機能を巻き込まないように包む
function lsGet(k){try{return localStorage.getItem(k)}catch(e){return null}}
function lsSet(k,v){try{localStorage.setItem(k,v)}catch(e){}}

// ── ブログタブ：PA／コパスタのサブタブ ──────────────────────
// サブタブはタブ（.pane）ごとに独立させる（ブログとLinkedInで互いに消し合わない）
function subKey(pane){return pane.id==='pane-blog'?'pa45-blog-sub':'pa45-'+pane.id+'-sub';}
document.querySelectorAll('.subtab').forEach(t=>t.addEventListener('click',()=>{
  const pane=t.closest('.pane');
  pane.querySelectorAll('.subtab').forEach(x=>x.classList.toggle('on',x===t));
  pane.querySelectorAll('.subpane').forEach(x=>x.classList.toggle('on',x.id===t.dataset.sub));
  lsSet(subKey(pane),t.dataset.sub);
}));
document.querySelectorAll('.pane').forEach(pane=>{
  const saved=lsGet(subKey(pane));
  if(saved){const t=pane.querySelector('.subtab[data-sub="'+saved+'"]'); if(t)t.click();}
});

// ── ブログタブ：並び順（各グループの中を並べ替える）─────────────
const BSORT={
  rec:(a,b)=>(+a.dataset.nice - +b.dataset.nice) || (a.dataset.mod<b.dataset.mod?1:-1),
  newest:(a,b)=>(a.dataset.mod<b.dataset.mod?1:(a.dataset.mod>b.dataset.mod?-1:0)),
  oldest:(a,b)=>(a.dataset.mod>b.dataset.mod?1:(a.dataset.mod<b.dataset.mod?-1:0)),
  short:(a,b)=>(+a.dataset.chars - +b.dataset.chars),
  long:(a,b)=>(+b.dataset.chars - +a.dataset.chars),
  pid:(a,b)=>(+a.dataset.pid - +b.dataset.pid)
};
(function(){
  const sel=document.getElementById('bsort');
  if(!sel) return;
  function apply(){
    const f=BSORT[sel.value]||BSORT.rec;
    document.querySelectorAll('#pane-blog .bgroup .grid').forEach(g=>{
      Array.from(g.children).sort(f).forEach(c=>g.appendChild(c));
    });
    lsSet('pa45-blog-sort',sel.value);
  }
  const saved=lsGet('pa45-blog-sort');
  if(saved&&BSORT[saved]) sel.value=saved;
  sel.addEventListener('change',apply);
  apply();
})();
function flash(b,msg){const o=b.textContent;b.textContent=msg;b.classList.add('done');
  setTimeout(()=>{b.textContent=o;b.classList.remove('done')},1500);}
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{
  await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);
  flash(b,'コピーしました');
}));
document.querySelectorAll('.copy3,.copyp').forEach(b=>b.addEventListener('click',async()=>{
  await navigator.clipboard.writeText(b.dataset.p);
  flash(b,'パスをコピー');
}));
document.querySelectorAll('.copyu').forEach(b=>b.addEventListener('click',async()=>{
  await navigator.clipboard.writeText(b.dataset.p);
  flash(b,'URLをコピー');
}));
// 画像サムネをクリック → 画像を開かずに、その回の画像フォルダのパスをコピー
document.querySelectorAll('a.copyf').forEach(a=>a.addEventListener('click',async e=>{
  e.preventDefault();
  await navigator.clipboard.writeText(a.dataset.p);
  a.classList.add('done');setTimeout(()=>a.classList.remove('done'),1500);
}));

// 投稿済みチェック（このPCのブラウザに保存。35本を数ヶ月かけて回すための進捗管理）
const KEY='pa45-x-posted';
const posted=new Set(JSON.parse(lsGet(KEY)||'[]'));
function count(){
  const n=[...document.querySelectorAll('.donebox:not(.nocount)')].filter(c=>!c.checked).length;
  document.getElementById('remain').textContent=n;
}
document.querySelectorAll('.donebox').forEach(cb=>{
  const card=cb.closest('.card');
  if(posted.has(cb.dataset.k)){cb.checked=true;card.classList.add('posted');}
  cb.addEventListener('change',()=>{
    card.classList.toggle('posted',cb.checked);
    cb.checked?posted.add(cb.dataset.k):posted.delete(cb.dataset.k);
    lsSet(KEY,JSON.stringify([...posted]));
    count();
  });
});
document.getElementById('hideposted').addEventListener('change',e=>{
  document.body.classList.toggle('hide-posted',e.target.checked);
});
count();
"""


def main():
    pa45 = load_pa45()
    ab730 = load_pa45("x-ab730-rotation.md")
    tips = json.loads((ROOT / "data" / "x-tips-board.json").read_text(encoding="utf-8"))["items"]

    tips_data = json.loads((ROOT / "data" / "x-tips-board.json").read_text(encoding="utf-8"))
    snote = tips_data.get("series_note", {})
    pa_tips = [t for t in tips if t.get("series", "tips") == "tips"]
    # 表示順：order（小さいほど上＝保存したくなる実務ネタを前に）→ 無ければ vol 降順で後ろに
    pa_tips.sort(key=lambda t: (t.get("order", 10000), -t["vol"]))
    cs = [t for t in tips if t.get("series") == "copasta"]
    mc = [t for t in tips if t.get("series") == "m365copilot"]
    mc.sort(key=lambda t: t["vol"])
    # 旧在庫（別タブ）。並びは退避前と同じ
    pa_old = [t for t in tips if t.get("series") == "tips_old"]
    pa_old.sort(key=lambda t: (t.get("order", 10000), -t["vol"]))
    mc_old = [t for t in tips if t.get("series") == "m365copilot_old"]

    bf = ROOT / "data" / "blog-board.json"
    blog = json.loads(bf.read_text(encoding="utf-8"))["items"] if bf.exists() else []
    n_draft = sum(1 for b in blog if b["status"] in ("draft", "pending"))

    # 仕上げ→予約投稿の進み具合で4つに分ける
    def _must(b):
        return sum(1 for t in (b.get("todos") or []) if t.startswith("★"))

    # まず直近1か月ぶんを片付ける運用なので、それより古い下書きは別枠にまとめる
    CUT = (datetime.now(timezone(timedelta(hours=9))) - timedelta(days=31)).strftime("%Y-%m-%d")

    def _recent(b):
        return (b.get("modified") or "") >= CUT

    def bgroup(title, note, rows):
        if not rows:
            return ""
        return (f'<div class="bgroup"><div class="bhead"><b>{title}</b>'
                f'<span class="th">{note}</span>'
                f'<span class="th">{len(rows)}本</span></div>'
                f'<div class="grid">{"".join(card_blog(b) for b in rows)}</div></div>')

    def blog_pane(rows):
        """1つのシリーズぶんのブログ一覧HTMLと、直近の本数を返す。"""
        b_future = [b for b in rows if b["status"] == "future"]
        drafts = [b for b in rows if b["status"] in ("draft", "pending")]
        b_ready = [b for b in drafts if _recent(b) and not _must(b)]
        b_fix = [b for b in drafts if _recent(b) and _must(b)]
        b_old = [b for b in drafts if not _recent(b)]
        b_rest = [b for b in rows if b["status"] not in ("draft", "pending", "future")]
        b_old.sort(key=lambda b: b.get("modified") or "", reverse=True)
        b_ready.sort(key=lambda b: b.get("modified") or "", reverse=True)
        b_fix.sort(key=lambda b: (_must(b), -int((b.get("modified") or "0").replace("-", ""))))
        h = (
            bgroup("予約投稿ずみ", "あとは日時が来るのを待つだけ", b_future)
            + bgroup("仕上げれば出せる", "機械チェックは通過。読み直して予約投稿へ", b_ready)
            + bgroup("直しが要る", "赤い項目を消してから予約投稿", b_fix)
            + bgroup("旧い下書き（1か月以上前）", "今の運用の対象外。手を付けるならタイトル・スラッグから", b_old)
            + bgroup("ネタ・公開済み", "参考", b_rest)
        )
        return h or '<p class="lead">この区分の記事はありません。</p>', len(b_ready), len(b_fix)

    blog_pa = [b for b in blog if blog_series(b) == "pa"]
    blog_cs = [b for b in blog if blog_series(b) == "cs"]
    pa_html, pa_ready, pa_fix = blog_pane(blog_pa)
    cs_html, cs_ready, cs_fix = blog_pane(blog_cs)

    # 開催告知は「次回イベント」を常に自動表示。
    #  - upcoming-event.json（Haruが次回connpass作成時に更新）の vol を対象にする。
    #  - announce-events.json にその vol の手動エントリがあれば優先（良い文言を入れたいとき）。
    #  - 無ければ upcoming-event.json から自動生成（140字に自動フィット）。
    af = ROOT / "data" / "announce-events.json"
    ann_manual = json.loads(af.read_text(encoding="utf-8"))["events"] if af.exists() else []
    upf = ROOT / "data" / "config" / "upcoming-event.json"
    ann = []
    # 開催後処理のあと次の回を登録するまでは upcoming-event.json が {} になる → 手動エントリの最新回を出す
    up = json.loads(upf.read_text(encoding="utf-8")) if upf.exists() else {}
    if up.get("vol"):
        uv = int(up["vol"])
        manual = next((e for e in ann_manual if int(e.get("vol", -1)) == uv), None)
        ann = [manual] if manual else [derive_announce_from_upcoming(up)]
        # 前回の開催後処理が済む前に次の回を告知したいとき（upcomingはまだ進められない）は、
        # announce-events.json にある「upcomingより先の回」を優先して出す。
        # 開催日を過ぎた回は出さない（開催後処理が遅れても、告知は次の回だけになるように）。
        import datetime as _dt
        _today = _dt.date.today().isoformat()
        ahead = sorted((e for e in ann_manual if int(e.get("vol", -1)) > uv
                        and not e.get("series")
                        and e.get("date", "9999") >= _today), key=lambda e: e["vol"])
        if ahead:
            ann = ahead
        # PA45 の次回が過ぎていて（休止中など）、ほかのシリーズ（AB-730 など）に
        # これからの回があれば、そちらを日付順に出す。
        if all(e.get("date", "") < _today for e in ann):
            other = sorted((e for e in ann_manual if e.get("series")
                            and e.get("date", "") >= _today), key=lambda e: e["date"])
            if other:
                ann = other
    else:
        ann = sorted(ann_manual, key=lambda e: e["vol"])[-1:]
    n_ann = len(ann) * 4

    lif = ROOT / "data" / "linkedin-board.json"
    lidata = json.loads(lif.read_text(encoding="utf-8")) if lif.exists() else {}
    linkedin = lidata.get("items", [])
    li_note = lidata.get("note", "")
    li_tokens = _insight_tokens()
    # サブタブ（group）ごとに分ける。groups に無い group の投稿は「その他」に入れる
    li_groups = list(lidata.get("groups", []))
    known = {g["id"] for g in li_groups}
    if any(p.get("group") not in known for p in linkedin):
        li_groups.append({"id": "other", "label": "その他", "note": ""})
    li_subtabs = li_panes = ""
    for gi, g in enumerate(li_groups):
        rows = [p for p in linkedin
                if p.get("group") == g["id"] or (g["id"] == "other" and p.get("group") not in known)]
        if any(p.get("lead") for p in rows):
            rows.sort(key=lead_key)
        on = " on" if gi == 0 else ""
        li_subtabs += (f'<button class="subtab{on}" data-sub="lp-{g["id"]}">{html.escape(g["label"])}'
                       f'<span class="c">{len(rows)}本</span></button>')
        gnote = f'<p class="lead" style="margin-bottom:12px">{g["note"]}</p>' if g.get("note") else ""
        li_panes += (f'<div class="subpane{on}" id="lp-{g["id"]}">{gnote}'
                     f'<div class="grid">{"".join(card_linkedin(p, li_tokens) for p in rows)}</div></div>')

    extra = load_extra_tab()
    bx_subtabs, bx_panes, bx_pub = build_blogx()

    inf = ROOT / "data" / "insight-posts.json"
    insdata = json.loads(inf.read_text(encoding="utf-8")) if inf.exists() else {}
    ins_posts = insdata.get("items", [])
    # 新しい回を上に。回の中は元の並び（考察A→B→C→D）を保つ
    ins_posts = sorted(enumerate(ins_posts), key=lambda t: (-int(t[1]["vol"]), t[0]))
    ins_posts = [x[1] for x in ins_posts]
    ins_cards = "".join(card_insight(p, i) for i, p in enumerate(ins_posts))

    page = f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<title>PA45 X投稿ボード</title>
<style>{CSS}{extra.get("css", "")}</style></head><body><div class="wrap">
<h1>X投稿ボード</h1>
<p class="lead">切り口ローテと技術Tipsの在庫。投稿ボタンを押すのは自分。<br>
<b>ビルド: {BUILT_AT}</b>　※この時刻が古いときは <b>Ctrl+Shift+R</b> で再読み込み。</p>

<div class="tabs">
  <button class="tab on" data-pane="pane-pa45">PA45（切り口）<span class="c">{len(pa45)}本</span></button>
  <button class="tab" data-pane="pane-ab730">AB-730 勉強会<span class="c">{len(ab730)}本</span></button>
  <button class="tab" data-pane="pane-announce">開催告知<span class="c">{n_ann}本</span></button>
  <button class="tab" data-pane="pane-tips">X技術Tips<span class="c">{len(pa_tips)}本</span></button>
  <button class="tab" data-pane="pane-cs">コパスタ<span class="c">{len(cs)}本</span></button>
  <button class="tab" data-pane="pane-mc">M365 Copilot<span class="c">{len(mc)}本</span></button>
  <button class="tab" data-pane="pane-old">旧在庫<span class="c">PA {len(pa_old)}／M365 {len(mc_old)}</span></button>
  <button class="tab" data-pane="pane-blog">ブログ<span class="c">PA {pa_ready + pa_fix}／コパスタ {cs_ready + cs_fix}</span></button>
  <button class="tab" data-pane="pane-blogx">ブログ紹介<span class="c">公開{bx_pub}本</span></button>
  <button class="tab" data-pane="pane-linkedin">LinkedIn<span class="c">{len(linkedin)}本</span></button>
  <button class="tab" data-pane="pane-insight">考察<span class="c">{len(ins_posts)}本</span></button>
  {extra.get("tab", "")}
</div>

<div class="filter">
  <span>未投稿 <b class="cnt" id="remain">-</b> 本</span>
  <label><input type="checkbox" id="hideposted"> 投稿済みを隠す</label>
</div>

<section class="pane on" id="pane-pa45">
  <div class="note">
    <b>「Xの下書きを開く」</b>で本文入りの投稿画面が開きます。そのまま投稿するか、<b>Escape →「保存」</b>で下書きへ。<br>
    リンク先は全ページ専用OGPを設定済みなので、貼るとカードが出ます。週2本くらい、同じ切り口が続かないように混ぜる。開催週は16（募集）を必ず1本。
  </div>
  <div class="grid">{"".join(card_pa45(p) for p in pa45)}</div>
</section>

<section class="pane" id="pane-ab730">
  <div class="note">
    <b>AB-730 勉強会</b>（M365 Copilot の資格 AB-730 の勉強会）の投稿です。PA45 の回番号・累計とは別に数えています。<br>
    数字は data/surveys/ab730-NN.json の実測値だけ。自由記述は感想だけを使い、職場の困りごとは載せません。原稿＝data/drafts/x-ab730-rotation.md
  </div>
  <div class="grid">{"".join(card_pa45(p, key="ab730", pid="ab", ogp_base="pa45/assets/ogp/") for p in ab730)}</div>
</section>

<section class="pane" id="pane-announce">
  <div class="note">
    <b>勉強会の開催告知（PA45／AB-730。次の回を自動で表示）。</b>1回につき4本（<b>①前回終了直後 → ②開催週の月曜 → ③当日の昼 → ④開催15分前</b>）を用意しています。<br>
    どれも<b>connpassのイベントURL入り</b>なので、貼るとOGPカード（サムネイル）が自動で出ます。全部140字以内。<br>
    新しい回は connpass でイベントを作ったら <code>data/announce-events.json</code> に1件足して <code>python scripts/build-x-board.py</code>。
  </div>
  {"".join(group_announce(e) for e in ann) or '<p class="lead">告知対象の回がありません。data/announce-events.json に追加してください。</p>'}
</section>

<section class="pane" id="pane-tips">
  <div class="note">
    Power Automateの時短ワザ（#PowerAutomate）。Vol.180 からは切り口を作り直した<b>4枚組</b>です（4枚とも1ツイートに添付）。それまでの在庫は「旧在庫」タブにあります。<br>
    各回の画像は <code>Documents\\pa45-x-images\\フォルダ名\\</code> に1か所にまとめてあります。<b>画像をクリック（または「画像フォルダをコピー」）でそのフォルダのパスがコピーされます</b>。<br>
    <b>「Xの下書きを開く」→ 画像ボタン → ファイル選択のアドレス欄にフォルダのパスを貼り付け → Ctrl+A</b>で全部まとめて選べます。<br>
    <b>LinkedInにも同じ内容を出せます</b>（自分の投稿の再利用はOK）。<b>本文をコピー →「LinkedInを開く」→ 貼り付け → 画像で同じ2枚を添付</b>。<br>
    Vol番号＝フォルダ番号（Vol.69以降が一致）。
  </div>
  <div class="grid">{"".join(card_tips(t) for t in pa_tips)}</div>
</section>

<section class="pane" id="pane-cs">
  <div class="note">{snote.get("copasta", "Copilot Studio（コパスタ）シリーズ。画像2枚を1ツイートに一緒に添付します。")}</div>
  <div class="grid">{"".join(card_tips(c) for c in cs)}</div>
</section>

<section class="pane" id="pane-mc">
  <div class="note">{snote.get("m365copilot", "Microsoft 365 Copilot の時短ワザ（#M365Copilot）。画像2枚を1ツイートに一緒に添付します。")}</div>
  <div class="grid">{"".join(card_tips(m) for m in mc)}</div>
</section>

<section class="pane" id="pane-old">
  <div class="note">2026-11-19 に切り口を作り直したため、それまでの未投稿の在庫をここへ移しました。消してはいません。本文・画像・投稿済みのチェックはそのままです。<br>
    X技術Tips は Vol.180 から、M365 Copilot は #10 から、新しい切り口の4枚組で作り直しています。</div>
  <div class="subtabs">
    <button class="subtab on" data-sub="old-pa">Power Automate（旧）<span class="c">{len(pa_old)}本</span></button>
    <button class="subtab" data-sub="old-mc">M365 Copilot（旧）<span class="c">{len(mc_old)}本</span></button>
  </div>
  <div class="subpane on" id="old-pa"><div class="grid">{"".join(card_tips(t) for t in pa_old)}</div></div>
  <div class="subpane" id="old-mc"><div class="grid">{"".join(card_tips(m) for m in mc_old)}</div></div>
</section>

<section class="pane" id="pane-blog">
  <div class="note">
    automate136.com の投稿状況。<b>状態はWordPressから直接取得</b>しているので、ここが今の実態です。<br>
    <b>Power Automate と コパスタ（Copilot Studio）でタブを分けています。</b>まず PA から、上から順に1本ずつ仕上げて、WordPressの「公開」→<b>日時を指定して予約投稿</b>していく用。<br>
    <b>並び順</b>は下のプルダウンで変えられます（どのグループの中も同じ順に並べ替わります）。
    対象は<b>直近1か月に書いた下書き</b>。それより古いものは各タブの「旧い下書き」にまとめてあります。
    <span style="color:#b3261e">赤い項目＝直さないと出せないもの</span>（アイキャッチ・スラッグ・免責・禁止語など）、グレー＝できれば直したいもの。<br>
    最新にするには <code>python scripts/fetch-blog-status.py</code> → <code>python scripts/build-x-board.py</code>。
    <b>予約投稿の設定は必ずプレビュー確認のうえ自分で。</b><br>
    黒い<b>「Xに投稿」</b>を押すと、ブログ紹介タブと同じ本文が入ったXの投稿画面が開きます（投稿ボタンを押すのは自分）。
    <b>「公開前」</b>と付いた記事はURLがまだ開けないので、Xでは <b>Escape →「保存」</b>で下書きに置くところまで。
    振り分けが違うときは <code>data/blog-board.json</code> のその記事に <code>"series": "pa"</code> か <code>"cs"</code> を書けば固定できます。
  </div>

  <div class="subtabs">
    <button class="subtab on" data-sub="bp-pa">Power Automate<span class="c">直近{pa_ready + pa_fix}本・出せる{pa_ready}本</span></button>
    <button class="subtab" data-sub="bp-cs">コパスタ（Copilot Studio）<span class="c">直近{cs_ready + cs_fix}本・出せる{cs_ready}本</span></button>
  </div>

  <div class="sortbar">
    <label for="bsort">並び順</label>
    <select id="bsort">
      <option value="rec">仕上げやすい順（直しが少ない順）</option>
      <option value="newest">更新が新しい順</option>
      <option value="oldest">更新が古い順</option>
      <option value="short">文字数が少ない順</option>
      <option value="long">文字数が多い順</option>
      <option value="pid">記事ID順（古い記事から）</option>
    </select>
    <span class="th">上から順に片付けていく用。選んだ順番はこのブラウザに残ります。</span>
  </div>

  <div class="subpane on" id="bp-pa">{pa_html}</div>
  <div class="subpane" id="bp-cs">{cs_html}</div>
</section>

<section class="pane" id="pane-blogx">
  <div class="note">
    <b>ブログ記事を X で紹介する用。</b>automate136.com の記事を、カテゴリごとに並べています。<b>公開済みの記事は、いつでも「Xの下書きを開く」から投稿できます。</b><br>
    本文は<b>【ブログ記事】 → 短い見出し → 短い説明と箇条書き → 記事のURL → タグ</b>です。記事の正式なタイトルは、URLを貼ると出るカード（アイキャッチ）に表示されます。<br>
    説明は <code>data/blog-x-blurbs.json</code> に記事IDごとに置いてあります。直したいときはそこを書き換えます。説明がない記事は、タイトルとURLを140字に収めた短い形です。<br>
    説明つきの本文は文字数で切っていません。右上の数字はXの重み付き文字数で、<b>「長文（280超）」の印が付いたものは長文投稿（Xプレミアム）が必要</b>です。<br>
    予約投稿ずみ・下書きの記事は、本文だけ先に用意してあります（公開されるまでURLは開けません）。<br>
    投稿したら<b>「Xに投稿済みにする」</b>にチェック。上の「投稿済みを隠す」で、まだ紹介していない記事だけにできます。<br>
    本文を書き直したい記事は <code>data/blog-x-overrides.json</code> に <code>{{"スラッグ": "本文"}}</code> を足すと、そちらが優先されます。
    最新にするには <code>python scripts/fetch-blog-status.py</code> → <code>python scripts/build-x-board.py</code>（毎晩の自動更新でも反映されます）。
  </div>
  <div class="subtabs">{bx_subtabs}</div>
  {bx_panes}
</section>

<section class="pane" id="pane-linkedin">
  <div class="note">
    {li_note or "LinkedIn投稿の在庫（切り口ローテ）。"}<br>
    追加は <code>data/linkedin-board.json</code> に1件足して <code>python scripts/build-x-board.py</code>。
  </div>
  <div class="subtabs">{li_subtabs}</div>
  {li_panes}
</section>

<section class="pane" id="pane-insight">
  <div class="note">
    <b>各回のアンケート考察。</b>その回の結果（理解度・役立ち度・自由コメント）から、<b>良かった点だけでなく難しかった点も正直に</b>拾い、<b>「伝える側としてどう改善するか」</b>を1本ずつ短くまとめたもの。全部140字以内。<br>
    盛らない・脚色しない。新しい回は週次タスクが <code>data/insight-posts.json</code> に足して自動生成します（手で足すときは1件書いて <code>python scripts/build-x-board.py</code>）。
  </div>
  <div class="grid">{ins_cards or '<p class="lead">考察の下書きがありません。data/insight-posts.json に追加してください。</p>'}</div>
</section>

{extra.get("pane", "")}

</div><script>{JS}</script></body></html>'''

    OUT.write_text(page, encoding="utf-8")
    print(f"[OK] {OUT}")
    print(f"  PA45 {len(pa45)}本 / AB-730 {len(ab730)}本 / 開催告知 {n_ann}本（{len(ann)}回×4）"
          f" / X技術Tips {len(pa_tips)}本 / コパスタ {len(cs)}本 / M365 Copilot {len(mc)}本"
          f" / ブログ {len(blog)}本（下書き{n_draft}｜PA {len(blog_pa)}・コパスタ {len(blog_cs)}）"
          f" / LinkedIn {len(linkedin)}本")
    for e in ann:
        for slot, body in ann_bodies(e):
            print(f"    第{e['vol']}回 {slot['when']}: {c140(body)}字")


if __name__ == "__main__":
    main()
