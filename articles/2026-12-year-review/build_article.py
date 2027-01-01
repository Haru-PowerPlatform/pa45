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
           "第1回の心配ごとから、寝ながら話した年末の登壇まで、2026年の出来事を書き残します。")
eye = HERE / "assets" / "eyecatch.png"
if not eye.exists():
    render(77, "活動の記録", "2026年の活動まとめ", "<b>つながり</b>が増えた1年", "PA45・社内ミートアップ・登壇・Copilot", eye)
post = S.Post(HERE, "year-review-2026", {"eyecatch": eye})
P = lambda t: f"\n\n<p>{t}</p>"
A = lambda t, slug: f'<a href="{W}/{slug}/">{t}</a>'

C = lambda t, g, n: f'<a href="https://{g}.connpass.com/event/{n}/">{t}</a>'

B = [
 P("あけましておめでとうございます。<br>2026年の活動を、記録としてまとめておきます。社内の話も出てくるんですが、細かい数字とかは少しぼかして書いています。"),
 P("PA45 を始めたのが2026年の3月なので、実はまだ1年経ってないんですよね。その間に、知り合いがすごく増えました。2026年にいちばん変わったのはここかなと思います。"),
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
 S.H2("PA45：独り言を45分続けずに済みました"),
 P("もともとは、社内で「一人じゃなかなかフローを作れない」という声をよく聞くようになったのがきっかけです。社内で始めても良かったんですが、自分なりのチャレンジということで、X で呼びかけて一般の方を対象にしてみました。"),
 P(A("第1回", "powerautomate45001") + "の前に考えていたのは、「Teams に入る → 自分ひとり → 独り言を45分続ける」という地獄のパターンです。これは避けられました。来てくださった方、本当にありがとうございました。"),
 P("それが今では30回を超えて、のべ1,500名以上の方に参加いただいています。木曜の夜、仕事終わりにですよ。ありがたいです。"),
 P("アンケートの感想は、続ける原動力になっています。大根の輪切りと「条件おじさん」でたとえた第5回は、<br>「だいこんに面接おじさん、とっても楽しかったです！」<br>という感想をいただきました。伝わってよかったです。笑"),
 P("一方で、「途中でついていけなくなった」という声も毎回あります。45分だけだと、どうしても置いていってしまう方がいるんですよね。なので、スライドと録画は毎回残すようにしています。"),
 S.H2("社内ミートアップ：画面が開いただけで「おぉー！」"),
 P("2月に、" + A("社内で初めてのミートアップ", "powerplatform-meetup") + "をやりました。全社アナウンスはゼロ。運営メンバーが知り合いに声をかけて、その人がまた転送してくれて、という人づての広がり方です。「知り合いが勧めてくれたから、ちょっと行ってみるわ」が強いんだなと実感しました。"),
 P("Power Apps の体験会では、入力フォームが開いただけの瞬間に<br>「おぉー！すごい！」<br>「自分で作ったのが動いた！」<br>と喜んでくれた人が何人もいて。自分にとってはもう何とも思わない動きだったんですけど、目の前で喜んでもらえると、想像以上に嬉しかったです。オンラインだと、ここまでは伝わらなかったと思います。"),
 P("6月の" + A("2回目", "powerplatform-meetup-2") + "は、使う予定だった Copilot のプレビュー機能が、開催前のアップデートで使えなくなりました。Power Automate のテンプレートを使う内容に切り替えて、なんとか開催できました。プレビュー機能を題材にするときは、差し替え案も用意しておいた方がいいですね。"),
 P("一人では、どちらも絶対にできなかったです。一緒にやりましょうと言ってくれたメンバーに、何度も助けられました。"),
 S.H2("登壇：11のイベントで話しました"),
 P("ゲスト出演も入れると、2026年は11件でした。並べてみると、自分でもちょっとびっくりします。"),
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
 P("3月の広島では、「いいね」の話をしました。会社で一人で Power Platform をやっていて、正直孤独だった頃に、X でたまたま広島のコミュニティの投稿を見つけて、「いいね」を1つ押したんです。そこから仲間ができて、PLUG の運営や PA45 につながっています。PLUG は2026年、3月、5月、8月と3回イベントを開きました。"),
 P("「一歩をフミダセTV」は、正直「自分が出ていいのかな」とちょっと思いました。でも考えていても何も始まらないので、お声がけいただいた瞬間に「お願いします」と言いました。話したのは、Power Automate との出会いです。RPA って産業用ロボットの講座だと思ってたんですよね。メールをちゃんと読まずに申し込んだら、全然違うものでした。笑"),
 P(A("6月の大阪", "nandemo-copilot-osaka-lt") + "では、初めて会う方が自分のことを知ってくれていて、「役立ってます」と声をかけてくれました。これはうれしかったです。Copilot や Power Platform の話を遠慮なくできる相手って、職場だとそう多くないんですよね。"),
 P("10月には、札幌の" + C("「なんでもCopilot」", "nandemo", 400400) + "にも行ってきました。会場は北海道大学です。こちらは登壇ではなく、参加者として広島から行っています。"),
 P("10月の" + A("RPACommunity", "rpacommunity-lt-power-automate-koza-ops") + "は、あーちゃんさんが運営の Mitz さんにつないでくださったのがきっかけでした。あーちゃんさんのブログを読んで Power Automate に取り組み始めたのが、4年前。同じイベントに登壇できるなんて、こちらこそ光栄でした。"),
 P("年内最後は、12月26日のビリビリ☆Power Apps同好会さんの3周年でした。これが、前日の夜にぎっくり腰をやらかしまして。寝ながら PC に向かって話しました。オンラインで助かりました。笑"),
 S.H2("Copilot と、師匠の表"),
 P("2026年は Copilot の話をすることも増えました。11月からは、AB-730 という認定試験の勉強会も始めています。"),
 P("その中で思い出したのが、PAD を学び始めたときに、会社の師匠のような人に言われたことです。フローを作る前に、手順を1つずつ Excel に書く。クリック1つまで。早くフローを作って動かしたかったので、正直、面倒でした。"),
 P("でも去年、Copilot Studio の Computer use に画面操作を任せてみたら、ざっくり頼むと行ったり来たりするのに、師匠の表と同じくらい細かい手順を渡すと、遠回りせずに答えたんですよね。この話は" + A("Happy Low-Code", "happy-lowcode-pad-vs-computer-use") + "でさせてもらいました。PAD をやってきてよかったです。"),
 S.H2("おわりに"),
 P("PA45 に参加してくださった方、登壇に呼んでくださった方、社内で一緒に動いてくれたメンバー、会場や X で声をかけてくださった方、本当にありがとうございました。"),
 P("今年もよろしくお願いします！"),
 S.related([
    ("PA45 の過去回と資料", "https://haru-powerplatform.github.io/pa45/sessions/"),
    ("地方にPowerを！PLUG の紹介", W + "/plug/"),
 ]).replace("シリーズと関連する記事", "関連する記事"),
 '\n\n<p style="font-size:13px;color:#888;line-height:1.9;">※ 個人の活動をまとめた記録です。所属組織の見解ではありません。文章は AI と壁打ちしながら整えています。</p>',
]
post.finish("".join(B), TITLE, SLUG, 77, EXCERPT)
