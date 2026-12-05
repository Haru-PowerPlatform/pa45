#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""コパスタ記事＝「AB-730 勉強記録：Copilot の4つの場所とエージェント設定の見分け方」。
- 立ち位置：M365 Copilot 講師の準備として受けた AB-730 の勉強記録。発信の1本目。
- 試験・練習問題の問題文と選択肢は載せない（試験の規約と著作権）。図と説明は自分の言葉。
- 仕様は 2026-10-16 に Microsoft Learn／Microsoft サポートを開いて確認したものだけ。未確認は「要確認」と本文に書く。
- 恒久ルール準拠：cs-preface／現在地バー＋節ゴール(_navkit)／mb-term(用語)／句点改行／図解／末尾免責。
- 図とアイキャッチは make_assets.py が生成元。
- WordPress下書き。status:draft固定（自動公開しない）。post_state.jsonで同ID上書き。

  python build_article.py          # article.html を作るだけ
  python build_article.py --push   # 画像アップ＋WP下書きを作成/更新
"""
import sys as _wc_sys, os as _wc_os
_wc_sys.path.insert(0, _wc_os.path.dirname(_wc_os.path.dirname(_wc_os.path.abspath(__file__))))
from _workcta import work_cta as _work_cta  # 2026-11-05 研修・導入のご相談ボックスは共通部品に統一
import base64, requests, pathlib, re, json, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
STATE = HERE / "post_state.json"
PUSH = "--push" in sys.argv

TITLE = "AB-730 勉強記録：Copilot の4つの場所とエージェント設定の見分け方"
SLUG  = "ab-730-copilot-places-agent-settings"
CAT   = 92   # CopilotStudio

IMG = {
    "eyecatch":   HERE / "assets" / "eyecatch.png",
    "fig-places": HERE / "assets" / "fig-places.png",
    "fig-fridge": HERE / "assets" / "fig-fridge.png",
    "fig-agent":  HERE / "assets" / "fig-agent.png",
}

CSS = """
<style>
.mb-body > p{margin:1.9em 0!important;line-height:2.05!important;}
.mb-body > h2{margin-top:2.8em!important;}
.mb-body > h3{margin-top:2.4em!important;}
.mb-body > ul{margin:1.7em 0!important;line-height:2.0;}
.mb-body > ul li{margin:.55em 0;}
.mb-lead{line-height:2.1;}
.hl-marker{background:linear-gradient(transparent 58%,#e9d5ff 58%);font-weight:700;padding:0 .12em;border-radius:2px;}
.mb-intro{background:#f6f4fb;border:1px solid #e0d7f3;border-left:5px solid #a78bda;border-radius:10px;padding:13px 18px;margin:4px 0 30px;font-size:.9em;color:#5b4a7a;line-height:1.8;}
.mb-fig{margin:44px 0;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#e7e0f5;border:1px solid #d0c4ec;border-radius:16px;padding:18px 16px 12px;box-shadow:0 2px 8px rgba(76,29,149,.08);}
.mb-fig img{width:100%;max-width:860px;height:auto;display:block;margin:0 auto;background:#fff;border-radius:10px;box-shadow:0 4px 14px rgba(91,33,182,.16);}
.mb-fig figcaption{font-size:1.02em;color:#5b4a7a;margin-top:12px;line-height:1.8;}
.mb-cards{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:30px 0;}
.mb-cards.c3{grid-template-columns:1fr 1fr 1fr;}
.mb-cards .cd{background:#fff;border:1px solid #e4dbf6;border-left:5px solid #8b5cf6;border-radius:12px;padding:15px 17px;box-shadow:0 2px 8px rgba(76,29,149,.07);}
.mb-cards .cd.ab{border-left-color:#2563EB;}
.mb-cards .cd.ag{border-left-color:#0d7d74;}
.mb-cards .cd .cd-t{display:block;color:#5b21b6;font-weight:800;font-size:1.02em;margin-bottom:6px;}
.mb-cards .cd.ab .cd-t{color:#1e40af;}
.mb-cards .cd.ag .cd-t{color:#0d6b68;}
.mb-cards .cd .cd-d{font-size:.9em;color:#4b5563;line-height:1.65;}
@media(max-width:700px){.mb-cards,.mb-cards.c3{grid-template-columns:1fr;}}
.mb-cmpwrap{overflow-x:auto;margin:26px 0;}
.mb-cmp{width:100%;border-collapse:collapse;font-size:.95em;min-width:620px;border-radius:12px;overflow:hidden;box-shadow:0 2px 8px rgba(76,29,149,.07);}
.mb-cmp th,.mb-cmp td{padding:12px 15px;text-align:left;border-bottom:1px solid #ece4f9;line-height:1.7;vertical-align:top;}
.mb-cmp thead th{font-weight:800;font-size:.92em;}
.mb-cmp thead th.h-obs{background:#f5f5f7;color:#4b5563;}
.mb-cmp thead th.h-ab{background:#eaf1fd;color:#1e40af;}
.mb-cmp thead th.h-ag{background:#e9f6f4;color:#0d6b68;}
.mb-cmp thead th.h-cs{background:#f3eefc;color:#5b21b6;}
.mb-cmp tbody th{background:#fafafb;color:#4b5563;font-weight:700;font-size:.9em;white-space:nowrap;width:1%;}
.mb-cmp td.c-ag{color:#1f4f4c;}
.mb-cmp td.c-cs{color:#3b2a5a;}
.mb-cmp td .no{color:#9aa1ac;}
.mb-cmp tr:last-child td,.mb-cmp tr:last-child th{border-bottom:none;}
.mb-point{background:#f7f4fd;border-left:6px solid #8b5cf6;border-radius:8px;padding:18px 24px;margin:36px 0;line-height:2.1;}
.mb-note{background:#fffdf5;border:2px solid #ffd54f;border-radius:12px;padding:18px 24px;margin:38px 0;line-height:2.1;}
.mb-note .nt-ttl{font-weight:700;color:#e8920c;margin:0 0 14px;}
.mb-term{background:#f4f8ff;border:1px solid #cfe0f7;border-left:5px solid #3b82f6;border-radius:10px;padding:14px 20px;margin:26px 0;font-size:.94em;color:#25405e;line-height:1.9;}
.mb-term .tm{font-weight:800;color:#1e40af;margin-right:.4em;}
.mb-myth{background:#fff;border:1px solid #f0d7d0;border-left:5px solid #d9573c;border-radius:12px;padding:16px 20px;margin:20px 0;box-shadow:0 2px 8px rgba(160,60,40,.06);}
.mb-myth .my-x{font-size:.8em;font-weight:800;color:#a3341f;letter-spacing:.08em;display:block;margin-bottom:4px;}
.mb-myth .my-s{font-weight:800;font-size:1.02em;color:#2c2340;display:block;margin-bottom:8px;}
.mb-myth .my-r{font-size:.94em;color:#4b5563;line-height:1.85;}
.mb-check{border:1px solid #ddd0f2;border-radius:14px;padding:22px 26px;background:#fff;margin:40px 0;}
.mb-check .ck-ttl{margin:0 0 14px;font-weight:800;font-size:1.05em;color:#5b21b6;}
.mb-check label{display:flex;align-items:flex-start;gap:10px;line-height:1.7;font-size:1em;margin:10px 0;}
.mb-check input{margin-top:4px;width:16px;height:16px;accent-color:#7c3aed;flex-shrink:0;}
.mb-src{background:#fafafb;border:1px solid #e7e4ef;border-radius:12px;padding:18px 24px;margin:34px 0;font-size:.88em;color:#5b5470;line-height:1.9;}
.mb-src .sc-ttl{font-weight:800;color:#3f3557;margin:0 0 10px;}
.mb-src ul{margin:0;padding-left:1.3em;}
.mb-src li{margin:.35em 0;}
.mb-src a{color:#5b21b6;font-weight:700;}
.mb-cta{margin:42px 0;padding:18px 22px;border-radius:16px;text-align:center;}
.mb-cta.pa{background:linear-gradient(135deg,#eaf2fc,#d8e8fa);border:1px solid #b8d3ef;}
.mb-cta.yt{background:#fff5f5;border:1px solid #f4c2c2;}
.mb-cta .cta-ttl{font-weight:800;font-size:1.08em;margin:0 0 6px;color:#14528f;}
.mb-cta.yt .cta-ttl{color:#b91c1c;}
.mb-cta p{margin:0 0 12px;font-size:.92em;color:#475569;line-height:1.7;}
.mb-btn{display:inline-block;text-decoration:none;font-weight:800;font-size:.98em;padding:12px 28px;border-radius:50px;color:#fff!important;}
.mb-btn.pa{background:linear-gradient(135deg,#2a7dd4,#14528f);box-shadow:0 4px 14px rgba(42,125,212,.4);}
.mb-btn.yt{background:linear-gradient(135deg,#ef4444,#b91c1c);box-shadow:0 4px 14px rgba(239,68,68,.35);}
.mb-cta .cta-sub{display:block;margin-top:10px;font-size:.82em;color:#64748b;}
.speech-balloon{line-height:1.95;}
.cs-preface{background:#eef7f1;border:1px solid #cfe8db;border-left:5px solid #5f8a6e;border-radius:10px;padding:14px 18px;margin:0 0 26px;font-size:.86em;color:#3d5647;line-height:1.85;}
.cs-preface b{color:#2f6b4f;}
.cs-preface a{color:#1d4ed8;font-weight:700;}
</style>
"""

def jp(t): return re.sub(r'。(?![」）】、\s<]|$)', '。<br>', t)

# --- 現在地バー・節ゴール・吹き出し（articles/_navkit.py 共通） ---
import sys as _sys
_sys.path.insert(0, str(ROOT / "articles"))
from _navkit import NAV_CSS, make_nav, make_bubble
NAVSTEPS = ['勉強の経過', '4つの場所', '冷蔵庫とまな板', 'エージェントの設定', '覚え方']
nav, goal = make_nav(NAVSTEPS, jp)
bubble = make_bubble(jp)
CSS = CSS.replace("</style>", NAV_CSS + "</style>")

def fig(src, caption, alt=""):
    return f'\n\n<figure class="mb-fig"><img src="{src}" alt="{alt}" /><figcaption>{caption}</figcaption></figure>'
def cards(items, c3=False):
    cs = "".join(f'<div class="cd{" "+c if c else ""}"><span class="cd-t">{t}</span><span class="cd-d">{jp(d)}</span></div>' for t, d, c in items)
    return f'\n\n<div class="mb-cards{" c3" if c3 else ""}">{cs}</div>'
def table(head, rows):
    th = "".join(f'<th class="h-obs">{h}</th>' for h in head)
    body = "".join("<tr><th>" + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'\n\n<div class="mb-cmpwrap"><table class="mb-cmp"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'
P  = lambda t: f"\n\n<p>{jp(t)}</p>"
PL = lambda t: f'\n\n<p class="mb-lead">{jp(t)}</p>'
H2 = lambda t: f"\n\n<h2>{t}</h2>"
H3 = lambda t: f"\n\n<h3>{t}</h3>"
NB = "\n\n&nbsp;"
def ul(items): return "\n\n<ul>" + "".join(f"\n<li>{jp(i)}</li>" for i in items) + "\n</ul>"
def point(t): return f'\n\n<div class="mb-point">{jp(t)}</div>'
def note(ttl, t): return f'\n\n<div class="mb-note"><p class="nt-ttl">{ttl}</p>{jp(t)}</div>'
def term(name, t): return f'\n\n<div class="mb-term"><span class="tm">{name}</span>{jp(t)}</div>'
def sources(items):
    li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a>（{d} 確認）</li>' for t, u, d in items)
    return (f'\n\n<div class="mb-src"><p class="sc-ttl">この記事で確認した公式ページ</p><ul>{li}</ul>'
            '<p style="margin:12px 0 0;">画面の名前や使える機能は更新が続きます。<br>使う前に、上のページを開き直してご確認ください。</p></div>')

# 2026-10-14 以降の標準：PA45/YouTube の案内はやめ、受注ページへの案内1つ
WORK_URL = "https://haru-powerplatform.github.io/pa45/work/"
def cta_work():
    return (('\n\n' + _work_cta(state.get("post_id") or "")))

# ---- WP ----
state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"post_id": None, "media": {}}
U = {}
if PUSH:
    env = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1); env[k.strip()] = v.strip()
    WP = env["WP_URL"].rstrip("/")
    auth = base64.b64encode(f"{env['WP_USER']}:{env['WP_PASS']}".encode()).decode()
    H = {"Authorization": f"Basic {auth}"}

    def upload(key):
        if key in state["media"]:
            return state["media"][key]["url"]
        p = IMG[key]
        mh = dict(H); mh["Content-Disposition"] = f'attachment; filename="ab730-{key}.png"'; mh["Content-Type"] = "image/png"
        r = requests.post(f"{WP}/wp-json/wp/v2/media", headers=mh, data=p.read_bytes(), timeout=180)
        r.raise_for_status(); j = r.json()
        state["media"][key] = {"id": j["id"], "url": j["source_url"]}
        print("uploaded", key, "->", j["id"]); return j["source_url"]

    for k in IMG:
        U[k] = upload(k)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
else:
    for k in IMG:
        U[k] = state["media"].get(k, {}).get("url") or ("file:///" + str(IMG[k]).replace("\\", "/"))

# ---- 本文 ----
H_ = []; a = H_.append

a('<div class="cs-preface"><b>AB-730 の勉強中に、取り違えやすかったところを整理した記録</b>です。<br>'
  '試験と練習問題の問題文・選択肢は、試験の規約と著作権の関係で載せていません。<br>'
  '図と説明は、自分の言葉でまとめ直しました。<br>'
  '製品の仕様は 2026年10月16日に Microsoft Learn とサポートページを開いて確認しました。<br>'
  '最新の正確な情報は <a href="https://learn.microsoft.com/ja-jp/microsoft-365/copilot/" target="_blank" rel="noopener">Microsoft 公式（Microsoft Learn）</a> をご確認ください。</div>')
a('\n\n<div class="mb-intro">Microsoft 365 Copilot には、似た役割に見える場所が4つあります。<br>'
  'プロンプト ギャラリー、エージェント ストア、Copilot Pages、ノートブックです。<br>'
  'エージェントを作る画面にも、答えに効きそうな設定が4つ並んでいます。<br>'
  '練習問題で点を落としたのは、主にこの2つの見分けでした。<br>'
  '何を扱うかで引く、という整理に変えてから取り違えが減ったので、その方法を残しておきます。</div>')

a(PL('AB-730 は、Microsoft 認定の <span class="hl-marker">AI Business Professional</span> の試験です。初級の位置づけで、試験時間は45分、合格ラインは700点です（2026年10月12日に Learn で確認）。'))
a(PL('Microsoft 365 Copilot のハンズオン講座を用意していて、その土台として受けることにしました。'))
a(P('英語版は 2026年10月20日に出題範囲が更新されると Learn に書かれていました。この記事は、更新前の範囲で勉強したときの記録です。'))

a(fig(U["fig-places"], "▲ 名前ではなく扱うものから引くと、4つの場所が重ならない", "プロンプト ギャラリー・エージェント ストア・Copilot Pages・ノートブックの見分け方"))

# ---------------------------------------------------------------- 1
a(NB)
a(nav(1))
a(H2('練習問題の点数と、落とした場所'))
a(goal('4回解いた練習問題の推移と、間違いがどこに集まったかを書きます。', 'この記事で扱う2つの見分けが、なぜ選ばれたのかが分かります。', read=True))
a(P('Microsoft Learn には、試験ごとに無料の練習問題（Practice Assessment）があります。4回解いた結果はこうなりました。'))
a(cards([
 ('1回目　66%', '2026年10月13日。初めて解いた回。', 'ab'),
 ('2回目　72%', '同じ日にもう一度。分野によっては下がった。', 'ab'),
 ('3回目　82%', '10月15日。目安の80%を初めて超えた。', 'ag'),
 ('4回目　88%', '10月16日の朝。本番の当日。', 'ag'),
]))
a(P('Learn の目安は、複数回続けて80%以上です。'))
a(P('間違えた問題を並べると、2つの型に集まっていました。'))
a(ul(['<strong>場所の見分け</strong>：その作業は、Copilot のどの画面でやるのか',
      '<strong>エージェントの設定の見分け</strong>：どこを変えると、結果が変わるのか']))
a(P('プロンプトの書き方や情報保護の分野でも点を落としていますが、この記事では扱いません。'))
a(P('練習問題とは別に、間違えた型を AI に言い換えてもらって解き直しました。そこで分かったのは、<strong>迷うとノートブックを選ぶ癖</strong>です。ノートブックではない場面で、3回続けてノートブックを選んでいました。'))

# ---------------------------------------------------------------- 2
a(NB)
a(nav(2))
a(H2('4つの場所は扱うもので決まる'))
a(goal('プロンプト ギャラリーとエージェント ストアの役割を、公式の記述で確認します。', '配りたいものから、どちらを使うか決められます。', read=True))
a(P('最初は名前で覚えようとして、うまくいきませんでした。<br>どれも共有・公開・保存といった言葉と一緒に出てくるからです。'))
a(P('そこで、<strong>その場所が何を扱うか</strong>だけを見るようにしました。扱うものが決まれば、場所は1つに決まります。'))

a(H3('プロンプト ギャラリー：頼み方の文章を配る'))
a(term('プロンプト ギャラリー',
       'Copilot のプロンプトを集めた一覧。Microsoft が用意したもの（Suggested）、自分で保存したもの（Your Prompts）、チームで共有したもの（Teams）が並びます。料理でいえばレシピ帳にあたります。'))
a(P('Learn には、プロンプトを保存してチームに共有できる、と書かれています。<br>サポートページに載っている手順はこうです。保存したプロンプトの「Share prompt」を押し、「Share to team」で共有先のチームを選びます。'))
a(P('共有を受けた側は、「Team prompts」のタブでチームを選ぶと一覧が出ます。<br>チームへの共有に必要なライセンスは、このサポートページには書かれていませんでした。'))
a(P('無償の Copilot Chat の画面でも確かめました（10月13日）。入力欄の下の「…」（ツールチップは「その他のプロンプト」）を押すと、「プロンプト ラボ」という画面が開きました。左には「保存されたプロンプト」が並んでいます。'))
a(P('Learn での名前はプロンプト ギャラリーですが、私の画面の表示はプロンプト ラボでした。表示名は、アカウントや時期で変わる可能性があります。'))

a(H3('エージェント ストア：完成したエージェントを探して追加する'))
a(term('エージェント ストア',
       'Microsoft やパートナー、自分の組織が作ったエージェントを探して追加する場所。スマートフォンのアプリストアと同じで、自分では作らずに使う側の入口です。'))
a(P('Learn の Copilot Chat のエージェントのページにも、ストアの記述がありました。指示と公開 Web サイトだけを元にするエージェントは、追加費用なしで使えてストアに表示されます。表示は、テナントの Teams と Microsoft 365 アプリのストア設定に従います。'))
a(P('社内の SharePoint などを読むエージェントは従量課金で、Copilot Chat では既定でオフです。'))
a(P('私の無償のアカウントでは、エージェント ストアの入口は表示されませんでした。管理者の設定によるものか、アカウントの種類によるものかは、まだ確認していません。'))

a(point('ギャラリーとストアの見分けは、<span class="hl-marker">配るものが文章か、完成品か</span>の1点にしました。プロンプトをチームに配るならギャラリー、作ってあるエージェントを使うならストアです。'))

# ---------------------------------------------------------------- 3
a(NB)
a(nav(3))
a(H2('ノートブックは冷蔵庫、Pages はまな板'))
a(goal('取り違えが多かった2つを、入れるものと出てくるもので比べます。', '手元にあるのが資料か回答かで、迷わず選べます。', read=True))
a(P('特に迷ったのが、ノートブックと Copilot Pages です。<br>どちらも何かをためておく場所に見えます。'))

a(fig(U["fig-fridge"], "▲ ノートブックには資料を入れて聞く。Pages には回答を移してみんなで直す", "ノートブックと Copilot Pages の違い"))

a(H3('ノートブック：1つのテーマの資料を集めて、聞き続ける'))
a(term('ノートブック（Copilot Notebooks）',
       '資料を集めておき、その資料を元に Copilot に質問し続けるための作業場所。冷蔵庫に材料を入れておき、必要なときに取り出して料理するイメージです。'))
a(P('サポートページで確認した内容です。'))
a(ul(['参照として追加できるのは、Word・PowerPoint・Excel のファイル、Copilot のページなど',
      '1つのノートブックで答えに使えるファイルは300個まで',
      '答えに使うのは、ノートブックに追加した参照だけ。OneDrive 全体やメール、Web は見に行かない',
      'Copilot と Copilot Chat のライセンスを持つ人が使える。作るには SharePoint か OneDrive のライセンスが要る']))
a(P('無償の Copilot Chat の画面では、左のサイドバーのフォルダーのアイコンから開きました（10月13日）。'))

a(H3('Copilot Pages：回答をページに移して、みんなで書き直す'))
a(term('Copilot Pages',
       'Copilot の回答をページに移し、共有した相手と一緒に編集するための画面。まな板の上で、材料にその場で手を入れていくイメージです。'))
a(P('こちらもサポートページで確認しました。'))
a(ul(['回答を新しいページに移すと、チャットの横に並んで開く',
      '共有した相手はページを見て編集できる。元のチャットの中身には入れない',
      '同時に編集できる。ただし、同時の編集が AI の回答に反映されないことがある',
      '職場・学校のアカウントでは、SharePoint か OneDrive の保存領域があれば使える。Microsoft 365 Copilot のライセンスがない人も対象']))
a(P('Pages の画面は、今回は実画面では確かめていません。'))

a(NB)
a(bubble('Pages の出力が何なのかが、最初はつかめませんでした。共有できる1枚のページに、みんなで書き込んでいく作業場だと考えると、自分の中では整理がつきました。'))

a(P('ノートブックの参照には、Copilot のページも追加できます。まな板で仕上げたものを冷蔵庫に戻せる、という関係です。'))
a(point('見分ける問いは1つにしました。<span class="hl-marker">いま手元にあるのは、資料か、Copilot の回答か</span>。資料ならノートブック、回答なら Pages です。'))

# ---------------------------------------------------------------- 4
a(NB)
a(nav(4))
a(H2('エージェントの4つの設定'))
a(goal('エージェント ビルダーの構成画面にある4つの設定の役割を、Learn の記述で確認します。', '変えたい結果から、触る設定を1つに決められます。', read=True))
a(term('エージェント ビルダー',
       'Microsoft 365 Copilot の中で、会話しながらエージェントを作る画面。言葉で説明して作ってもらう方法と、構成タブで自分で埋める方法があります。'))
a(P('構成タブで埋めるのは、名前・説明・指示・ナレッジ・推奨プロンプトです。これに、オンとオフを切り替える機能が加わります。'))
a(P('答えに関係するのは、このうち4つです。'))

a(fig(U["fig-agent"], "▲ 何を読むか・どう答えるか・何ができるか・何を聞けばいいか、で役割が分かれる", "エージェントの4つの設定の役割"))

a(table(['設定', '役割', 'Learn で確認した中身'], [
 ('ナレッジ', '何を読むか', '公開 Web サイト、組織と個人の作業コンテンツ、埋め込みファイル、Copilot コネクタを追加できる。使えるソースはライセンスで変わる'),
 ('指示', 'どう答えるか', 'エージェントのタスクと、その進め方を指示する。8,000文字まで'),
 ('機能', '何ができるか', 'コード インタープリター（計算・データ分析・グラフ）と画像の生成。それぞれトグルでオンにする'),
 ('推奨プロンプト', '利用者への質問例', 'ほかの人が、そのエージェントの得意な場面をつかむためのもの。名前と説明を持ち、選ぶとその質問で会話が始まる'),
]))
a(P('機能のトグルの名前は、英語版の Learn に2つ載っていました。'))
a(ul(['「Create documents, charts, and code」＝コード インタープリター', '「Create images」＝画像の生成']))
a(P('日本語の画面での表記は、まだ確認していません。'))

a(P('役割を1行にしたあと、変えたい結果から設定を引く形で覚え直しました。'))
a(cards([
 ('社内の規程を元に答えさせたい', '読む資料を変える話。→ <strong>ナレッジ</strong>', 'ab'),
 ('箇条書きで短く答えさせたい', '答え方を変える話。→ <strong>指示</strong>', ''),
 ('グラフや画像を出させたい', 'できることを増やす話。→ <strong>機能</strong>', 'ag'),
 ('使う人が何を聞けばいいか迷う', '入口を用意する話。→ <strong>推奨プロンプト</strong>', ''),
]))

a(NB)
a(bubble('指示に書けば何でもできる、と思い込んでいたのが点を落とした原因でした。指示は答え方を決める場所で、できることを増やす場所ではありませんでした。'))

a(note('エージェント ビルダーでできないこと',
       'Learn には、エージェント ビルダーでは外部のサービスとつなぐアクションを作れない、と書かれています。<br>'
       'コネクタやワークフローを足したいときは、エージェントを Copilot Studio にコピーして続きを作ります。<br>'
       '承認や外部システムとの連携が要る業務は、最初から Copilot Studio の範囲になります。'))
a(P('Copilot Studio 側の続きは、別の記事に書いています。'))
a(ul(['ナレッジで読ませる範囲を管理側で絞る：<a href="https://www.automate136.com/copilot-studio-knowledge-governance/">Copilot Studioを会社で使う前に⑤｜ナレッジ ソースを管理側で絞る</a>',
      '作ったエージェントを Teams に置く：<a href="https://www.automate136.com/copilot-studio-publish-teams/">Copilot Studioエージェントの公開とチャネル</a>']))

# ---------------------------------------------------------------- 5
a(NB)
a(nav(5))
a(H2('覚え方：復習カードは1行にした'))
a(goal('間違えた問題を、どう書き直して復習したかを書きます。', '同じ形で自分用のカードを作れます。', read=True))
a(P('間違えた問題は、自分用の復習カードに書き直しました。問題文は写さず、<strong>扱うもの → 場所</strong>の1行と、迷った理由だけを書いています。'))
a(table(['扱うもの', '場所', '迷った理由（自分用のメモ）'], [
 ('頼み方の文章を配る', 'プロンプト ギャラリー', '共有という言葉でストアと迷った'),
 ('完成したエージェントを使う', 'エージェント ストア', '作らずに使う、を見落とした'),
 ('回答をみんなで直す', 'Copilot Pages', 'ためておく場所だと思ってノートブックと迷った'),
 ('1テーマの資料を集めて聞く', 'ノートブック', '迷うとここに逃げる癖があった'),
]))
a(P('エージェントの設定も同じ形で、何を読むか・どう答えるか・何ができるか・質問例、の1行にしました。'))
a(P('冷蔵庫とまな板の図を付けた1枚を作ってからは、場所の問題は5問続けて正答でした（AI に言い換えてもらった問題での結果です）。'))

# ---------------------------------------------------------------- まとめ
a(NB)
a(H2('まとめ'))
a(ul(['プロンプト ギャラリー＝頼み方の文章を保存して、チームに配る',
      'エージェント ストア＝完成したエージェントを探して追加する',
      'Copilot Pages＝Copilot の回答をページに移して、みんなで書き直す',
      'ノートブック＝1テーマの資料を集めて、その資料だけを元に聞き続ける',
      'エージェントの設定は、ナレッジ＝何を読むか、指示＝どう答えるか、機能＝何ができるか、推奨プロンプト＝利用者への質問例']))

a('\n\n<div class="mb-check"><p class="ck-ttl">この記事で分かったこと</p>'
  + "".join(f'<label><input type="checkbox">{t}</label>' for t in [
    '場所は名前ではなく<strong>扱うもの</strong>で引く',
    '配るのが文章なら<strong>ギャラリー</strong>、完成品なら<strong>ストア</strong>',
    '手元にあるのが資料なら<strong>ノートブック</strong>、回答なら<strong>Pages</strong>',
    '画像やグラフは指示ではなく<strong>機能</strong>でオンにする',
    '社内文書で答えさせるのは指示ではなく<strong>ナレッジ</strong>',
    '外部サービスとつなぐなら <strong>Copilot Studio</strong> にコピーする',
  ]) + '</div>')

a(sources([
 ('エージェント ビルダーでエージェントを構築する', 'https://learn.microsoft.com/ja-jp/microsoft-365/copilot/extensibility/agent-builder-build-agents', '2026-10-16'),
 ('Understand Prompt Gallery in Copilot', 'https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-prompt-gallery', '2026-10-16'),
 ('Agents for Microsoft Copilot Chat', 'https://learn.microsoft.com/en-us/copilot/agents', '2026-10-16'),
 ('Share your best prompts with your team（Microsoft サポート）', 'https://support.microsoft.com/topic/2fa7a228-8645-4dc4-beec-d75d6d0bc752', '2026-10-16'),
 ('How Microsoft 365 Copilot Pages works（Microsoft サポート）', 'https://support.microsoft.com/topic/how-microsoft-365-copilot-pages-works-d155bd99-c3cc-4ef8-8da4-c0a92bfce29b', '2026-10-16'),
 ('How Microsoft 365 Copilot Notebooks works（Microsoft サポート）', 'https://support.microsoft.com/en-us/microsoft-365-copilot/how-microsoft-365-copilot-notebooks-works', '2026-10-16'),
 ('Introducing the Agent Store（Microsoft 365 Developer Blog・2025-05-22）', 'https://devblogs.microsoft.com/microsoft365dev/introducing-the-agent-store-build-publish-and-discover-agents-in-microsoft-365-copilot/', '2026-10-16'),
]))

a(cta_work())

a('\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 本記事は公開日時点の情報をもとに、筆者が試験勉強の中で学び、試した内容を整理しました。画面や機能は変更されることがあるため、最新の状況は公式情報（Microsoft Learn）もあわせてご確認ください。</p>')
a('\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 本記事の構成や図解の一部は、AI と壁打ちしながら作成しています。</p>')

# WordPress は <style> の中の改行を <br /> に変え、CSS が無効になる（2026-10-20）。1行にしてから入れる
CSS = re.sub(r"\s*\n\s*", "", CSS)
content = CSS + '\n\n<div class="mb-body">' + "".join(H_) + '\n\n</div>'
(HERE / "article.html").write_text(content, encoding="utf-8")
print("article.html:", len(content), "chars")

if not PUSH:
    print("（ローカル生成のみ。--push でWP下書きへ反映）")
    raise SystemExit

payload = {"title": TITLE, "slug": SLUG, "content": content, "categories": [CAT]}
if not state.get("post_id"):
    payload["status"] = "draft"   # 新規は必ず下書き。既存は状態を変えない（2026-10-16 はるの指示で公開済み）
if state["media"].get("eyecatch"):
    payload["featured_media"] = state["media"]["eyecatch"]["id"]
if state.get("post_id"):
    r = requests.post(f"{WP}/wp-json/wp/v2/posts/{state['post_id']}", headers=H, json=payload, timeout=120)
    r.raise_for_status(); pid = state["post_id"]; print("UPDATED", pid)
else:
    r = requests.post(f"{WP}/wp-json/wp/v2/posts", headers=H, json=payload, timeout=120)
    r.raise_for_status(); pid = r.json()["id"]; state["post_id"] = pid; print("CREATED", pid)
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
print("status:", r.json()["status"])
print("EDIT =", f"{WP}/wp-admin/post.php?post={pid}&action=edit")
print("PREVIEW =", f"{WP}/?p={pid}&preview=true")
