"""Post 2466（Teamsのリアクションを自動集計して「今週のナイスコメント賞」）の中身を、実機で組んだフローに合わせて埋める。
2026-12-05 はる指示「あとで書く みたいな個人的な都合は公開記事に書かないで 内容を埋めて」。
元にした実装＝C:\\Users\\isamu\\Documents\\pac-flows\\vol96-nicecomment\\（2026-08-14 実機）
  - 貯めるフロー：チャットでメッセージに応答があったとき → メッセージの詳細を取得 → 複数の項目の取得 → 条件 → 項目の更新／項目の作成
  - 表彰フロー：繰り返し → 複数の項目の取得（Count desc・上位1件）→ 優勝者を取り出す → Teams 投稿。サンプル3行で全ステップ成功（優勝者＝佐藤）
旧本文は「Graph を毎日呼んで集計」だったが、実装は 2025-08 の Teams リアクション トリガーで1件ずつ数える作り。本文をそちらに揃える。
status は触らない。直す前の本文は _shots/backup に保存。

python articles/_fill_2466_20261205.py          # 下見
python articles/_fill_2466_20261205.py --push   # 反映
"""
import sys, time
from pathlib import Path
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _shots  # noqa: E402

PID = 2466


def P(*lines):
    return "<!-- wp:paragraph -->\n<p>" + "<br>".join(lines) + "</p>\n<!-- /wp:paragraph -->\n\n"


def UL(items):
    return ('<!-- wp:list -->\n<ul class="wp-block-list">' + "".join(f"<li>{i}</li>" for i in items)
            + "</ul>\n<!-- /wp:list -->\n\n")


def H3(t):
    return f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'


def CODE(t):
    return f'<!-- wp:code -->\n<pre class="wp-block-code"><code>{t}</code></pre>\n<!-- /wp:code -->\n\n'


R = [
    # 全体像
    ('<ol class="wp-block-list"><li>毎日（または毎週）対象チャンネルの投稿とリアクションを取得する</li><li>投稿者ごとに、集めたリアクション数を合計する</li><li>1週間ぶんを集計してランキングを作る</li><li>月曜の朝、1位の人へ「おめでとう」メッセージを自動送信する</li></ol>',
     '<ol class="wp-block-list"><li>チャネルの投稿にいいねが付くたびに、その投稿をした人のカウントを台帳に1足す</li><li>台帳はカウントの累計を1人1行で持つ</li><li>発表の日時になったら、カウントがいちばん多い人を台帳から取り出す</li><li>その人の名前を入れて、Teams に「おめでとう」を投稿する</li></ol>'),
    # 使うもの
    ('<ul class="wp-block-list"><li><strong>スケジュール</strong>（繰り返しトリガー）</li><li><strong>Microsoft Teams</strong>（メッセージ取得・通知）</li><li>リアクション数の取得には <strong>Microsoft Graph（HTTP アクション）</strong> を併用すると確実です</li><li>週次の集計値をためる場所として <strong>SharePoint リスト</strong> か <strong>Excel/Dataverse</strong></li></ul>',
     '<ul class="wp-block-list"><li><strong>Microsoft Teams</strong>：「チャットでメッセージに応答があったとき」（リアクションが付いたら動くトリガー）、「メッセージの詳細を取得」、「チャットまたはチャネルでメッセージを投稿する」</li><li><strong>スケジュール</strong>：「繰り返し」トリガー（発表のタイミング）</li><li><strong>SharePoint リスト</strong>：カウントをためる台帳。列はタイトル（投稿者名）とカウント（数値。内部名 Count）</li></ul>'),
    ('標準コネクタだけだとリアクション数は取りにくいので、Graph を一度だけ通すのがコツです。ここは少し中級者向けです。',
     'Teams のコネクタに、リアクションが付いたときに動くトリガーがあります。<br>Graph や HTTP アクションは使わず、標準コネクタだけで組めます。'),
    # ① の見出しと手順
    ('<h3 class="wp-block-heading">① 毎日の集計フロー</h3>',
     '<h3 class="wp-block-heading">① いいねを数えて台帳にためるフロー</h3>'),
    ('<ul class="wp-block-list"><li>トリガー：<strong>スケジュール（例：毎日 18:00）</strong></li><li>対象チャンネルのメッセージ一覧を取得</li><li>各メッセージのリアクション（いいね等）を取得し、<strong>投稿者ごとに件数を加算</strong></li><li>その日の集計を SharePoint リスト等に「氏名・日付・リアクション数」で記録</li></ul>\n<!-- /wp:list -->\n\n',
     '<ul class="wp-block-list">'
     '<li>トリガー：<strong>「チャットでメッセージに応答があったとき」</strong>。追跡する絵文字にいいね（親指を立てた絵文字）、対象にチャネルを選ぶ</li>'
     '<li><strong>「メッセージの詳細を取得」</strong>：トリガーのメッセージ ID を入れて、いいねが付いた投稿の投稿者名を取り出す</li>'
     '<li><strong>「複数の項目の取得」</strong>（SharePoint）：台帳にその人の行があるかを探す。フィルター クエリは Title eq \'投稿者名\'、上位の数は1</li>'
     '<li><strong>「条件」</strong>：見つかった件数が1以上なら「項目の更新」でカウントに1を足す。0件なら「項目の作成」でカウント1の行を作る</li>'
     '</ul>\n<!-- /wp:list -->\n\n'
     + P('いいねが1件付くたびにフローが1回動き、台帳のカウントが1つ増えます。',
         '毎日まとめて数え直す作りにしていないのは、トリガーがリアクション1件ごとに動くためです。')
     + P('カウントに1を足す「項目の更新」では、カウントの欄に次の式を入れています。')
     + CODE("add(int(first(body('複数の項目の取得')?['value'])?['Count']), 1)")
     + P('first() で見つかった1行目を取り、今のカウントを int() で数値にしてから1を足しています。',
         '台帳の列は、内部名を英語の Count で作ってから、表示名をカウントにしました。')
     + H3('この作りで押さえておく仕様')
     + UL(['追跡できる絵文字は、トリガー1つにつき1種類。いいねとハートを両方数えるなら、絵文字ごとにフローを分ける',
           '台帳の行は投稿者の表示名で探している。同じ表示名の人が2人いると、同じ行に足される',
           '自分の投稿に自分でいいねを付けても、トリガーは動く（テストはこれで1人で確かめられる）'])),
    # ② の手順
    ('<ul class="wp-block-list"><li>トリガー：<strong>スケジュール（毎週月曜 9:00）</strong></li><li>直近1週間ぶんの記録を取得し、<strong>氏名ごとに合計</strong></li><li>合計が最大の人（＝今週のナイスコメント賞）を特定</li><li>その人へ Teams で「おめでとう」メッセージを送信＋チャンネルにもランキングを投稿</li></ul>',
     '<ul class="wp-block-list"><li>トリガー：<strong>「繰り返し」</strong>（例：毎週月曜 9:00、タイム ゾーンは東京）</li><li><strong>「複数の項目の取得」</strong>（SharePoint）：並べ替え順に Count desc、上位の数に1を入れる。カウントの多い順に並べて、先頭の1行だけを取る</li><li><strong>「作成」</strong>：first() で1行目のタイトル（投稿者名）を取り出す。下の画面では名前を「優勝者を取り出す」に変えている</li><li><strong>「チャットまたはチャネルでメッセージを投稿する」</strong>：取り出した名前を入れて発表する</li></ul>'),
    ('<pre class="wp-block-code"><code>&#x1f3c6; 今週のナイスコメント賞 発表！\n\n&#x1f947; 1位：@{1位の人}（@{合計数} リアクション）\n&#x1f948; 2位：…\n&#x1f949; 3位：…\n\n今週もたくさんの反応をありがとうございました！\n来週もお気軽に投稿・リアクションしてくださいね&#x1f60a;</code></pre>',
     "<pre class=\"wp-block-code\"><code>ナイスコメント賞の発表です。\n今回いちばんリアクションを集めたのは @{outputs('優勝者を取り出す')} さんでした。\nおめでとうございます。素敵なコメントをありがとうございました。</code></pre>"),
    # 効果の後ろに試した結果
    ('<ul class="wp-block-list"><li>「リアクションすること」自体が前向きな行動として可視化される</li><li>発表が楽しみになり、投稿のハードルが下がる</li><li>盛り上げ役を人がやり続けなくても、空気が自走しはじめる</li></ul>\n<!-- /wp:list -->\n\n',
     '<ul class="wp-block-list"><li>「リアクションすること」自体が前向きな行動として可視化される</li><li>発表が楽しみになり、投稿のハードルが下がる</li><li>盛り上げ役を人がやり続けなくても、空気が自走しはじめる</li></ul>\n<!-- /wp:list -->\n\n'
     + H3('試したときの結果')
     + P('台帳にサンプルの3行（佐藤 24、田中 18、鈴木 11）を入れて、表彰フローを手動で実行しました。',
         '4つのアクションはすべて成功し、取り出された名前は佐藤、Teams への投稿は3秒で終わっています。')
     + P('台帳のカウントは累計のまま残ります。',
         '週ごとに数え直したい場合は、発表のあとで台帳のカウントを0に戻すアクションを足す必要があります。')),
    # 締めの吹き出し
    ('少し背伸びするフローですが、効果は抜群。詰まったら PA45 で一緒に分解しましょう。',
     'フローは2本に分かれますが、使うのは標準コネクタだけです。<br>詰まったところは PA45 で一緒に見ています。'),
]


def main():
    wp, auth = _shots._env()
    j = requests.get(f"{wp}/wp-json/wp/v2/posts/{PID}", params={"context": "edit"}, auth=auth, timeout=60).json()
    raw = j["content"]["raw"]
    new = raw
    for old, rep in R:
        n = new.count(old)
        if n != 1:
            raise SystemExit(f"置き換え対象が {n} 件: {old[:60]!r}")
        new = new.replace(old, rep)
    print(j["status"], len(raw), "->", len(new))
    if "--push" in sys.argv:
        bk = _shots.DIR / "backup"; bk.mkdir(parents=True, exist_ok=True)
        (bk / f"{PID}-fill-{time.strftime('%Y%m%d-%H%M%S')}.html").write_text(raw, encoding="utf-8")
        r = requests.post(f"{wp}/wp-json/wp/v2/posts/{PID}", auth=auth, json={"content": new}, timeout=120)
        r.raise_for_status()
        print("UPDATED status:", r.json()["status"])
    else:
        (_shots.DIR / "preview").mkdir(parents=True, exist_ok=True)
        (_shots.DIR / "preview" / f"{PID}-fill.html").write_text(
            f'<meta charset="utf-8"><div style="max-width:820px;margin:auto;font-family:sans-serif">{new}</div>', encoding="utf-8")


if __name__ == "__main__":
    main()
