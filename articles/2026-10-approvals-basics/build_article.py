#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""記事⑥ Power Automate 承認フローの作り方｜承認（Approvals）コネクタの基本
- 2026-10-14 作成。共通の指示＝articles/_brief/2026-10-new-articles-brief.md
- 2374（Forms×承認・PA45第8回）と重ならないよう「承認コネクタそのものの基本」に絞る
- アクション名はメモリ reference_pa_connector_action_names_ja（デザイナー実画面）を正とする
- 承認の種類・設定項目名は Microsoft Learn の日本語表記。デザイナー上の表記はスクショで要確認
- WordPress下書き。status:draft固定。post_state.json で同じ Post を上書きする

  python build_article.py          # article.html を作るだけ
  python build_article.py --push   # WP下書きを作成/更新（初回は作成→post_idを入れて再更新）
"""
import base64, json, pathlib, re, sys
import requests

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
STATE = HERE / "post_state.json"
PUSH = "--push" in sys.argv

TITLE = "Power Automate 承認フローの作り方｜承認コネクタの基本"  # 2026-11-27 42字→32字（検索結果で切れないように）
SLUG = "power-automate-approvals-basics"
CAT = 76
EXCERPT = ("Power Automate の承認コネクタの基本を、中心になる「開始して承認を待機」を軸に整理した記事です。"
           "承認の種類の違い、承認者への届き方、承認・却下の結果で処理を分ける形、30日で止まる制限までをまとめています。")

URL_2374 = "https://www.automate136.com/pa45-vol8-approvals/"
URL_594 = "https://www.automate136.com/purchase-approval-flow/"
URL_239 = "https://www.automate136.com/approvalpowerautomate/"

sys.path.insert(0, str(ROOT / "articles"))
from _navkit import NAV_CSS, make_nav  # noqa: E402

CSS = """<style>
.mb-body > p{margin:1.9em 0!important;line-height:2.05!important;}
.mb-body > h2{margin-top:2.8em!important;}
.mb-body > h3{margin-top:2.4em!important;}
.mb-body > ul{margin:1.7em 0!important;line-height:2.0;}
.mb-body > ul li{margin:.55em 0;}
.mb-learn{background:#f3f7fd;border:1px solid #d5e2f4;border-left:5px solid #5b8fd1;border-radius:10px;padding:14px 20px;margin:4px 0 30px;color:#34506f;line-height:1.9;}
.mb-learn .lt{font-weight:800;color:#14528f;margin:0 0 6px;}
.mb-learn ul{margin:0;padding-left:1.3em;}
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
.mb-flow{display:flex;flex-direction:column;align-items:center;gap:0;margin:34px 0;}
.mb-flow .bx{width:100%;max-width:520px;background:#fff;border:2px solid #14528f;border-radius:12px;padding:12px 16px;text-align:center;font-weight:700;color:#14528f;line-height:1.6;}
.mb-flow .bx small{display:block;font-weight:400;color:#475569;font-size:.85em;}
.mb-flow .ar{color:#94a3b8;font-size:1.3em;line-height:1.6;}
.mb-flow .br{display:flex;gap:12px;width:100%;max-width:520px;}
.mb-flow .br .bx{flex:1;}
.mb-flow .bx.ok{border-color:#2f855a;color:#2f855a;}
.mb-flow .bx.ng{border-color:#b91c1c;color:#b91c1c;}
.mb-src{background:#fafafb;border:1px solid #e5e7ef;border-radius:12px;padding:18px 24px;margin:34px 0;font-size:.88em;color:#4b5563;line-height:1.9;}
.mb-src .sc-ttl{font-weight:800;color:#1f2937;margin:0 0 10px;}
.mb-src ul{margin:0;padding-left:1.3em;}
.mb-src a{color:#1d4ed8;font-weight:700;}
.mb-arch{margin:30px 0 34px;background:#eef2f7;border:1px solid #cbd5e1;border-radius:16px;padding:14px;}
.mb-arch img{width:100%;height:auto;display:block;border-radius:10px;}
.mb-arch figcaption{font-size:.88em;color:#475569;margin-top:10px;line-height:1.7;}
.shot-todo{background:#fff7ed;border:2px dashed #f59e0b;border-radius:10px;padding:14px 18px;color:#b45309;font-weight:700;text-align:center;margin:28px 0;}
</style>"""
CSS = CSS.replace("</style>", NAV_CSS + "</style>")


def jp(t):
    return re.sub(r'。(?![」）】、\s<]|$)', '。<br>', t)


P = lambda t: f"\n\n<p>{jp(t)}</p>"
H2 = lambda t: f"\n\n<h2>{t}</h2>"
H3 = lambda t: f"\n\n<h3>{t}</h3>"
def ul(items): return "\n\n<ul>" + "".join(f"\n<li>{jp(i)}</li>" for i in items) + "\n</ul>"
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
IMG = {"arch": HERE / "assets" / "arch.png"}
ALT = {"arch": "承認フローの構成図。申請が届く、開始して承認を待機、承認者に Teams やメールで届く、条件で承認と却下に分ける、の4つが左から右に並ぶ"}


def img_url(key):
    """画像のURL。--push のときだけ WP メディアに上げ、post_state.json の media に覚える（2026-11-28 構成図を足すときに追加）"""
    media = state.setdefault("media", {})
    if key in media:
        return media[key]["url"]
    p = IMG[key]
    if not PUSH:
        return p.as_uri()
    WP, HD = wp()
    mh = dict(HD); mh["Content-Disposition"] = f'attachment; filename="approvals-basics-{key}.png"'; mh["Content-Type"] = "image/png"
    r = requests.post(f"{WP}/wp-json/wp/v2/media", headers=mh, data=p.read_bytes(), timeout=180); r.raise_for_status(); j = r.json()
    requests.post(f"{WP}/wp-json/wp/v2/media/{j['id']}", headers=HD, json={"alt_text": ALT[key]}, timeout=60)
    media[key] = {"id": j["id"], "url": j["source_url"]}
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print("uploaded", key, j["id"])
    return j["source_url"]


def arch(cap):
    return (f'\n\n<figure class="mb-arch"><img src="{img_url("arch")}" alt="{ALT["arch"]}" width="1200" height="532" />'
            f'<figcaption>{cap}</figcaption></figure>')


def cta_spot(pid):
    return ('\n\n<div class="mb-cta pa" data-cta="spot" style="margin:42px 0;padding:18px 22px;border-radius:16px;text-align:center;background:linear-gradient(135deg,#eaf2fc,#d8e8fa);border:1px solid #b8d3ef;">'
            '<p style="font-weight:800;font-size:1.08em;margin:0 0 6px;color:#14528f;">この手順で止まったときは</p>'
            '<p style="margin:0 0 12px;font-size:.92em;color:#475569;line-height:1.7;">1つの困りごとを1問1,000円で受け、持ち帰って確かめてから、画面つきの手順書でお返ししています。</p>'
            f'<a href="https://www.automate136.com/spot-soudan/?utm_source=automate136&amp;utm_medium=blog_cta&amp;utm_content=p{pid}" target="_blank" rel="noopener" style="display:inline-block;background:#0B6BCB;color:#fff;text-decoration:none;font-weight:700;padding:10px 22px;border-radius:999px;">個別相談の内容を見る</a></div>')
def disclaimer():
    return ('\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 本記事は公開日時点の情報をもとに、筆者が学んで試した内容を整理したものです。'
            'Power Automate の画面や仕様は更新されることがあるため、最新の状況は公式情報（Microsoft Learn）もあわせてご確認ください。</p>'
            '\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 本記事の構成の一部は、AI と壁打ちしながら作成しています。</p>')


NAVSTEPS = ['承認コネクタの中身', '承認の種類', '設定する項目', '承認者への届き方', '結果で分ける', '制限']
nav, goal = make_nav(NAVSTEPS, jp)


def body(pid):
    H = []; a = H.append
    a(CSS)
    a('\n\n<div class="mb-body">')
    a('\n\n<div class="mb-learn"><p class="lt">この記事でわかること</p><ul>'
      '<li>承認コネクタの4つのアクションと、「開始して承認を待機」の役割</li>'
      '<li>承認の種類（全員・最初に応答・カスタム応答・順次）の違いと、承認者への届き方</li>'
      '<li>承認・却下の結果で処理を分ける形と、30日で止まる制限</li>'
      '</ul></div>')
    a(P('Power Automate で承認フローを作るときは、承認（Approvals）コネクタを使います。'))
    a(P('この記事は、承認コネクタそのものの基本をまとめたものです。'
        '中心になるアクション「開始して承認を待機」を軸に、承認の種類、承認者への届き方、結果で処理を分ける形までを順に整理します。'))
    a(P('Microsoft Forms の申請を承認に回して通知するまでの手順は、別の記事に書いています。'
        f'<a href="{URL_2374}">Power Automate 承認フローの作り方｜Forms×Approvals（PA45 第8回）</a>です。'
        '1本作りながら覚えたい場合は、そちらから読むほうが早いと思います。'))

    # 全体像（2026-11-28 文字だけの流れ図を、公式アイコン入りの構成図に差し替え）
    a(arch('▲ この記事で扱う範囲。真ん中の「開始して承認を待機」と、右端の分岐が中心'))
    a(P('承認フローの形は、ほとんどがこの並びになります。'
        '左から順に、申請が届く、承認を頼んで待つ、承認者が応答する、結果で処理を分ける、の4段です。'))
    a(P('このうちトリガーは、Forms でも SharePoint でもかまいません。'
        'この記事では、真ん中の「開始して承認を待機」と、右端の分岐に絞って見ていきます。'))

    # 1
    a(nav(1))
    a(H2('承認コネクタに入っている4つのアクション'))
    a(goal('承認コネクタのアクションの違いを見ます。', 'どの場面でどのアクションを使うかが分かります。', read=True))
    a(term('承認（Approvals）コネクタ',
           '人の判断（承認・却下）をフローの途中に挟むためのコネクタ。'
           'デザイナーのアクション一覧では「Standard approvals」という名前で表示されます。'
           'Microsoft Learn では標準コネクタと書かれていて、Office 365 のライセンスで使える範囲に入ります。'))
    a(P('デザイナーで「Standard approvals」を開くと、アクションは次の4つです。'
        '説明は Microsoft Learn のコネクタのページをもとにしています。'))
    a(table(['アクション名', 'すること'], [
        ['開始して承認を待機', '承認を始めて、完了するまでフローを止めて待つ。'],
        ['承認を作成', '承認を始めるが、完了は待たない。フローはそのまま次へ進む。'],
        ['承認を待機', '作成済みの承認を指定して、その完了を待つ。'],
        ['開始してテキストの承認を待機', '文面の候補を送り、承認者にそのまま認めるか直してもらう。'],
    ]))
    a(shot('「アクションを追加する」で Standard approvals を開き、4つのアクションが並んでいる画面'))
    a(P('Microsoft Learn でも、承認をすぐに始める場合は「開始して承認を待機」を使うと案内されています。'
        '1つの申請を1回の承認で済ませるフローなら、このアクション1つで足ります。'))
    a(P('「承認を作成」と「承認を待機」は、送る処理と待つ処理を分けたいときに使います。'
        '送ったあとに別の処理をはさみたい場合や、後で触れる30日を超える承認の組み方で出てきます。'))

    # 2
    a(nav(2))
    a(H2('承認の種類は5つ'))
    a(goal('「開始して承認を待機」の承認の種類を比べます。', '承認者が1人か複数か、順番があるかで、どれを選ぶかが決められます。', read=True))
    a(P('「開始して承認を待機」を置くと、最初に承認の種類を選びます。'
        'デザイナーのドロップダウンに出る種類は次の5つです（2026年11月に実画面で確認）。'
        'Learn の日本語ページとは表記が少し違い、たとえば Learn の「順次承認」は、画面では「連続した承認」になっていました。'))
    a(table(['承認の種類（デザイナーの表記）', '動き'], [
        ['承認/拒否 - すべてのユーザーの承認が必須', '承認者全員の応答を待つ。誰か1人が拒否した時点でも次へ進む。'],
        ['承認/拒否 - 最初に応答', '承認者のうち誰か1人が応答すれば完了する。'],
        ['カスタム応答 – すべての応答を待機', '選択肢を自分で決める。承認者全員の応答で完了する。'],
        ['カスタム応答 – 1 つの応答を待機', '選択肢を自分で決める。誰か1人の応答で完了する。'],
        ['連続した承認', '決めた順番で1人ずつ依頼する。前の人が応答すると次の人に回る。'],
    ]))
    a(shot('「承認の種類」のドロップダウンを開いた画面（デザイナー上の表記を Learn と照合する）'))
    a(term('カスタム応答',
           '承認/拒否の2択ではなく、選択肢を自分で決められる種類。'
           'Learn の例では、値引きの依頼に対して「最大 5%」「最大 10%」「最大 15%」「却下」の4つから選んでもらう形が載っています。'))
    a(P('承認者が1人なら、承認/拒否のどちらの種類を選んでも動きは同じです。'
        '違いが出るのは、承認者を複数にしたときです。'))
    a(ul([
        '課長か部長のどちらかが見ればよい：承認/拒否 - 最初に応答',
        '関係者全員の確認が要る：承認/拒否 - すべてのユーザーの承認が必須',
        '課長の確認が済んでから部長に回したい：連続した承認',
    ]))
    a(P('私は、最初は承認者1人・承認/拒否で作って動かします。'
        '複数の承認者が要るとわかってから、種類を変えています。'))

    # 3
    a(nav(3))
    a(H2('「開始して承認を待機」で設定する項目'))
    a(goal('承認の依頼に何を書くかを見ます。', '承認者が判断できる依頼の形が分かります。', read=True))
    a(P('承認の種類を選ぶと、入力欄が出てきます。'
        '承認/拒否の種類で使う主な項目は次のとおりです。'))
    a(table(['項目', '入れるもの'], [
        ['タイトル', '承認依頼の件名。何の承認かが一目で分かる言葉を入れる。'],
        ['担当者', '承認する人。メールアドレスなどで指定し、複数ならセミコロン（;）で区切る。'],
        ['詳細', '申請の中身。承認者が判断に使う情報を入れる。Markdown で見出しや表も書ける。'],
        ['アイテム リンク', '申請の元データ（SharePoint の項目など）へのリンク。'],
    ]))
    a(shot('「開始して承認を待機」の設定パネル（承認の種類・タイトル・担当者・詳細・詳細パラメーター）'))
    a(note('項目名について',
           '承認する人の欄は、PA45 第8回で使った画面では「担当者」でした。'
           'Microsoft Learn の日本語ページでは「割り当て先」と書かれています。'
           '同じ欄なので、Learn を読むときは読み替えが必要です。'))
    a(P('担当者の欄には、メールアドレスのほかに UPN（サインインに使う名前）も入れられます。'
        'Microsoft Entra ID のユーザー ID でも指定できます。'
        'ここはコネクタのリファレンスに載っている仕様です。'))
    a(P('詳細の欄に申請の中身を入れておくと、承認者はメールや Teams の上で判断できます。'
        '中身が空だと、承認者が元のデータを探しに行くことになるためです。'))

    # 4
    a(nav(4))
    a(H2('承認依頼は、承認者にどう届くか'))
    a(goal('承認者の側で、依頼がどこに出るかを見ます。', '承認者に「どこを見ればよいか」を伝えられるようになります。', read=True))
    a(P('Microsoft Learn によると、承認者は次の場所から依頼に応答できます。'))
    a(ul([
        'Outlook のメール：届いたメールの中のボタンで承認・却下できる',
        'Microsoft Teams：Teams の「承認」アプリから応答できる',
        'Power Automate の承認センター：make.powerautomate.com の左のメニュー「承認」',
        'Power Automate モバイル アプリ：スマートフォンから応答できる',
    ]))
    a(term('承認センター',
           'Power Automate の左のメニューにある「承認」の画面。'
           '「受信済み」「送信済み」「履歴」の3つのタブで、届いた承認・送った承認・終わった承認を見られます。'
           '送った側が承認依頼をキャンセルするのもこの画面です。'))
    a(shot('承認者に届いた承認依頼メール（承認・拒否のボタンが見える状態）'))
    a(shot('make.powerautomate.com の「承認」画面（受信・送信・履歴のタブ）'))
    a(P('メールの送信元は、フローの作成者のアドレスではありません。'
        'Learn のコネクタのページには、承認メールは決まったメールアカウントから送られる、と書かれています。'
        'あわせて、承認の詳細には常にフローの作成者が表示される仕様です。'))
    a(P('実際にテストで送ってみると、差出人は flow-noreply@microsoft.com でした。'
        '自分宛てに届いたメールは、受信トレイの「優先」ではなく「その他」に入っていました。'))
    a(P('Teams 側は、最初は「承認」アプリを追加していなかったため、Teams のチャットやアクティビティには何も届いていませんでした。'
        'あとから Teams の左の「…」で「承認」を検索してアプリを追加すると、追加する前に送られた承認も「受信済み」に並んでいました。'))
    a(shot('Teams の「承認」アプリの受信済み一覧'))
    a(P('一覧の行を開くと、詳細の欄の中身と、承認・拒否のボタンが出ます。'
        'コメントもここで書けるので、承認者がメールを探さなくても Teams の中で応答できます。'))
    a(shot('Teams の「承認」アプリで承認要求を開いた画面'))
    a(P('Teams で応答してもらう運用にするなら、承認者の Teams に「承認」アプリが入っているかを先に確かめておくと安心です。'))
    a(P('運用を始める前に、承認者へ届く場所と見た目を一度伝えておくようにしています。'
        '送信元がフローの作成者ではないので、知らない差出人のメールとして読み流されることがあるからです。'))

    # 5
    a(nav(5))
    a(H2('承認・却下の結果で処理を分ける'))
    a(goal('承認の結果を受け取って、分岐させる形を見ます。', '承認のときと却下のときで、別の処理を置けるようになります。', read=True))
    a(P('「開始して承認を待機」は、承認者が応答するとフローを先へ進めます。'
        'その結果は、動的コンテンツの「結果」に入っています。'))
    a(term('動的コンテンツ',
           '前のトリガーやアクションが出した値を、後のアクションで使うための部品。'
           '入力欄を選ぶと一覧が出てきて、そこから選ぶだけで値が入ります。'))
    a(P('承認/拒否の種類なら、結果の値は Approve か Reject です。'
        '画面が日本語でも、中の値は英語のまま返ってきます。'
        'Learn のコネクタのページ（英語版）でも、Approve と Reject は大文字・小文字を区別すると書かれています。'))
    a(P('分岐は「コントロール」の「条件」で作ります。'))
    a(ul([
        '左の値：「開始して承認を待機」の動的コンテンツ「結果」',
        '真ん中：「等しい」を選ぶ',
        '右の値：Approve と入力',
    ]))
    a(shot('「条件」に「結果」と Approve を設定した画面'))
    a(P('式で書く場合は次の形です。'))
    a(code("equals(outputs('開始して承認を待機')?['body/outcome'], 'Approve')"))
    a(P('True の側に承認のときの処理、False の側に却下のときの処理を置きます。'
        '承認者のコメントや名前も動的コンテンツから取れるので、申請者への通知に入れられます。'))
    a(warn('日本語で比べると一致しない',
           '右の値に「承認」と日本語で入れると、結果の Approve と一致せず、常にいいえの側に進みます。'
           'Learn の日本語ページでも訳文が「承認」になっている箇所があるため、Approve の英語で入れます。'))
    a(P('カスタム応答の場合は、結果に自分で決めた選択肢の文字がそのまま入ります。'
        '選択肢が3つ以上あるときは、「条件」を重ねず、「スイッチ」で結果の値ごとに分けるようにしています。'
        '条件を重ねると分岐が入れ子になり、あとから読みにくくなるためです。'))

    # 6
    a(nav(6))
    a(H2('承認フローの制限と、向かない場面'))
    a(goal('承認フローで先に押さえておく制限を見ます。', '作ったあとで動かなくなる原因を、先に避けられます。', read=True))
    a(H3('30日で止まる'))
    a(P('クラウドフローの1回の実行は、最長30日です。'
        'Learn の制限のページには、承認のように待っているステップも含めて、30日を過ぎるとタイムアウトすると書かれています。'))
    a(P('承認者が1か月以上放置するような承認には、「開始して承認を待機」1つの形は向きません。'
        'Learn では、承認を送るフローと、応答を受けて処理するフローの2本に分ける形が案内されています。'
        '承認のデータは Dataverse に置きます。'))
    a(term('Dataverse',
           'Power Platform のデータの保存場所。'
           '承認の記録もここに保存されます。'))
    a(H3('最初の1回だけ準備が要る環境がある'))
    a(P('既定の環境では、承認のための Dataverse のデータベースは自動で作られます。'
        '既定以外の環境で初めて承認を使うときは、最初の承認フローを動かす人にその環境の管理者ロールが要ると Learn に書かれています。'
        'データベースの準備に数分かかり、初回の実行が遅れることもあります。'))
    a(H3('日時の表示'))
    a(P('Learn には、承認メールに出る日時は UTC（協定世界時）で、変更できないと書かれています。'
        '日本時間で見せたい場合は、詳細の欄に日本時間に変換した日時を入れる形が紹介されています。'))
    a(P('ただ、2026年11月にテストで届いたメールでは、作成日は日本時間（22:41）で表示されていました。'
        'どの条件で UTC になるのかは、まだ確かめていません。'
        '日時を確実に日本時間で見せたいときは、Learn の形どおり詳細の欄に入れておくのが確実です。'))
    a(H3('ゲストユーザーはメールから応答できない'))
    a(P('テナントのゲストユーザーは、Outlook のメールの中から承認できません。'
        'Power Automate の画面に入って応答する必要があります。'
        '社外の人に承認を頼む運用では、ここが手間になります。'))

    # まとめ
    a(H2('まとめ'))
    a(ul([
        '承認コネクタの中心は「開始して承認を待機」。送って、返事が来るまで待つ',
        '承認者が複数になったら、承認の種類（全員・最初に応答・順次）を選び分ける',
        '依頼は Outlook・Teams・承認センター・モバイル アプリに届く',
        '結果は Approve / Reject の英語。「条件」で比べて処理を分ける',
        '1回の実行は30日まで。長くかかる承認は2本のフローに分ける',
    ]))
    a(P('実際に1本作る手順は、次の記事に書いています。'))
    a(ul([
        f'<a href="{URL_2374}">Power Automate 承認フローの作り方｜Forms×Approvals（PA45 第8回）</a>：Forms の申請を承認に回す',
        f'<a href="{URL_594}">物品購入申請の承認フロー</a>：申請内容を承認者に渡して、結果を Teams で返す例',
        f'<a href="{URL_239}">承認フローを簡単に作成する方法</a>：残業申請を例にした、手動トリガーからの組み方',
    ]))
    a(sources('この記事で確認した Microsoft Learn のページ（2026-10-14 確認）', [
        ('Power Automate の承認の入門ページ（get-started-approvals）', 'https://learn.microsoft.com/ja-jp/power-automate/get-started-approvals'),
        ('Power Automate での承認ワークフローを作成し、テストします', 'https://learn.microsoft.com/ja-jp/power-automate/modern-approvals'),
        ('操作方法 - 承認フローを含む上位シナリオ', 'https://learn.microsoft.com/ja-jp/power-automate/approvals-howto'),
        ('標準承認（コネクタのリファレンス）', 'https://learn.microsoft.com/ja-jp/connectors/approvals/'),
        ('自動化フロー、スケジュールされたフロー、インスタント フローの制限事項', 'https://learn.microsoft.com/ja-jp/power-automate/limits-and-config'),
    ]))
    a(cta_spot(pid))
    a(disclaimer())
    a('\n\n</div>')
    return "".join(H)


# ---------------- WP ----------------
state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"post_id": None}


def wp():
    env = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1); env[k.strip()] = v.strip()
    url = env["WP_URL"].rstrip("/")
    auth = base64.b64encode(f"{env['WP_USER']}:{env['WP_PASS']}".encode()).decode()
    return url, {"Authorization": f"Basic {auth}"}


def save(pid):
    html = body(pid)
    from _shots import apply_shots  # 2026-11-28 実画面スクショ（articles/_shots/4987.json）を「★スクショ」の枠に差し込む
    html = apply_shots(html, 4987)
    (HERE / "article.html").write_text(html, encoding="utf-8")
    return html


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
payload["content"] = save(pid)
r = requests.post(f"{WP}/wp-json/wp/v2/posts/{pid}", headers=HD, json=payload, timeout=120)
r.raise_for_status()
print("updated draft", pid, r.json()["status"], r.json()["link"])
