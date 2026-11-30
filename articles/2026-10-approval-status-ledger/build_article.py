#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Power Automate で、申請がいま誰の承認で止まっているかを台帳に書く
- 2026-10-17 作成（X技術Tips Vol.136 をハウツー記事に展開）。型＝articles/2026-10-approval-to-manager/build_article.py
- 元スライド＝assets/x/html/vol-136・vol-136b（PNG を WP メディアに上げて本文に載せる）
- 5046（承認者を上司に自動で決める）とは角度を分ける：本記事は「承認の進み具合を台帳で見える化」だけを扱う
- アクション名はメモリ reference_pa_connector_action_names_ja（デザイナー実画面）を正とする
  ※スライドの「承認を待つ」は、メモリの正では「承認を待機」
- 2026-11-30 実機（PA45 Demo・新しいデザイナー）で記事どおりに組んで通した。欄名・既定名・設定の表記は実画面に合わせた（README の実機メモ）
- スクショは shots/ に Edge 拡張で撮影。差し込みは articles/_shots/5058.json（apply_shots）
- WordPress下書き。status:draft固定。post_state.json で同じ Post を上書きする

  python build_article.py          # article.html を作るだけ
  python build_article.py --push   # 画像を上げて WP下書きを作成/更新
"""
import base64, json, pathlib, re, sys
import requests

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
STATE = HERE / "post_state.json"
PUSH = "--push" in sys.argv

TITLE = 'Power Automate で承認がいま誰で止まっているかを台帳に書く'
SLUG = 'power-automate-approval-status-ledger'
CAT = 76
EXCERPT = ('Power Automate の承認を「承認を作成」と「承認を待機」の2つに分け、その間に SharePoint の申請台帳へ'
           '状態・承認者・依頼日時を書き込む手順の記事です。長く止まっている申請が台帳の上に来るビューの作り方と、'
           '30日の上限で止まったときの書き方までまとめています。')

URL_2374 = 'https://www.automate136.com/pa45-vol8-approvals/'
URL_2780 = 'https://www.automate136.com/pa45-vol18-approval-escalation/'
URL_2697 = 'https://www.automate136.com/pa45-vol10-expense-review/'
URL_1340 = 'https://www.automate136.com/x-vol-25-pa-next-month-1st/'

IMG = {
    'concept': ROOT / 'assets' / 'x' / 'html' / 'vol-136' / 'vol136.png',
    'steps': ROOT / 'assets' / 'x' / 'html' / 'vol-136b' / 'vol136b.png',
    'arch': HERE / 'assets' / 'arch.png',  # 2026-11-30 冒頭の構成図（arch.py）
}
ALT = {
    'concept': '申請がいま誰の承認で止まっているかを台帳に自動で書き込む仕組みの概念図',
    'steps': '承認の止まり場所を台帳に書く作り方3ステップ（送る、台帳に書く、待って結果を書く）',
    'arch': 'フローの構成図。申請台帳への登録、承認を作成、台帳に承認待ちを書く、承認を待機の4つが左から右に並び、返事が来たら同じ行に結果を書く',
}

sys.path.insert(0, str(ROOT / "articles"))
from _navkit import NAV_CSS, make_nav, make_bubble, BUBBLE_CSS  # noqa: E402

CSS = """<style>
.mb-body > p{margin:1.9em 0!important;line-height:2.05!important;}
.mb-body > h2{margin-top:2.8em!important;}
.mb-body > h3{margin-top:2.4em!important;}
.mb-body > ul{margin:1.7em 0!important;line-height:2.0;}
.mb-body > ul li{margin:.55em 0;}
.mb-learn{background:#f3f7fd;border:1px solid #d5e2f4;border-left:5px solid #5b8fd1;border-radius:10px;padding:14px 20px;margin:4px 0 30px;color:#34506f;line-height:1.9;}
.mb-learn .lt{font-weight:800;color:#14528f;margin:0 0 6px;}
.mb-learn ul{margin:0;padding-left:1.3em;}
.mb-arch{margin:30px 0 34px;background:#eef2f7;border:1px solid #cbd5e1;border-radius:16px;padding:14px;}
.mb-arch img{width:100%;height:auto;display:block;border-radius:10px;}
.mb-arch figcaption{font-size:.88em;color:#475569;margin-top:10px;line-height:1.7;}
.mb-fig{background:#d9e1ea;border-radius:14px;padding:16px;margin:30px 0;text-align:center;}
.mb-fig img{max-width:100%;height:auto;border-radius:8px;display:block;margin:0 auto;}
.mb-fig figcaption{font-size:.88em;color:#475569;margin-top:10px;line-height:1.7;}
.mb-point{background:#f3f7fd;border-left:6px solid #14528f;border-radius:8px;padding:18px 24px;margin:36px 0;line-height:2.1;}
.mb-note{background:#fffdf5;border:2px solid #ffd54f;border-radius:12px;padding:18px 24px;margin:38px 0;line-height:2.1;}
.mb-note .nt-ttl{font-weight:700;color:#e8920c;margin:0 0 14px;}
.mb-warn{background:#fff5f5;border:2px solid #f4c2c2;border-radius:12px;padding:18px 24px;margin:38px 0;line-height:2.1;}
.mb-warn .nt-ttl{font-weight:700;color:#b91c1c;margin:0 0 14px;}
.mb-term{background:#f4f8ff;border:1px solid #cfe0f7;border-left:5px solid #3b82f6;border-radius:10px;padding:14px 20px;margin:26px 0;font-size:.94em;color:#25405e;line-height:1.9;}
.mb-term .tm{font-weight:800;color:#1e40af;margin-right:.4em;}
.mb-code{font-family:Consolas,monospace;background:#142a5c;color:#fff;border-radius:8px;padding:12px 18px;margin:22px 0;font-size:.95em;line-height:1.8;overflow-x:auto;}
.mb-tbl{width:100%;border-collapse:collapse;font-size:.93em;margin:26px 0;}
.mb-tbl th,.mb-tbl td{border:1px solid #d6e2f0;padding:9px 11px;vertical-align:top;text-align:left;line-height:1.75;}
.mb-tbl th{background:#eaf2fc;color:#14528f;}
.mb-step{counter-reset:st;list-style:none;padding:0;margin:26px 0;}
.mb-step li{counter-increment:st;position:relative;padding:4px 0 14px 46px;line-height:1.95;}
.mb-step li::before{content:counter(st);position:absolute;left:0;top:4px;width:30px;height:30px;border-radius:50%;background:#0B6BCB;color:#fff;font-weight:800;text-align:center;line-height:30px;font-size:.9em;}
.mb-flow{display:flex;flex-direction:column;align-items:center;gap:0;margin:34px 0;}
.mb-flow .bx{width:100%;max-width:520px;background:#fff;border:2px solid #14528f;border-radius:12px;padding:12px 16px;text-align:center;font-weight:700;color:#14528f;line-height:1.6;}
.mb-flow .bx small{display:block;font-weight:400;color:#475569;font-size:.85em;}
.mb-flow .bx.lp{border-style:dashed;border-color:#7c3aed;color:#6d28d9;}
.mb-flow .ar{color:#94a3b8;font-size:1.3em;line-height:1.6;}
.mb-src{background:#fafafb;border:1px solid #e5e7ef;border-radius:12px;padding:18px 24px;margin:34px 0;font-size:.88em;color:#4b5563;line-height:1.9;}
.mb-src .sc-ttl{font-weight:800;color:#1f2937;margin:0 0 10px;}
.mb-src ul{margin:0;padding-left:1.3em;}
.mb-src a{color:#1d4ed8;font-weight:700;}
.shot-todo{background:#fff7ed;border:2px dashed #f59e0b;border-radius:10px;padding:14px 18px;color:#b45309;font-weight:700;text-align:center;margin:28px 0;}
</style>"""
CSS = CSS.replace("</style>", NAV_CSS + BUBBLE_CSS + "</style>")


def jp(t):
    t = re.sub(r'。(?![」）】、\s<]|$)', '。<br>', t)
    return re.sub(r'。(?=<a )', '。<br>', t)


P = lambda t: f"\n\n<p>{jp(t)}</p>"
H2 = lambda t: f"\n\n<h2>{t}</h2>"
H3 = lambda t: f"\n\n<h3>{t}</h3>"
def ul(items): return "\n\n<ul>" + "".join(f"\n<li>{jp(i)}</li>" for i in items) + "\n</ul>"
def steps(items): return '\n\n<ol class="mb-step">' + "".join(f"\n<li>{jp(i)}</li>" for i in items) + "\n</ol>"
def point(t): return f'\n\n<div class="mb-point">{jp(t)}</div>'
def note(ttl, t): return f'\n\n<div class="mb-note"><p class="nt-ttl">{ttl}</p>{jp(t)}</div>'
def warn(ttl, t): return f'\n\n<div class="mb-warn"><p class="nt-ttl">{ttl}</p>{jp(t)}</div>'
def term(name, t): return f'\n\n<div class="mb-term"><span class="tm">{name}</span>{jp(t)}</div>'
def code(t): return f'\n\n<div class="mb-code">{t}</div>'
def shot(t): return f'\n\n<p class="shot-todo">★スクショ：{t}</p>'
def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{jp(c)}</td>" for c in row) + "</tr>" for row in rows)
    return f'\n\n<table class="mb-tbl"><tr>{h}</tr>{r}</table>'
def sources(ttl, items):
    li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items)
    return f'\n\n<div class="mb-src"><p class="sc-ttl">{ttl}</p><ul>{li}</ul></div>'
def cta_spot(pid):
    return ('\n\n<div class="mb-cta pa" data-cta="spot" style="margin:42px 0;padding:18px 22px;border-radius:16px;text-align:center;background:linear-gradient(135deg,#eaf2fc,#d8e8fa);border:1px solid #b8d3ef;">'
            '<p style="font-weight:800;font-size:1.08em;margin:0 0 6px;color:#14528f;">この手順で止まったときは</p>'
            '<p style="margin:0 0 12px;font-size:.92em;color:#475569;line-height:1.7;">1つの困りごとを1問1,000円で受け、持ち帰って確かめてから、画面つきの手順書でお返ししています。</p>'
            f'<a href="https://www.automate136.com/spot-soudan/?utm_source=automate136&amp;utm_medium=blog_cta&amp;utm_content=p{pid}" target="_blank" rel="noopener" style="display:inline-block;background:#0B6BCB;color:#fff;text-decoration:none;font-weight:700;padding:10px 22px;border-radius:999px;">個別相談の内容を見る</a></div>')
def disclaimer():
    return ('\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 本記事は公開日時点の情報をもとに、筆者が学んで試した内容を整理したものです。'
            'Power Automate の画面や仕様は更新されることがあるため、最新の状況は公式情報（Microsoft Learn）もあわせてご確認ください。</p>'
            '\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 本記事の構成の一部は、AI と壁打ちしながら作成しています。</p>')


NAVSTEPS = ['台帳の列', 'トリガー', '承認を送る', '台帳に書く', '返事を待つ', '結果を書く', '動かす', '30日の上限']
nav, goal = make_nav(NAVSTEPS, jp)
bubble = make_bubble(jp)

# ---------------- 画像（X技術Tips のスライド） ----------------
state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"post_id": None}
state.setdefault("media", {})


def wp():
    env = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1); env[k.strip()] = v.strip().strip('"')
    url = env["WP_URL"].rstrip("/")
    auth = base64.b64encode(f"{env['WP_USER']}:{env['WP_PASS']}".encode()).decode()
    return url, {"Authorization": f"Basic {auth}"}


def img_url(key):
    if key in state["media"]:
        return state["media"][key]["url"]
    p = IMG[key]
    if not PUSH:
        return p.as_uri()
    WP, HD = wp()
    mh = dict(HD); mh["Content-Disposition"] = f'attachment; filename="approval-status-ledger-{key}.png"'; mh["Content-Type"] = "image/png"
    r = requests.post(f"{WP}/wp-json/wp/v2/media", headers=mh, data=p.read_bytes(), timeout=180); r.raise_for_status(); j = r.json()
    requests.post(f"{WP}/wp-json/wp/v2/media/{j['id']}", headers=HD, json={"alt_text": ALT[key]}, timeout=60)
    state["media"][key] = {"id": j["id"], "url": j["source_url"]}
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print("uploaded", key, j["id"])
    return j["source_url"]


def fig(key, cap):
    return (f'\n\n<figure class="mb-fig"><img src="{img_url(key)}" alt="{ALT[key]}" width="1280" height="720" />'
            f'<figcaption>{cap}</figcaption></figure>')


def arch(cap):
    return (f'\n\n<figure class="mb-arch"><img src="{img_url("arch")}" alt="{ALT["arch"]}" width="1188" height="580" />'
            f'<figcaption>{cap}</figcaption></figure>')


JST = "convertFromUtc(utcNow(), 'Tokyo Standard Time', 'yyyy/MM/dd HH:mm')"


def body(pid):
    H = []; a = H.append
    a(CSS)
    a('\n\n<div class="mb-body">')
    a('\n\n<div class="mb-learn"><p class="lt">この記事でわかること</p><ul>'
      '<li>承認を「承認を作成」と「承認を待機」の2つに分けると、返事を待つ前に台帳を書き換えられる理由</li>'
      '<li>申請台帳に、状態・承認者・依頼日時・結果を自動で書き込むフローの組み方</li>'
      '<li>長く止まっている申請が上に来るビューと、30日の上限で止まったときの書き方</li>'
      '</ul></div>')
    a(P('Power Automate の承認は、送るだけの「承認を作成」と、返事を待つ「承認を待機」の2つに分けられます。'
        '分けると、送った直後に申請台帳を書き換えられます。'
        '台帳に入るのは、状態・承認者・依頼日時。'
        '申請した人は台帳を見るだけで、いま誰の所で止まっているかが分かります。'))
    a(P('よく使う「開始して承認を待機」は、承認の依頼を送ってから返事が来るまで、次のアクションへ進みません。'
        'そのため、承認待ちのあいだに台帳へ何かを書くことはできない作り。'
        'この記事では、SharePoint の申請台帳に申請が登録されたら承認を依頼し、その進み具合を同じ台帳に書き込むフローを作ります。'))
    a(arch('▲ この記事で組むフロー。「承認を作成」と「承認を待機」の間で台帳に書くのが中心'))
    a(fig('concept', '▲ 承認を送るアクションと待つアクションを分け、その間に台帳へ承認者と依頼日時を書く（X技術Tips Vol.136）'))

    a(H2('完成イメージ'))
    a('\n\n<div class="mb-flow">'
      '<div class="bx">項目が作成されたとき（SharePoint）<small>申請台帳に申請が1行登録されたら動く</small></div><div class="ar">&#x25BC;</div>'
      '<div class="bx">承認を作成（Standard approvals）<small>承認の依頼を送る。返事は待たずに次へ進む</small></div><div class="ar">&#x25BC;</div>'
      '<div class="bx">項目の更新（SharePoint）<small>状態＝承認待ち、承認者、依頼日時を書き込む</small></div><div class="ar">&#x25BC;</div>'
      '<div class="bx lp">承認を待機（Standard approvals）<small>さっき送った承認の返事を待つ</small></div><div class="ar">&#x25BC;</div>'
      '<div class="bx">項目の更新（SharePoint）<small>状態＝承認済み／却下、完了日時、コメントを書き込む</small></div>'
      '</div>')
    a(table(['申請', '状態', '承認者', '依頼日時'], [
        ['ノートPCの購入（山田）', '承認待ち', '鈴木 部長', '2026/10/09 10:12'],
        ['大阪出張（高橋）', '承認待ち', '佐藤 課長', '2026/10/13 15:40'],
        ['研修の参加（田中）', '承認待ち', '佐藤 課長', '2026/10/14 09:05'],
        ['名刺の追加（伊藤）', '承認済み', '佐藤 課長', '2026/10/08 11:20'],
    ]))
    a(P('上は、できあがった台帳のイメージです（申請と人名は架空）。'
        '依頼日時の古い順に並べると、いちばん上の行がいちばん長く止まっている申請になります。'
        '誰に声をかければよいかが、聞いて回らなくても分かる状態。'))
    a(bubble('このフローは、止まっている場所を見えるようにするだけで、承認を早めるものではありません。'
             '催促まで自動にしたい場合は、待っている間に通知を送る仕組みを別に足す形。'
             'まず台帳で止まり場所が見えるようにしてから、催促が要るかを決めるようにしています。'))

    a(H2('用意するもの'))
    a(ul([
        'Microsoft 365 の職場アカウント（SharePoint・Outlook・Power Automate が使えるもの）',
        'SharePoint サイト（申請台帳のリストを置く場所）',
        '承認者になるテスト用のアカウント（自分とは別の人）',
    ]))
    a(note('プレミアムは要らない',
           '使うのは Standard approvals と SharePoint の2つ。'
           'Microsoft Learn のコネクタのページで、どちらも標準（Standard）です。'
           'Microsoft 365 のライセンスに含まれる Power Automate の範囲で作れます。'))
    a(P('承認フローの基本の形 → '
        f'<a href="{URL_2374}">承認フローの作り方｜Forms×Approvals｜PA45 第8回</a>'))

    # 1
    a(nav(1))
    a(H2('申請台帳に、進み具合を書く列を足す'))
    a(goal('SharePoint リストの申請台帳に、状態・承認者・日時の列を用意します。', 'フローが書き込む先ができ、台帳を見れば進み具合が分かる形になります。'))
    a(table(['列（表示名）', '種類', '入れる値'], [
        ['タイトル', '1行テキスト（最初からある列）', '申請の件名。申請する人が入れる'],
        ['承認者メール', '1行テキスト', '承認を頼む人のメールアドレス。申請する人が入れる'],
        ['状態', '1行テキスト', 'フローが書く（承認待ち・承認済み・却下・期限切れ）'],
        ['承認者', '1行テキスト', 'フローが書く（承認を依頼した相手）'],
        ['依頼日時', '1行テキスト', 'フローが書く（2026/10/09 10:12 の形）'],
        ['完了日時', '1行テキスト', 'フローが書く'],
        ['コメント', '複数行テキスト', 'フローが書く（承認者のコメント）'],
    ]))
    a(P('状態と日時の列を1行テキストにしているのは、フローが書いた文字がそのまま台帳に出るようにするため。'
        '依頼日時を 2026/10/09 10:12 のように年から書くと、文字の並べ替えでも古い順に並びます。'
        '日付と時刻の種類の列を使う方法もありますが、その場合の表示のされ方は、この記事では確かめていません。'))
    a(term('内部名',
           'SharePoint の列が持つ、画面には出ないもう1つの名前。'
           '式で列を指すときはこの名前を使います。'
           '私は列を英語の名前で作ってから、表示名を日本語に変えるようにしています。'
           '例：ApproverEmail・Status・Approver・RequestedAt・CompletedAt・Comment。'))
    a(shot('申請台帳のリスト（タイトル・承認者メール・状態・承認者・依頼日時・完了日時・コメントの列）'))

    # 2
    a(nav(2))
    a(H2('フローを作り、申請の登録を受け取る'))
    a(goal('申請台帳に行が追加されたら動くフローを作ります。', '申請の件名と承認者のメールアドレスを、後のアクションで使えるようになります。'))
    a(steps([
        'make.powerautomate.com の左のメニューで「作成」を選び、「自動化したクラウド フロー」を選ぶ。',
        'トリガーの一覧から SharePoint の「項目が作成されたとき」を選んで作成する。',
        'サイトのアドレスと、リスト名に申請台帳を選ぶ。',
    ]))
    a(shot('「項目が作成されたとき」の設定パネル（サイトのアドレスとリスト名）'))
    a(P('トリガーを「アイテムが作成または変更されたとき」にしないのには理由があります。'
        'このフローは、あとで同じ行を「項目の更新」で書き換える作り。'
        '変更でも動くトリガーにすると、自分の書き込みでもう一度フローが動いてしまいます。'
        '作成されたときだけ動くトリガーなら、書き込みで動き直すことはありません。'))

    # 3
    a(nav(3))
    a(H2('承認の依頼を送るだけにする（承認を作成）'))
    a(goal('承認の依頼を送り、返事を待たずに次へ進ませます。', '依頼を出した直後に、台帳を書き換えられるようになります。'))
    a(fig('steps', '▲ 作り方は3ステップ。送る → 台帳に書く → 待って結果を書く（X技術Tips Vol.136-2）'))
    a(steps([
        '「項目が作成されたとき」の下に、Standard approvals の「承認を作成」を追加する。',
        '承認の種類に、承認/拒否 - 最初に応答 を選ぶ。承認者が1人のため。',
        'タイトルに、トリガーの動的コンテンツ「タイトル」を入れる。',
        '担当者に、トリガーの動的コンテンツ「承認者メール」を入れる。欄の右の歯車で「動的なコンテンツを使用する」に切り替えてから入れる。',
        '詳細に、申請した人の名前と申請の中身を入れる。承認者が依頼だけを見て判断できるようにするため。',
    ]))
    a(shot('「承認を作成」の設定パネル（承認の種類・タイトル・担当者・詳細）'))
    a(P('担当者の欄は、最初はユーザーを検索して選ぶ形になっています。'
        '右の歯車から「動的なコンテンツを使用する」に切り替えると、トリガーの「承認者メール」を入れられます。'
        '保存して開き直すと、入れた値が Title や ApproverEmail のように列の内部名で表示されることがあります。中身は同じです。'))
    a(term('承認を作成と承認を待機',
           'Microsoft Learn の説明では、承認を作成は承認を始めるだけで、完了は待たないアクションです。'
           '承認を待機は、指定した承認の完了を待つアクション。'
           '開始して承認を待機は、この2つを1つにまとめたもの。'))
    a(P('「開始して承認を待機」のままだと、承認者が返事をするまでフローはそこで止まります。'
        '2つに分けると、送ったあとに別の処理をはさめます。'
        'この記事では、はさむ処理を台帳への書き込みにした形。'
        '待っている間に催促を送る使い方 → '
        f'<a href="{URL_2780}">承認エスカレーション｜放置された承認を催促して上長に上げる方法｜PA45 第18回</a>'))

    # 4
    a(nav(4))
    a(H2('台帳に、承認者と依頼日時を書き込む'))
    a(goal('承認を送った直後に、申請台帳の同じ行を書き換えます。', 'この時点で、誰の所に申請があるかが台帳に出ます。'))
    a(steps([
        '「承認を作成」の下に、SharePoint の「項目の更新」を追加する。サイトのアドレスとリスト名は、申請台帳と同じものを選ぶ。',
        'ID に、トリガーの動的コンテンツ「ID」を入れる。登録された申請の行そのものを書き換えるため。',
        'タイトルの欄が必須（*）で出ていたら、トリガーの「タイトル」を入れる。元の値をそのまま書き戻すため。',
        '状態に 承認待ち と入れる。',
        '承認者に、トリガーの「承認者メール」を入れる。',
        '依頼日時に、下の式を入れる。',
    ]))
    a(code(JST))
    a(term('UTC',
           '世界の基準の時刻。日本の時刻は UTC に9時間足したもの。'
           'utcNow は現在の時刻を UTC で返す。'))
    a(P('convertFromUtc は、UTC の時刻を指定したタイム ゾーンの時刻に変える関数です。'
        'Tokyo Standard Time は、Windows のタイム ゾーンの一覧で日本（UTC+09:00）にあたる名前。'
        '3つ目の yyyy/MM/dd HH:mm で、台帳に出す形を決めています。'
        '日付の式の考え方 → '
        f'<a href="{URL_1340}">Power Automate 日付計算まとめ</a>'))
    a(shot('「承認を作成」の下の「項目の更新」（状態に承認待ち、承認者、依頼日時に式）'))
    a(note('承認の日時は UTC で返ってくる',
           'Microsoft Learn の Standard approvals のページに、承認のタイムスタンプは常に UTC で表示されるとあります。'
           'あとで承認の完了日時を台帳に書くときも、同じように日本時間に直してから入れます。'))

    # 5
    a(nav(5))
    a(H2('返事を待つ（承認を待機）'))
    a(goal('さっき送った承認を指定して、承認者の返事を待ちます。', '承認か却下が決まった時点で、フローが次へ進むようになります。'))
    a(steps([
        '「項目の更新」の下に、Standard approvals の「承認を待機」を追加する。',
        '承認 ID（Learn の英語名で Approval ID）に、「承認を作成」の動的コンテンツ「承認 ID」を入れる。',
    ]))
    a(shot('「承認を待機」の設定パネル（承認 ID に「承認を作成」の承認 ID）'))
    a(P('承認 ID は、送った承認1件ごとに付く番号。'
        '「承認を待機」は、この番号の承認だけを待ちます。'
        'ここに別のアクションの値を入れると、送った承認とは違うものを待つことになります。'))

    # 6
    a(nav(6))
    a(H2('結果と完了日時を台帳に書く'))
    a(goal('承認か却下かを、同じ行の状態に書き込みます。', '承認が決まった時点で、台帳の状態が書き換わります。'))
    a(steps([
        '「承認を待機」の下に、もう1つ SharePoint の「項目の更新」を追加する。名前は自動で「項目の更新 1」になる。ID はトリガーの「ID」、タイトルも同じように入れる。',
        '状態に、下の1つ目の式を入れる。結果は英語の Approve か Reject で返るため、台帳には日本語にして書く。',
        '完了日時に、下の2つ目の式を入れる。',
        'コメントに、下の3つ目の式を入れる。',
    ]))
    a(code("if(equals(outputs('承認を待機')?['body/outcome'], 'Approve'), '承認済み', '却下')"))
    a(code("convertFromUtc(outputs('承認を待機')?['body/completionDate'], 'Tokyo Standard Time', 'yyyy/MM/dd HH:mm')"))
    a(code("outputs('承認を待機')?['body/responses']?[0]?['comments']"))
    a(P('Learn には、承認/拒否の種類の応答の値は Approve と Reject で、大文字と小文字を区別すると書かれています。'
        '式の中の Approve は、この綴りのまま書きます。'))
    a(shot('「承認を待機」の下の「項目の更新 1」（状態に if の式、完了日時に convertFromUtc の式、コメントに outputs の式）'))
    a(warn('コメントを動的コンテンツから入れると For each で囲まれる',
           '「承認を待機」の動的コンテンツには「回答数 コメント」がありますが、これは承認者ごとの回答の一覧です。'
           '選んで入れると、「項目の更新 1」が自動で For each の中に移されます。'
           '承認者が1人の承認なら回答は1件なので、上の式で1件目のコメントだけを取り出して入れる形にしています。'
           '囲まれてしまったら、元に戻す（Ctrl+Z）で戻せます。'))
    a(shot('コメントに「回答数 コメント」を入れたときに、項目の更新 1 が For each で囲まれた画面'))
    a(P('承認のあとにメールで結果を返す形や、別のリストに記録する形は、'
        f'<a href="{URL_2697}">経費申請を自動化する（申請→承認→記録→通知）｜PA45 第10回</a>にまとめています。'
        'この最後の「項目の更新」の下に、同じように足せます。'))

    a(H3('長く止まっている申請が上に来るビュー'))
    a(steps([
        '申請台帳を開き、ビューの一覧から「新しいビューの作成」を選ぶ。名前は 承認待ち にする。',
        'フィルターを 状態 が 承認待ち に等しい にする。',
        '並べ替えを 依頼日時 の昇順（古い順）にする。',
    ]))
    a(shot('申請台帳の「承認待ち」ビュー（依頼日時の古い順。人名はテスト用）'))
    a(P('このビューのいちばん上の行が、いちばん長く承認を待っている申請です。'
        '週に1回このビューを見るだけで、声をかける相手が決まります。'))

    # 7
    a(nav(7))
    a(H2('動かしてみる'))
    a(goal('テスト用の申請を登録して、台帳の状態が2回書き換わるかを確かめます。', 'フローが期待どおりに動くかが分かります。', read=True))
    a(steps([
        'フローを保存し、画面右上の「テスト」から「手動」を選ぶ。',
        '申請台帳に新しい行を追加する。承認者メールには、テスト用の承認者のアドレスを入れる。',
        '台帳の行の状態が 承認待ち になり、承認者と依頼日時が入ったことを確かめる。',
        '承認者のアカウントで、Outlook か Teams の承認アプリから承認する。',
        '台帳の状態が 承認済み になり、完了日時とコメントが入ったことを確かめる。',
    ]))
    a(shot('承認待ちの間のテスト実行画面（「承認を待機」で止まっていて、その手前の「項目の更新」までは緑のチェック）'))
    a(shot('承認後の申請台帳（状態が承認済み、完了日時とコメントが入った行）'))
    a(P('承認待ちのあいだにフローの実行画面を開くと、「承認を待機」のところで実行中のまま止まっているのが見えます。'
        'その手前の「項目の更新」はもう終わっているので、台帳には承認待ちが出ている状態。'
        '2つに分けた効果は、この状態で確かめられます。'))

    # 8
    a(nav(8))
    a(H2('30日の上限と、そのほかの仕様'))
    a(goal('承認が返ってこないまま時間がたったときの止まり方と、その書き方を見ます。', '期限を過ぎた申請が、台帳で承認待ちのまま残るのを避けられます。', read=True))
    a(P('Power Automate の制限のページによると、1回の実行の長さは最長30日。'
        'これは承認のように待っているステップがある実行も含み、30日を過ぎると待っているステップはタイムアウトします。'
        'タイムアウトした場合、最後の「項目の更新」は動かず、台帳の状態は承認待ちのまま残ります。'))
    a(H3('タイムアウトしたときだけ、状態を期限切れにする'))
    a(steps([
        '「承認を待機」を選び、「設定」タブの「アクションのタイムアウト」に 30日より短い期間を入れる。例：P25D（25日）。',
        '「承認を待機」の下の＋を右クリックし、「並列分岐を追加する」を選ぶ。SharePoint の「項目の更新」を追加すると、名前は「項目の更新 2」になる。ID とタイトルは「項目の更新 1」と同じ、状態に 期限切れ と入れる。',
        '「項目の更新 2」の「設定」タブで「この後に実行する」の「承認を待機」を開く。「タイムアウトした」にチェックを入れ、「成功しました」のチェックを外す。',
    ]))
    a(P('タイムアウトを30日より短くするのは、実行が30日の上限に達する前に「承認を待機」だけを終わらせるためです。'
        'そうすると、後ろの「項目の更新」が動ける、という順番。'
        'P25D は ISO 8601 という期間の書き方で、25日を表します。'))
    a(P('アクションのタイムアウトと実行条件を組み合わせる方法は、Power Automate のコミュニティで紹介されている組み方です。'
        'Microsoft Learn のページには、承認の場合の手順としては載っていません。'
        'そこで、タイムアウトを PT10M（10分）にして、承認しないまま待ってみました。'))
    a(shot('「承認を待機」の設定タブ（アクションのタイムアウト）'))
    a(shot('「項目の更新 2」の「この後に実行する」で「タイムアウトした」だけにチェックを入れた画面'))
    a(H3('10分で試した結果'))
    a(P('申請を登録してから10分ほどで、台帳の状態が 期限切れ に書き換わりました。'
        '実行画面では、「承認を待機」が10分2秒でタイムアウトし、「項目の更新 1」は飛ばされ、「項目の更新 2」だけが動いています。'))
    a(shot('タイムアウトした実行の画面（承認を待機がタイムアウト、項目の更新 2 が成功）'))
    a(shot('状態が期限切れに書き換わった申請台帳'))
    a(warn('期限切れを書けても、実行の結果は「失敗」になる',
           '「項目の更新 2」は成功しているのに、実行画面の上には「フロー実行に失敗しました」と出て、実行履歴の状況も 失敗 になりました。'
           '「承認を待機」がタイムアウトしたことが、実行全体の結果として残るためです。'
           '失敗の通知メールが届く設定にしている場合は、期限切れのたびにそれも届くことになります。'
           '台帳に期限切れが書かれていれば、この失敗は想定どおりの動きと考えてかまいません。'))
    a(P('「タイムアウトした」だけにすると、キャンバス上で「項目の更新 2」への線が点線になります。'
        '承認か却下の返事が来たときは「項目の更新 1」だけが、返事が来ないままタイムアウトしたときは「項目の更新 2」だけが動く形。'))
    a(P('期限切れの申請は、承認待ちのビューから外れます。'
        '状態が 期限切れ の行だけを出すビューを別に作っておくと、出し直しが要る申請が分かります。'))
    a(H3('そのほかの仕様'))
    a(ul([
        '台帳の承認者は、依頼を送った時点の相手。承認者が承認アプリで別の人に割り当て直しても、台帳は書き換わらない',
        '申請した人が台帳の行をあとから書き換えても、フローは動き直さない。トリガーが作成されたときだけ動くため',
        '承認の依頼には、申請した人ではなく、フローを作った人の名前が出る（Learn の Standard approvals のページに記載）。詳細の欄に申請した人の名前を入れておく',
    ]))
    a(P('課長のあとに部長の承認も要る場合は、「承認を作成」「項目の更新」「承認を待機」の3つを、もう1組並べます。'
        '2組目の「項目の更新」で承認者を部長に書き換えれば、台帳の承認者がそのとき承認を待っている人になります。'))

    # まとめ
    a(H2('まとめ'))
    a(ul([
        '承認を「承認を作成」と「承認を待機」に分けると、返事を待つ前に台帳を書き換えられる',
        '承認を作成のすぐ後の「項目の更新」で、状態・承認者・依頼日時を書く',
        '承認を待機の後の「項目の更新」で、結果を日本語にして状態に書き、完了日時を日本時間で書く',
        '状態が承認待ちの行を依頼日時の古い順に並べると、いちばん長く止まっている申請が上に来る',
        '1回の実行は最長30日。タイムアウトしたときだけ状態を期限切れにする「項目の更新 2」を足しておく（実行の結果は失敗になる）',
    ]))
    a(sources('この記事で確認したページ（2026-10-17 確認）', [
        ('Standard approvals コネクタのリファレンス（Create an approval・Wait for an approval・既知の問題）', 'https://learn.microsoft.com/en-us/connectors/approvals/'),
        ('SharePoint コネクタのリファレンス（When an item is created・Update item）', 'https://learn.microsoft.com/en-us/connectors/sharepointonline/'),
        ('Power Automate の制限と構成（Run duration 30 days）', 'https://learn.microsoft.com/en-us/power-automate/limits-and-config'),
        ('式の関数リファレンス（utcNow・convertFromUtc・if・equals）', 'https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference'),
        ('Windows の既定のタイム ゾーン（Tokyo Standard Time）', 'https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/default-time-zones'),
    ]))
    a(cta_spot(pid))
    a(disclaimer())
    a('\n\n</div>')
    return "".join(H)


def save(pid):
    html = body(pid)
    sys.path.insert(0, str(HERE.parent))
    from _shots import apply_shots  # 2026-11-30 実画面スクショ（articles/_shots/5058.json）を「★スクショ」の枠に差し込む
    html = apply_shots(html, 5058)
    (HERE / "article.html").write_text(html, encoding="utf-8")
    return html


if __name__ == "__main__":
    if not PUSH:
        save(state.get("post_id") or "")
        print("article.html written")
        sys.exit(0)

    WP, HD = wp()
    payload = {"title": TITLE, "slug": SLUG, "status": "draft", "categories": [CAT], "excerpt": EXCERPT}
    if not state.get("post_id"):
        payload["content"] = save("")
        r = requests.post(f"{WP}/wp-json/wp/v2/posts", headers=HD, json=payload, timeout=120)
        r.raise_for_status()
        state["post_id"] = r.json()["id"]
        STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        print("created draft", state["post_id"])
    pid = state["post_id"]
    cur = requests.get(f"{WP}/wp-json/wp/v2/posts/{pid}", headers=HD, params={"context": "edit", "_fields": "status"}, timeout=60).json()
    if cur.get("status") != "draft":
        sys.exit(f"post {pid} is {cur.get('status')} (not draft). stop.")
    payload["content"] = save(pid)
    r = requests.post(f"{WP}/wp-json/wp/v2/posts/{pid}", headers=HD, json=payload, timeout=120)
    r.raise_for_status()
    print("updated draft", pid, r.json()["status"], r.json()["link"])
