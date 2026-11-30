# X投稿ローテーション在庫 — PA45の蓄積を切り口別に回す（2026-07 作成）

募集ばかりにならないように、実績・アンケート・動画・スライド・設計思想を順番に回すための在庫。
すべてリンク先ページに専用OGPを用意済みなので、貼るとアイキャッチ付きのカードが出る。
文字数はXの重み付き280が上限（日本語=2・半角=1・URL=23）。ハッシュタグは1個。投稿ボタンははる本人が押す。
ボード（`python scripts/build-x-board.py` → Documents\pa45-x-drafts.html）から数クリックで下書きにできる。

| # | 切り口 | リンク先 | OGP |
|---|---|---|---|
| 1 | 累計実績 | achievements/insights/ | insights-numbers.png |
| 2 | できるようになったこと | insights/can-do.html | insights-can-do.png |
| 3 | 苦手が消えた声 | insights/voices.html | insights-voices.png |
| 4 | 時間の設計 | insights/design.html | insights-design.png |
| 5 | アンケート全回公開 | achievements/survey.html | og-survey.png |
| 6 | 活動の記録 | achievements/ | og-achievements.png |
| 7 | 要望→第16回 Copilot | youtu.be（第16回） | YouTube |
| 8 | 要望→第18回 承認 | youtu.be（第18回） | YouTube |
| 9 | 「45分では足りない」→スライド常設 | slides/ | og-slides.png |
| 10 | 「JSONが無理」→第14回 | youtu.be（第14回） | YouTube |
| 11 | 録画{{VID}}本・合計{{HRS}}（全部無料） | videos/ | og-videos.png |
| 12 | 実行履歴の読み方（第11回） | youtu.be（第11回） | YouTube |
| 13 | スライド全{{N}}回 | slides/ | og-slides.png |
| 14 | 初参加ガイド | start-here/ | og-start-here.png |
| 15 | 参加者はこんな感じ | achievements/insights/ | insights-numbers.png |
| 16 | 次回募集 | sessions/ | og-sessions.png |
| 17 | 講座の設計思想 | method/ | og-method.png |
| 18 | 登壇・LT資料 | talks/ | og-talks.png |
| 19 | 参加者が多かった回 | achievements/insights/ | insights-numbers.png |
| 20 | いちばん難しかった回 | achievements/survey.html | og-survey.png |
| 21 | {{N}}回で扱ったアクション | achievements/insights/ | insights-numbers.png |
| 22 | 見るだけ参加が普通にいる | start-here/ | og-start-here.png |
| 23 | 上司にすすめられて来る人 | start-here/ | og-start-here.png |
| 24 | 教える側の人も来ている | method/ | og-method.png |
| 25 | 資格勉強の人が手を動かしに来る | videos/ | og-videos.png |
| 26 | 職場に持ち帰ってくれた人 | insights/voices.html | insights-voices.png |
| 27 | たとえ話で説明した回 | youtu.be（第5回） | YouTube |
| 28 | アクションの名前の付け方 | method/ | og-method.png |
| 29 | 詰め込んだ回は理解度が落ちた | insights/design.html | insights-design.png |
| 30 | 英語表記も書いている理由 | method/ | og-method.png |
| 31 | 毎週の準備の流れ | achievements/ | og-achievements.png |
| 32 | アンケートを取り続ける理由 | achievements/survey.html | og-survey.png |
| 33 | 全部無料・登録なし | slides/ | og-slides.png |
| 34 | どこで知って来たのか | sessions/ | og-sessions.png |
| 35 | {{N}}回の積み上げ方（3段階） | videos/ | og-videos.png |
| 36 | 第30回アンケート結果 | achievements/insights/vol-30.html | pa45-vol30-survey-ogp.png |

---

## 1. 累計実績
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45は{{N}}回まで続けられました。参加してくださった、のべ{{PT}}名の方のおかげです。ありがとうございます。

アンケート{{RT}}件では「内容が理解できた」{{UND}}%、「業務に役立ちそう」{{USE}}%でした。

https://haru-powerplatform.github.io/pa45/achievements/insights/
```

## 2. できるようになったこと
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

アンケートの「できるようになったこと」を{{N}}回分まとめました。

・アクションの意味が分かった 72.7%
・自分で使えるようになった 38.7%

自分で使えるところまで届いたのは、4割ほどです。

https://haru-powerplatform.github.io/pa45/achievements/insights/can-do.html
```

## 3. 苦手が消えた声
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【苦手だった人の声】

「JSONはよく分からないなぁっと勝手に苦手意識を持っていましたが」

PA45のアンケートに書いてくださった声です。JSON・式・実行履歴が苦手だった方のコメントを、{{RT}}件の中から並べました。

https://haru-powerplatform.github.io/pa45/achievements/insights/voices.html
```

## 4. 時間の設計
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【なぜ45分・木曜20:15か】

PA45の時間と曜日は、参加者のアンケートをもとに決めています。

希望の時間帯は、{{RT}}件中{{TIME}}%が20:15〜21:00でした。「前編・後編に分けても」という声もいただいていて、そちらも載せています。

https://haru-powerplatform.github.io/pa45/achievements/insights/design.html
```

## 5. アンケート全回公開
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45は毎回アンケートをお願いして、結果をそのままサイトに載せています。

理解度・役立ち度とコメントの原文です。「少し難しかった」という声も残しています。第1回から第{{N}}回まで、回ごとに見られます。

https://haru-powerplatform.github.io/pa45/achievements/survey.html
```

## 6. 活動の記録
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【活動の記録】

PA45のこれまでを、1ページに整理しました。

{{N}}回の開催、アンケート{{RT}}件、参加者の声、勉強会でお話しした資料などです。自分の振り返り用でもあるので、数字も声もそのまま置いています。

https://haru-powerplatform.github.io/pa45/achievements/
```

## 7. 要望→第16回 Copilot
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【第16回・Copilotで直す】

第12回のアンケートで「Copilotで作ると何が違うのか知りたい」という声をいただきました。

第16回は、その声をもとに、フローをCopilotに読ませて直す流れを扱いました。録画はこちらです。

https://youtu.be/dVM-WF1A79g
```

## 8. 要望→第18回 承認
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【第18回・承認の催促】

第8回のアンケートで「承認や連続承認が難しくて、勉強したい」という声をいただきました。

第18回は、止まったままの承認をフローが催促して、上の人に回す回にしました。録画はこちらです。

https://youtu.be/cghp6TOJfw8
```

## 9. 「45分では足りない」→スライド常設
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

「45分に収まらないですね」「前編・後編でもいいかも」という声を、毎回のようにいただきます。

45分の枠は変えずに、解説スライドを全{{N}}回分置いています。当日追いつけなかったところを、あとから同じ手順でたどれます。

https://haru-powerplatform.github.io/pa45/slides/
```

## 10. 「JSONが無理」→第14回
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【第14回・JSONだけ】

「英語とJSONを見ると、無理！と拒否反応が出てしまい」

第11回のアンケートにいただいた声です。そこで第14回は、JSONの読み方だけに絞りました。録画を置いています。

https://youtu.be/9fkbQmOR6Fo
```

## 11. 録画アーカイブ{{VID}}本
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45の録画を{{VID}}本、合計{{VHRS}}ぶん公開しています。

承認・Forms・通知・JSON・Copilotなど、必要な回だけ見られます。登録もログインも要りません。

https://haru-powerplatform.github.io/pa45/videos/
```


## 13. スライド全{{N}}回
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【スライド全{{N}}回】

PA45で使った解説スライドを、全{{N}}回分公開しています。

登録もログインも要りません。録画と一緒に見ると、当日追いつけなかったところを埋めやすくなります。

https://haru-powerplatform.github.io/pa45/slides/
```

## 14. 初参加ガイド
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【初参加ガイド】

PA45に初めて参加する方向けに、用意するもの・当日の流れ・途中で迷ったときの戻り方をまとめました。

カメラとマイクはオフのままで参加できます。見るだけで参加している方もいます。

https://haru-powerplatform.github.io/pa45/start-here/
```

## 15. 参加者はこんな感じ
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【参加者のこと】

PA45の参加者は、1回あたり平均{{AVGI}}名、いちばん多かった回で{{MAX}}名でした。

Power Automateをまだ触ったことがない方が中心です。{{N}}回分の推移と、テーマごとの人数を載せています。

https://haru-powerplatform.github.io/pa45/achievements/insights/
```

## 16. 次回募集
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【今週木曜・参加募集】

今週木曜20:15から、PA45を開きます。45分、一緒に手を動かす回です。

初めての方も、見るだけの方も参加できます。過去{{N}}回の録画とスライドも置いています。

https://haru-powerplatform.github.io/pa45/sessions/
```
※開催前日〜当日に投稿する用。connpassのURLに差し替えてもいい。

## 17. 講座の設計思想
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【1回1テーマにしている理由】

PA45は、1回で1つのことだけを扱っています。詰め込まないほうが、終わったあとに手が動くと分かってきたためです。

なぜ45分か、なぜ1回1つか。考えていることを書きました。

https://haru-powerplatform.github.io/pa45/method/
```

## 18. 登壇・LT資料
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【登壇・LT資料】

PA45のほかに、勉強会でお話しさせていただいたときの資料を置いています。

なんでもCopilotや、広島のPower Platform勉強会でのLT資料です。よければ使ってください。

https://haru-powerplatform.github.io/pa45/talks/
```

## 19. 参加者が多かった回
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【参加者が多かった回】

参加者が多かったのは、第22回76名、第21回59名、第17回51名でした。

Excelの手作業を自動化する回と、最初の一歩を復習する回です。いま困っていることに近いテーマほど、参加が多いようです。

https://haru-powerplatform.github.io/pa45/achievements/insights/
```

## 20. いちばん難しかった回
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

{{N}}回のうち、理解度がいちばん低かったのは第12回の「式」で72.7%でした。

日数計算の回で「難しかったです（笑）」というコメントもいただきました。説明が足りなかった回も、数字をそのまま載せています。

https://haru-powerplatform.github.io/pa45/achievements/survey.html
```

## 21. {{N}}回で扱ったアクション
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45の{{N}}回で扱った内容です。

変数／条件分岐／Apply to each／Forms連携／SharePoint登録／承認／Teams通知／実行履歴／式／Try-Catch／JSON／スケジュール／Copilot／見える化／アダプティブカード／Officeスクリプト

https://haru-powerplatform.github.io/pa45/achievements/insights/
```

## 22. 見るだけ参加が普通にいる
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45には、見るだけで参加している方もいます。

会社PCの制限で操作できない、帰り道で音声だけ聞いている、私物PCにライセンスがない。そのまま見ていただいてかまいません。あとから録画とスライドで手を動かせます。

https://haru-powerplatform.github.io/pa45/start-here/
```

## 23. 上司にすすめられて来る人
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

「会社の上司に進められて、視聴させて頂きました。すごく苦手意識が強かったですが、少しずつ触れる勇気がでました」

自分から来た方ばかりではありません。すすめられて来た方にも、続けてもらえるように作っています。

https://haru-powerplatform.github.io/pa45/start-here/
```

## 24. 教える側の人も来ている
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45には、社内でPower Automateを教えている方も参加してくださっています。

「初心者に教えるときの参考になった」という声をいただいてから、分かりにくい場所の見せ方を前より意識するようになりました。

https://haru-powerplatform.github.io/pa45/method/
```

## 25. 資格勉強の人が手を動かしに来る
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

「PL-900の試験勉強中なのですが、PA45のハンズオンをしているとイメージが掴みやすい」

資格の勉強と手を動かすことを、組み合わせている方もいます。録画が{{VID}}本あるので、出てきた用語をその場で触って確かめられます。

https://haru-powerplatform.github.io/pa45/videos/
```

## 26. 職場に持ち帰ってくれた人
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

「職場で試したところ、送った中の一人が興味を持ってくださったので、PA45も紹介させていただきました」

アンケートにいただいたコメントです。職場で試して、周りの方にも広げてくださったと知り、ありがたく読みました。

https://haru-powerplatform.github.io/pa45/achievements/insights/voices.html
```

## 27. たとえ話で説明した回
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【たとえ話で覚える】

条件分岐を面接おじさん、繰り返しを大根の輪切りにたとえた回です。

用語だけでは伝わりにくいところを、絵で見てもらうようにしています。よければ見てください。

https://youtu.be/cltHw91fYm4
```

## 28. アクションの名前の付け方
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【アクションの名前の付け方】

PA45では、アクション名を「既定名 - 一言説明」の形に書き換えています。既定名は残します。

半年後に見返したときに、何をしているアクションか読み取れるようにするためです。

https://haru-powerplatform.github.io/pa45/method/
```

## 29. 詰め込んだ回は理解度が落ちた
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【詰め込んだ回は理解度が下がった】

{{N}}回続けて分かったのは、詰め込んだ回ほど理解度が下がることでした。

式を扱った第12回は72.7%。1つに絞った回は9割を超えています。それからは、45分で1つだけ扱うようにしています。

https://haru-powerplatform.github.io/pa45/achievements/insights/design.html
```

## 30. 英語表記も書いている理由
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【英語表記も書いている理由】

スライドでは、アクション名に英語表記も書いています。

「耳を慣らすトレーニングになる」という声をいただき、続けています。日本語と英語の情報で名前が違うときも、探しやすくなります。

https://haru-powerplatform.github.io/pa45/method/
```

## 31. 毎週の準備の流れ
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45は毎週、スライドを作る、実機で通す、当日進める、アンケートを集計する、録画を出す、の流れで準備しています。

{{N}}回続ける中で、アンケートの声をもとに、毎回少しずつやり方を直しています。

https://haru-powerplatform.github.io/pa45/achievements/
```

## 32. アンケートを取り続ける理由
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【アンケートを取り続けている理由】

PA45は{{N}}回すべてでアンケートをお願いしていて、{{RT}}件の回答をいただきました。

理解度が下がった回は、次の回の作りを変えています。次の回を直す材料として、取り続けています。

https://haru-powerplatform.github.io/pa45/achievements/survey.html
```

## 33. 全部無料・登録なし
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

【参加無料・登録なし】

PA45は参加無料で、スライドと録画も登録なしで見られます。

会社のPCでは新しいサービスに登録しにくい、という方もいるためです。リンクを開けばそのまま読めます。

https://haru-powerplatform.github.io/pa45/slides/
```

## 34. どこで知って来たのか
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45を知ったきっかけは、Xとconnpass、ほかのコミュニティが多いです。

「一歩をフミダセTVで知りました」「なんでもCopilot大阪で知りました」という方も来てくださっています。紹介してくださった皆さんに感謝です。

https://haru-powerplatform.github.io/pa45/sessions/
```

## 35. {{N}}回の積み上げ方
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

PA45の{{N}}回は、3つの段階で進めてきました。

第1〜5回は変数・条件・繰り返し。第6〜10回はForms・SharePoint・承認・Teams。第11回以降は、実行履歴や式など、声が多かったところです。

録画はどの回からでも見られます。

https://haru-powerplatform.github.io/pa45/videos/
```

## 36. 最新回のアンケート結果
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

第36回のアンケート結果です。8名に回答いただきました。ありがとうございます。

理解できた94%、役立ちそう94%。ちょうど行いたいフローだった、中級編もそろそろほしい、という声もいただきました。

https://haru-powerplatform.github.io/pa45/achievements/insights/vol-36.html
```
※開催直後に出す用。回ごとの単発なので、次の回が終わったら差し替えていく。

## 37. 最新回の録画
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

第27回の録画を公開しました。Copilotに聞いても的外れな答えが返るのは、質問の文章ではなく渡している材料かもしれません。

スクショ・実行履歴・ZIPの中身。5つの渡し方を実際のフローで試しています。

https://youtu.be/h3L75SsbRXE
```
※録画を上げた直後に出す用。36と同じく、次の回が終わったら差し替える。36と同じ日には出さない。

## 38. 第25回の録画（単発）
```
【#PowerAutomate 45分ハンズオン講座＝PA45】

第25回の録画を公開しました。メールの添付を開かずに、今月のフォルダへ名前を変えて自動保存する回です。

トリガーの「添付ファイルを含める」は既定オフ。ここを見落とすと0KBの空ファイルが保存されます。

https://youtu.be/oO1aHXgcjc8
```
※アーカイブの歯抜けを埋めた回ぶん。出したらこの枠は消してよい。

---

### 回し方のメモ
- 週2本くらい。35本あるので、同じネタが回ってくるのは約4ヶ月後。
- **同じ系統を続けない**。系統は6つ：
  データ（1・2・4・15・19・20・21・29）／声（3・26）／
  記録の公開（5・6・32・33）／動画・スライド（9・11・12・13・35）／
  入口（14・16・22・23・34）／設計と裏側（7・8・10・17・18・24・25・27・28・30・31）
- 例：データ → 動画 → 声 → 入口 → 設計 → 記録 の順で回すと重ならない。
- 開催週は 16（募集）を必ず入れて、それ以外の日に在庫を消化する。
- 新しい回が終わったら `python scripts/build-insights.py` → `python scripts/make-insight-ogp.py` を回す。
  数字が変わるので、1・2・4・15の本文の数値も更新する。
- 回別アンケート（36）は `python scripts/parse-survey.py` → `python scripts/build-insights.py` →
  `python scripts/build-vol-survey-pages.py N`（`achievements/insights/vol-NN.html` が自動生成される。手コピーはもう不要）→
  `python scripts/make-vol-survey-ogp.py N`（見出し・引用は同スクリプトの `VOL_TEXT` に足す。**引用は必ずアンケートの実物から**）。
  OGPが在れば survey ページの og:image は自動でその回の絵に差し替わる。
- OGPカードが古いまま出るときは https://cards-dev.twitter.com/validator でキャッシュを更新。
