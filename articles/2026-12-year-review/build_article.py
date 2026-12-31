#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""2026年の活動まとめ。文体は haru-writing-style「0-2」。社内の数字は書かない。WP下書きのみ、公開ははる本人。
  python build_article.py [--push]
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import _inhouse_series as S
from _eyecatch_kit import render

S.SERIES_NOTE = ""
W = "https://www.automate136.com"
TITLE = "2026年の活動まとめ｜勉強会と登壇で、人とのつながりが増えた1年"
SLUG = "2026-activity-review"
EXCERPT = ("2026年は、オンラインの勉強会 PA45 を始め、社内のミートアップや社外での登壇にも取り組みました。"
           "第1回の心配ごとから、寝ながら話した年末の登壇まで、今年の出来事を書き残します。")
eye = HERE / "assets" / "eyecatch.png"
if not eye.exists():
    render(77, "活動の記録", "2026年の活動まとめ", "<b>つながり</b>が増えた1年", "PA45・社内ミートアップ・登壇・Copilot", eye)
post = S.Post(HERE, "year-review-2026", {"eyecatch": eye})
P = lambda t: f"\n\n<p>{t}</p>"
A = lambda t, slug: f'<a href="{W}/{slug}/">{t}</a>'

C = lambda t, g, n: f'<a href="https://{g}.connpass.com/event/{n}/">{t}</a>'

B = [
 P("2026年も今日で終わりです。PA45 の第1回が3月だったので、始めてからまだ1年経っていません。その間に知り合いがずいぶん増えました。今年あったことを、思い出せるうちに書いておきます。"),
 S.H2("2026年の主な活動"),
 S.table(['<span style="white-space:nowrap">時期</span>', "活動"], [
  ['<span style="white-space:nowrap">2月</span>', "社内で初めてのミートアップを開催"],
  ['<span style="white-space:nowrap">3月</span>', "PA45 第1回を開催。広島のコミュニティ PLUG で、初めての現地イベントを運営"],
  ['<span style="white-space:nowrap">5〜6月</span>', "「なんでもCopilot」で2回登壇。PLUG と社内ミートアップの2回目を開催"],
  ['<span style="white-space:nowrap">8月</span>', "PLUG の3回目を開催"],
  ['<span style="white-space:nowrap">9〜10月</span>', "社外のイベント6件に登壇。札幌の「なんでもCopilot」に参加"],
  ['<span style="white-space:nowrap">11月</span>', "Copilot の認定試験 AB-730 の勉強会を開始"],
  ['<span style="white-space:nowrap">12月</span>', "ビリビリ☆Power Apps同好会の3周年登壇大会に登壇"],
 ]),
 S.H2("PA45、独り言にならずに済んだ第1回"),
 P(A("第1回", "powerautomate45001") + "でいちばん怖かったのは、誰も来ないことでした。Teams に入っても自分ひとりで、45分間しゃべり続ける。そんな場面を想像していたので、終わったときの感想は「よかった、人がいた」です。"),
 P("それが30回を超えて、参加者はのべ1,500名になりました。木曜の夜、仕事のあとに Power Automate を触りに来てくださる方がこれだけいるのは、すごいことだと思います。"),
 P("アンケートには毎回目を通しています。第5回でたとえ話に大根と「条件おじさん」を出したところ、「だいこんに面接おじさん、とっても楽しかったです！」と書いてくださった方がいました。フローの説明より、おじさんのほうが記憶に残ったのかもしれません。"),
 P("「途中でついていけなくなった」という回答もあります。45分だと、どうしても置いていってしまう方が出ます。ここはまだ解決できていなくて、今のところはスライドと録画を残して、あとから見てもらう形です。"),
 S.H2("社内ミートアップの「おぉー！」"),
 P("2月に、社内で" + A("初めてのミートアップ", "powerplatform-meetup") + "を開きました。案内は全社に流さず、運営メンバーが知り合いにメールを送り、受け取った人がまた誰かに転送する、という広がり方です。知り合いに誘われると、ちょっと行ってみようかという気になるようです。"),
 P("Power Apps の体験会では、ボタンを押して入力フォームが開いただけで「おぉー！」と声が上がりました。普段から触っていると、画面が切り替わるくらいでは何とも思わなくなっています。「自分で作ったのが動いた！」と喜んでいる人を見て、こちらまで嬉しくなりました。"),
 P("6月の" + A("2回目", "powerplatform-meetup-2") + "は、用意していた題材が直前に使えなくなりました。Copilot のプレビュー機能が、アップデートで動かなくなったためです。結局、Power Automate のテンプレートを使う内容に替えています。プレビュー機能を当てにするのは怖い、というのが今年の教訓です。"),
 S.H2("11のイベントで話しました"),
 P("ゲスト出演も入れると、今年は11件でした。"),
 S.table(['<span style="white-space:nowrap">日付</span>', "イベント", "話した内容"], [
  ['<span style="white-space:nowrap">3/14</span>', C("DX推進 Power Platform MeetUp文化祭 in Hiroshima（PLUG）", "plug", 381240) + "<br>広島・ハイブリッド", "リアクションは、未来を広げる最小の起点（LT）"],
  ['<span style="white-space:nowrap">3/19</span>', C("一歩をフミダセTV 第25話", "ippo", 386774) + "<br>オンライン", "これまでのキャリアと今の活動（ゲスト出演）"],
  ['<span style="white-space:nowrap">5/13</span>', C("なんでもCopilot #80 LT大会", "nandemo", 390633) + "<br>オンライン", "Copilot に相談して、会議コストを知らせる Bot を作った話（LT）"],
  ['<span style="white-space:nowrap">6/6</span>', C("なんでもCopilot 大阪", "nandemo", 389878) + "<br>大阪・現地", "学びを、成果に変える。Copilot と Power Platform で進める社内DX"],
  ['<span style="white-space:nowrap">9/19</span>', C("Japan Microsoft 365 Users Group 第57回", "jpo365ug", 405603) + "<br>オンライン", "エージェントに渡す前に。Power Automate で終わる仕事の見つけ方"],
  ['<span style="white-space:nowrap">9/24</span>', C("ビジュアルプログラミングIoTLT vol.24", "iotlt", 400538) + "<br>オンライン", "作らせる前に、使ってもらう（LT）"],
  ['<span style="white-space:nowrap">10/1</span>', C("CUGJ_MEETUP Vol.22", "cugj", 407194) + "<br>オンライン", "答えるエージェントから、仕事を進めるエージェントへ（LT）"],
  ['<span style="white-space:nowrap">10/19</span>', C("RPACommunity Power Automate スペシャル", "rpacommunity", 407193) + "<br>オンラインで登壇", "講座の運営をクラウドフローで自動化した話（LT）"],
  ['<span style="white-space:nowrap">10/26</span>', C("Happy Low-Code ゲスト回", "happylowcode", 406298) + "<br>オンライン", "AI が画面を操作する時代に、PAD が活躍できる場所"],
  ['<span style="white-space:nowrap">10/31</span>', C("気ままに勉強会 #151", "kimamani", 410972) + "<br>オンライン", "SharePoint リストを、フローが動き出す操作盤にする"],
  ['<span style="white-space:nowrap">12/26</span>', C("ビリビリ☆Power Apps同好会 3周年登壇大会", "biribiri", 411690) + "<br>オンライン", "Copilot に渡さなくていい仕事"],
 ]),
 P("3月の広島で話したのは、「いいね」の話です。会社で一人で Power Platform を触っていた頃、X で広島のコミュニティの投稿を見つけて、いいねを押しました。あれを押していなければ、PLUG の運営も PA45 もやっていなかったかもしれません。PLUG では今年、3月、5月、8月の3回イベントを開いています。"),
 P("「一歩をフミダセTV」では、Power Automate との出会いを話しました。会社の RPA 講座に、産業用ロボットの講座だと思い込んで申し込んだのが最初です。案内のメールをちゃんと読んでいませんでした。行ってみたらロボットは出てこず、代わりに Power Automate がありました。"),
 P(A("6月の大阪", "nandemo-copilot-osaka-lt") + "では、初対面の方に「役立ってます」と声をかけてもらいました。発信を見て、名前まで知ってくださっていたそうです。Copilot や Power Platform の話を遠慮なくできるのも楽しくて、職場だとなかなかこうはいきません。"),
 P("10月3日には札幌の" + C("「なんでもCopilot」", "nandemo", 400400) + "にも行きました。会場は北海道大学です。登壇はなく、広島から話を聞きに行っただけですが、行ってよかったです。"),
 P("10月の" + A("RPACommunity", "rpacommunity-lt-power-automate-koza-ops") + "は、あーちゃんさんが運営の Mitz さんにつないでくださった回です。4年前、Power Automate を始めた頃に読んでいたのが、あーちゃんさんのブログでした。その方と同じイベントで話しているのだから、分からないものです。"),
 P("最後は12月26日の、ビリビリ☆Power Apps同好会の3周年でした。前の日の夜にぎっくり腰をやってしまい、当日は寝たまま PC に向かって話しています。お祝いの席なのに、横になったままですみませんでした。"),
 S.H2("師匠の表が、AI に効いた"),
 P("Power Automate for desktop を習い始めた頃、会社にいた師匠のような人に、フローを作る前に手順を全部 Excel に書けと言われました。クリック1つまで、1行ずつです。早く動かしたかったので、正直、面倒でした。"),
 P("今年、Copilot Studio の Computer use に画面操作を任せてみたら、ざっくり頼むと行ったり来たりします。そこで師匠の表と同じ細かさで手順を渡すと、すんなり答えを出しました。" + A("Happy Low-Code", "happy-lowcode-pad-vs-computer-use") + "で話したのは、この実験のことです。師匠、あの表は今も使えます。"),
 P("Copilot まわりでは、11月から AB-730 という認定試験の勉強会も始めました。こちらは年内に3回開いています。"),
 S.H2("1年間、ありがとうございました"),
 P("PA45 に来てくださった皆さん、登壇に呼んでくださった皆さん、社内で一緒に準備してくれたメンバー、会場や X で声をかけてくださった皆さん、今年はお世話になりました。"),
 P("腰に気をつけて、よいお年をお迎えください。"),
 S.related([
    ("PA45 の過去回と資料", "https://haru-powerplatform.github.io/pa45/sessions/"),
    ("地方にPowerを！PLUG の紹介", W + "/plug/"),
 ]).replace("シリーズと関連する記事", "関連する記事"),
 '\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 個人の活動をまとめた記録です。所属組織の見解ではありません。文章は AI と壁打ちしながら整えています。</p>',
]
post.finish("".join(B), TITLE, SLUG, 77, EXCERPT)
