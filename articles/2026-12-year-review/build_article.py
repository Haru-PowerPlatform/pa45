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
 P("2026年も今日で終わりです。オンラインの勉強会を始め、社内でミートアップを開き、いろいろなイベントで話をさせてもらいました。振り返っていちばん嬉しいのは、活動を通じて知り合えた人がずいぶん増えたことです。忘れないうちに、今年のことを書き残しておきます。"),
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
 S.H2("ひとりで45分話すことになるかもしれなかった、PA45 の第1回"),
 P("PA45 を始めたきっかけは、社内で「一人ではなかなかフローを作れない」という相談が増えたことでした。エラーが続くと気持ちが折れる、という話には、自分にも覚えがあります。資料は長いし、専門用語も多い。もっと短い時間で気軽に触れる場があればと思い、X で呼びかけました。"),
 P(A("3月5日の第1回", "powerautomate45001") + "は、Teams に入ったら自分ひとりで、そのまま45分間独り言を続けることになるのではないかと心配していました。そうならずに済んで、まずはほっとしたのを覚えています。それから木曜の夜に回を重ねて、開催は30回を超え、参加者はのべ1,500名を上回りました。仕事を終えて疲れている時間に来てくださった皆さんには、感謝しかありません。"),
 P("続ける励みになっているのが、毎回のアンケートです。大根の輪切りや「条件おじさん」のたとえ話をした第5回には、「だいこんに面接おじさん、とっても楽しかったです！」という感想が届きました。職場でフローを試したら興味を持ってくれた人がいて、PA45 を紹介したという報告もありました。こういう知らせは、本当にありがたいものです。"),
 P("うまく進まない日もありました。途中でついていけなくなった、エラーで止まってしまった、という回答も、毎回のように届きます。45分のライブだけでは、どうしても置いていってしまう方が出ます。せめて後から自分のペースでやり直せるように、スライドと録画を残すことにしました。"),
 S.H2("画面が切り替わっただけで、歓声が上がった"),
 P("社内にも、一人でこつこつと業務改善を進めている人がいます。同じ会社にいるのにお互いを知らないのは、もったいない。そう思って、2月に有志のメンバーと" + A("初めてのミートアップ", "powerplatform-meetup") + "を開きました。全社への告知はせず、運営メンバーが知り合いに声をかけ、その人がまた別の人に転送してくれて、輪が広がっていきました。人が集まったのは、メンバーの人柄と、それまでに築いてきた信頼のおかげです。"),
 P("当日は、Power Apps でアプリを作る体験会を開きました。ボタンを押して画面が切り替わった瞬間、「おぉー！すごい！」「自分で作ったのが動いた！」と声が上がります。自分にとっては見慣れて何とも思わなくなっていた動きに、目の前でこんなに喜んでもらえる。想像していた以上に嬉しく、オンラインではここまで伝わらなかっただろうと感じました。"),
 P("6月の" + A("2回目", "powerplatform-meetup-2") + "は、準備の途中で予定が変わりました。題材にするつもりだった Copilot のプレビュー機能が、開催前の更新で使えなくなり、Power Automate のテンプレートを使う内容に差し替えました。それ以来、プレビュー機能を題材にするときは、代わりの案も用意しています。"),
 S.H2("登壇した11のイベントと、札幌"),
 P("今年は、ゲスト出演を含めて11件のイベントで話す機会をいただきました。日付の順に並べます。"),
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
 P("3月の広島では、自分がコミュニティに入ったきっかけを話しました。会社で一人で Power Platform に取り組んでいて、孤独だった頃のことです。X で見かけた広島のコミュニティの投稿に「いいね」を一つ押したところから、仲間ができ、PLUG の運営や PA45 につながりました。その PLUG では、3月、5月、8月の3回、運営メンバーとしてイベントに携わっています。"),
 P("「一歩をフミダセTV」に声をかけていただいたときは、自分が出ていいのだろうかと迷いました。それでも、準備ができるのを待っていたらいつまでも手が挙がらないので、その場で「お願いします」と返事をしています。"),
 P("6月の" + A("大阪", "nandemo-copilot-osaka-lt") + "では、初めて会う方が、こちらの発信を見ていると声をかけてくださいました。「役立ってます」と直接言ってもらえたことが、この日いちばん嬉しかったことです。職場では、Copilot や Power Platform の話を同じ熱量でできる相手はそう多くありません。好きなものの話を遠慮なくできる時間は、とても楽しいものでした。"),
 P("10月3日には、北海道大学で開かれた" + C("「なんでもCopilot in 札幌」", "nandemo", 400400) + "に、広島から参加者として足を運びました。大阪で、コミュニティは学ぶ場所であると同時に、気力が戻ってくる場所でもあると感じました。会いに行く意味があると思えたので、北海道にも出かけています。"),
 P("同じ10月の" + A("RPACommunity", "rpacommunity-lt-power-automate-koza-ops") + "は、特別な回でした。4年前、ブログを読んで Power Automate を学ばせてもらった方が運営の方へつないでくださり、その方と同じイベントで話せました。学び始めた頃を思うと、とても光栄なことです。"),
 P("そして年内最後の登壇は、12月26日のビリビリ☆Power Apps同好会でした。前日の夜にぎっくり腰になり、寝ながら PC に向かって話しています。オンラインの開催で助かりました。"),
 S.H2("昔の遠回りが、AI の時代に役立った"),
 P("Power Automate が中心だった発信に、今年は Copilot が加わりました。11月からは、認定試験 AB-730 の勉強会も開いています。"),
 P("新しいことを追いかける一方で、昔教わったことに助けられた場面もありました。Power Automate for desktop を学び始めた頃、師匠のような人から、手順をクリック一つまで Excel に書き出すように言われました。早くフローを作りたかった当時の自分には、面倒な遠回りに見えたものです。ところが、10月の" + A("Happy Low-Code", "happy-lowcode-pad-vs-computer-use") + "に向けて AI に画面操作を任せてみると、同じくらい細かい手順を渡したときに、遠回りせず答えにたどり着きました。あの面倒だった表が、今になって役に立っています。"),
 S.H2("1年間、ありがとうございました"),
 P("こうして並べてみると、どれも、来てくださる方や声をかけてくださる方がいたから続けられたことばかりです。木曜の夜に集まってくださった皆さん、登壇の場を用意してくださった運営の皆さん、社内で一緒に準備をしてくれたメンバー、そして会場や X で声をかけてくださった方々。本当にありがとうございました。"),
 P("どうぞ、よいお年をお迎えください。"),
 S.related([
    ("PA45 の過去回と資料", "https://haru-powerplatform.github.io/pa45/sessions/"),
    ("地方にPowerを！PLUG の紹介", W + "/plug/"),
 ]).replace("シリーズと関連する記事", "関連する記事"),
 '\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 個人の活動をまとめた記録です。所属組織の見解ではありません。文章は AI と壁打ちしながら整えています。</p>',
]
post.finish("".join(B), TITLE, SLUG, 77, EXCERPT)
