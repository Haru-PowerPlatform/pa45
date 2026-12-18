# PA45 ― Power Automate 45分ハンズオン / 45-minute Power Automate hands-on

**[English version](#english-version)** ｜ [日本語](#目次)

> **PA45** is a free, weekly, 45-minute online hands-on workshop where business users with no IT background build one Power Automate cloud flow from start to finish. Slides, step-by-step guides (in Japanese and English), importable flow solutions (ZIP), recordings and survey results for every session are published openly in this repository and on the website. **[Read the full README in English ↓](#english-version)**

Power Automate を初めて触る人が、45分で1本のフローを作り終えるオンライン講座です。\
週1回、無料で開催しています。

講座で使ったスライド、完成したフローのZIP、録画、アンケートの集計は、このリポジトリと公開サイトですべて無料で公開しています。\
参加していない人でも、同じ手順をあとから再現できる形で残しています。

[![第36回で作ったフローを動かした画面。Excelの表の行を読み取り、1行ずつSharePointのリストに登録している](slides/vol-36/assets/real-run.png)](https://haru-powerplatform.github.io/pa45/slides/vol-36/handson.html)

第36回で作ったフローです。Excel の表を1行ずつ読み取り、SharePoint のリストに登録します。画像を押すと、この回の手順書が開きます。

| やりたいこと | 開くページ |
|---|---|
| 手順を見ながら自分で作る | [全回のスライド・資料の目次](https://haru-powerplatform.github.io/pa45/slides/links.html) |
| 完成したフローをもらって動かす | [フローのダウンロードページ](https://haru-powerplatform.github.io/pa45/flows/)（取り込み方も同じページにあります） |
| 録画で見る | [動画アーカイブ](https://haru-powerplatform.github.io/pa45/videos/) |
| 次回の講座に参加する | [connpass](https://powerautomate-create.connpass.com/) |

公開サイトの名前は[専門家じゃない私たちの自動化](https://haru-powerplatform.github.io/pa45/)です。\
PA45 は、そのサイトで毎週開いている講座の名前です。

運営：Haru（X [@isamu_Automate](https://x.com/isamu_Automate)／ブログ [automate136.com](https://www.automate136.com/)）

## 目次

- [数字で見る PA45](#数字で見る-pa45)
- [公開している教材](#公開している教材)
- [全回の一覧](#全回の一覧)
- [講座以外のコミュニティ活動](#講座以外のコミュニティ活動)
- [フローZIPの使い方](#フローzipの使い方)
- [利用条件（ライセンス）](#利用条件ライセンス)
- [リポジトリの構成](#リポジトリの構成)
- [English version](#english-version)

## 数字で見る PA45

第1回（2026/03/06）〜第36回（2026/11/19）の集計です。

| 項目 | 値 |
|---|---|
| 開催回数 | 36回 |
| 延べ参加者 | 1,745名 |
| 1回あたりの参加者 | 平均 48.5名／最多 76名 |
| 参加者の推移 | 第1〜5回の平均 31.0名 → 直近5回の平均 63.0名 |
| アンケート回答 | 449件 |
| 理解度スコア（全回平均） | 88.4% |
| 役立ち度スコア（全回平均） | 92.2% |
| 録画を公開した回 | 30回 |
| 公開しているフローZIP | 31本 |
| 技術Tipsスライド | 188本 |

- 参加者数は connpass の参加者数、スコアは各回のアンケートから集計しています（`data/insights.json`）。
- 理解度スコア＝5択（とても理解できた100／理解できた75／普通50／少し難しかった25／難しかった0）の回答数による加重平均。
- 役立ち度スコア＝3択（役立ちそう100／少し役立ちそう50／まだイメージがついていない0）の加重平均。
- 回ごとの内訳と自由記述は [アンケート結果](https://haru-powerplatform.github.io/pa45/achievements/insights/) にあります。

## 公開している教材

| 教材 | 中身 | 場所 |
|---|---|---|
| 講座スライド | 各回のHTMLスライド。ブラウザで開けば、そのまま手順を追える | [全回の目次](https://haru-powerplatform.github.io/pa45/slides/links.html)／[`slides/`](slides/) |
| フローのZIP | 講座で作ったフローの完成品。自分の環境にインポートして動きを確認できる | [ダウンロードページ](https://haru-powerplatform.github.io/pa45/flows/)／[`flows/`](flows/) |
| 録画 | 講座当日の録画（YouTube） | [動画アーカイブ](https://haru-powerplatform.github.io/pa45/videos/) |
| アンケート結果 | 回ごとの理解度・役立ち度・自由記述 | [アンケート結果](https://haru-powerplatform.github.io/pa45/achievements/insights/) |
| 技術Tipsスライド | Power Automate／Copilot Studio の小技を1テーマ1枚にまとめたスライド | [スライド一覧](https://haru-powerplatform.github.io/pa45/slides/) |
| 初参加ガイド | 参加前に用意するもの、当日の流れ | [初めての方へ](https://haru-powerplatform.github.io/pa45/start-here/) |
| 講座の設計 | 45分に収める理由、1回1テーマに絞る理由 | [PA45 Method](https://haru-powerplatform.github.io/pa45/method/) |
| 登壇資料 | 外部のコミュニティイベントで話したときのスライド | [登壇・LT資料](https://haru-powerplatform.github.io/pa45/talks/) |

## 全回の一覧

| 回 | 開催日 | テーマ | 参加 | スライド・資料 | フロー | 録画 | アンケート | レポート |
|---:|---|---|---:|:---:|:---:|:---:|:---:|:---:|
| 36 | 2026/11/19 | 届いたExcelを打ち直さなくていい。ボタン1つでリストへ | 52名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-36/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-36/PA45-Vol36-ExcelImport.zip) | ― | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-36.html) | ― |
| 35 | 2026/11/12 | 「資料どこ？」と探さなくていい。会議の前にTeamsに届く | 68名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-35/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-35/PA45-Vol35-MeetingNotice.zip) | ― | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-35.html) | ― |
| 34 | 2026/11/05 | リストのステータスが変わったときだけTeamsに通知 | 57名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-34/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-34/PA45-Vol34-StatusNotify.zip) | ― | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-34.html) | ― |
| 33 | 2026/10/29 | 内部名で困らない。内部名はフローが自動で調べる | 71名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-33/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-33/PA45-Vol33-InternalNames.zip) | [見る](https://www.youtube.com/watch?v=eahDKL1qc98) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-33.html) | ― |
| 32 | 2026/10/22 | 置くだけで月別フォルダに片付くファイル整理 | 67名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-32/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-32/PA45-Vol32-FileSort.zip) | [見る](https://www.youtube.com/watch?v=JvyOqWzQt-U) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-32.html) | ― |
| 31 | 2026/10/15 | ファイルを選んで1クリックでPDFにして送る | 56名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-31/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-31/PA45-Vol31-PdfSend.zip) | [見る](https://www.youtube.com/watch?v=-BgrN1pSsyo) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-31.html) | ― |
| 30 | 2026/10/08 | Teamsの頼まれごとを1クリックでTo Doに入れる | 76名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-30/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-30/PA45-Vol30-TeamsToDo.zip) | [見る](https://www.youtube.com/watch?v=wSEYs5TMeZY) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-30.html) | ― |
| 29 | 2026/10/01 | 動的コンテンツに出てこない値も、Copilotと一緒に式で取り出せるようになる | 72名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-29/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-29/PA45-Vol29-ExpressionPick.zip) | [見る](https://www.youtube.com/watch?v=a7dNYZq8K7k) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-29.html) | ― |
| 28 | 2026/09/17 | Copilotと通知カード1枚でまとめて完了にする | 61名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-28/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-28/PA45-Vol28-CardBulk.zip) | [見る](https://www.youtube.com/watch?v=aW_MSf5uvfg) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-28.html) | ― |
| 27 | 2026/09/10 | いま動いているフローをCopilotに相談する5つの渡し方 | 52名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-27/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-27/PA45-Vol27-Demo.zip) | [見る](https://www.youtube.com/watch?v=h3L75SsbRXE) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-27.html) | ― |
| 26 | 2026/09/03 | 毎日のカードで報連相をワンタップ | 52名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-26/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-26/PA45-Vol26-HourenCard.zip) | [見る](https://www.youtube.com/watch?v=VVGw6AUsAbk) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-26.html) | ― |
| 25 | 2026/08/27 | メールの添付を自動でSharePointへ保存 | 51名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-25/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-25/PA45-Vol25-MailAttachment.zip) | [見る](https://www.youtube.com/watch?v=oO1aHXgcjc8) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-25.html) | ― |
| 24 | 2026/08/22 | スタンプ👍を押すだけで出欠集計 | 71名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-24/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-24/PA45-Vol24-StampAttendance.zip) | [見る](https://www.youtube.com/watch?v=5j4O_vkfa6c) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-24.html) | ― |
| 23 | 2026/08/15 | Excelの「答え」でフローが分かれる | 74名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-23/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-23/PA45-Vol23-ExcelBranch.zip) | [見る](https://www.youtube.com/watch?v=UrbfQc6Iqps) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-23.html) | ― |
| 22 | 2026/08/06 | コードを書かずにExcel作業を自動化 | 76名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-22/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-22/PA45-Vol22-RunScript.zip) | [見る](https://www.youtube.com/watch?v=kNwyUHMtFt4) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-22.html) | ― |
| 21 | 2026/07/30 | 原点回帰の復習回 | 59名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-21/) | ― | [見る](https://www.youtube.com/watch?v=24c58380CYg) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-21.html) | ― |
| 20 | 2026/07/23 | アダプティブカードの作り方 | 48名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-20/) | ― | [見る](https://www.youtube.com/watch?v=wOegDNZSeHU) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-20.html) | [記事](https://www.automate136.com/pa45-vol20-adaptive-card/) |
| 19 | 2026/07/16 | 自動化の成果を "見える化" | 48名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-19/) | ― | [見る](https://youtu.be/OT2v3aWweT0) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-19.html) | [記事](https://www.automate136.com/pa45-vol19-powerbi-dashboard/) |
| 18 | 2026/07/09 | 承認エスカレーション | 49名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-18/) | ― | [見る](https://youtu.be/cghp6TOJfw8) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-18.html) | [記事](https://www.automate136.com/pa45-vol18-approval-escalation/) |
| 17 | 2026/07/02 | 期限の見張り番 | 51名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-17/) | ― | [見る](https://youtu.be/jwOECxCtUPE) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-17.html) | [記事](https://www.automate136.com/pa45-vol17-deadline-reminder/) |
| 16 | 2026/06/25 | Copilotと作るPower Automate | 48名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-16/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-16/PA45-Vol16-CopilotFormsMail.zip) | [見る](https://youtu.be/dVM-WF1A79g) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-16.html) | [記事](https://www.automate136.com/pa45-vol16-copilot/) |
| 15 | 2026/06/18 | 共有フォルダ監視 → 自動メール通知 | 35名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-15/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-15/PA45-Vol15-FolderWatchMail.zip) | [見る](https://youtu.be/yvzeXB73LFU) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-15.html) | [記事](https://www.automate136.com/pa45-vol15-folder-watch/) |
| 14 | 2026/06/11 | JSONの読み方 | 48名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-14/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-14/PA45-Vol14-JsonReading.zip) | [見る](https://youtu.be/9fkbQmOR6Fo) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-14.html) | [記事](https://www.automate136.com/pa45-vol14-json/) |
| 13 | 2026/06/04 | Try-Catch でフロー運用を安心化 | 28名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-13/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-13/PA45-Vol13-TryCatch.zip) | [見る](https://youtu.be/2XjY3GWomMA) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-13.html) | [記事](https://www.automate136.com/pa45-vol13-try-catch/) |
| 12 | 2026/05/28 | 「式」アレルギー、今日で卒業 | 27名 | [開く](https://haru-powerplatform.github.io/pa45/slides/vol-12/) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-12/PA45-Vol12-Expression.zip) | [見る](https://youtu.be/QkrYCpP5hCc) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-12.html) | [記事](https://www.automate136.com/pa45-vol12-expressions/) |
| 11 | 2026/05/21 | 失敗しないフロー設計 | 26名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-11/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-11/PA45-Vol11-RunHistory.zip) | [見る](https://youtu.be/0Wvv6Bf3n18) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-11.html) | [記事](https://www.automate136.com/pa45-vol11-run-history-report/) |
| 10 | 2026/05/14 | 4つを1本につなぐ総復習 | 28名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-10/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-10/PA45-Vol10-BizReview.zip) | ― | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-10.html) | [記事](https://www.automate136.com/pa45-vol10-expense-review/) |
| 9 | 2026/05/07 | SharePointのファイル更新をTeamsに自動通知 | 35名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-09/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-09/PA45-Vol09-SharePointUpdate.zip) | [見る](https://youtu.be/MIA3jPT_4YU) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-09.html) | [記事](https://www.automate136.com/pa45-vol9-sharepoint-teams-report/) |
| 8 | 2026/04/30 | 申請承認フロー（Approvals） | 41名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-08/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-08/PA45-Vol08-ApprovalFlow.zip) | [見る](https://youtu.be/4QmDeRgGGLk) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-08.html) | [記事](https://www.automate136.com/pa45-vol8-approvals/) |
| 7 | 2026/04/23 | Formsの申請をSharePointに自動登録 | 26名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-07/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-07/PA45-Vol07-FormsSPTeams.zip) | [見る](https://youtu.be/JOOlaiBvYgQ) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-07.html) | [記事](https://www.automate136.com/pa45-vol7-forms-sharepoint-teams/) |
| 6 | 2026/04/17 | Forms × Compose × Teams | 37名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-06/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-06/PA45-Vol06-FormsMail.zip) | [見る](https://youtu.be/rvSX575fdbo) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-06.html) | [記事](https://www.automate136.com/pa45-vol6-forms-mail/) |
| 5 | 2026/04/09 | 基礎固めWeek | 38名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-05/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-05/PA45-Vol05-Review.zip) | [見る](https://youtu.be/cltHw91fYm4) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-05.html) | [記事](https://www.automate136.com/pa45-vol5-basics-week/) |
| 4 | 2026/04/02 | Apply to Each を使おう | 29名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-04/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-04/PA45-Vol04-ApplyToEach.zip) | [見る](https://youtu.be/RzHylaoTRrs) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-04.html) | [記事](https://www.automate136.com/pa45-vol4-apply-to-each/) |
| 3 | 2026/03/26 | 条件分岐を使おう | 30名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-03/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-03/PA45-Vol03-Condition.zip) | ― | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-03.html) | [記事](https://www.automate136.com/pa45-vol3-condition/) |
| 2 | 2026/03/12 | 変数を操作しよう | 32名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-02/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-02/PA45-Vol02-SetVariable.zip) | ― | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-02.html) | [記事](https://www.automate136.com/pa45-vol2-set-variable/) |
| 1 | 2026/03/06 | 変数の初期化 | 26名 | [資料](https://haru-powerplatform.github.io/pa45/slides/vol-01/links.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-01/PA45-Vol01-InitializeVariable.zip) | [見る](https://youtu.be/GEB2zGcmF88) | [結果](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-01.html) | [記事](https://www.automate136.com/pa45-vol1-initialize-variable/) |

「―」は、その回の公開物をまだこのリポジトリに置いていないことを表します。

## 講座以外のコミュニティ活動

PA45 の外で、Power Platform／Copilot のコミュニティに関わった記録です。

### 登壇・運営

| 日付 | 内容 | 役割 | 規模 | リンク |
|---|---|---|---|---|
| 2026/10/31 | 気ままに勉強会 #151 で登壇：SharePoint リストを Power Automate フローが動き出す操作盤にしよう | 登壇 | オンライン登壇・申込110名（connpass） | [connpass](https://kimamani.connpass.com/event/410972/) |
| 2026/10/26 | Happy Low-Code【ゲスト回】で登壇：AIが画面を操作する時代に、PADが活躍できる場所 | ゲスト登壇 | オンライン登壇・申込81名（connpass） | [connpass](https://happylowcode.connpass.com/event/406298/) ／ [スライド](https://haru-powerplatform.github.io/pa45/talks/2026-10-26-happy-lowcode/) ／ [レポート](https://www.automate136.com/happy-lowcode-pad-vs-computer-use/) |
| 2026/10/19 | RPACommunity「Power Automate スペシャル！ライトニングトーク会」でLT登壇：講座の運営をクラウドフローで自動化した話 | LT登壇 | LT 10分・申込132名（connpass） | [connpass](https://rpacommunity.connpass.com/event/407193/) ／ [レポート](https://www.automate136.com/rpacommunity-lt-power-automate-koza-ops/) |
| 2026/10/01 | CUGJ_MEETUP Vol.22（Copilot User Group Japan）でLT登壇：答えるエージェントから、仕事を進めるエージェントへ ── エージェントフローで広がる Copilot Studio の使い道 | LT登壇 | オンラインLT 10分・参加50名（connpass） | [connpass](https://cugj.connpass.com/event/407194/) ／ [スライド](https://haru-powerplatform.github.io/pa45/talks/2026-10-01-cugj-lt/) |
| 2026/09/24 | ビジュアルプログラミングIoTLT vol.24 でLT登壇：作らせる前に、使ってもらう ── 社内で非エンジニアにビジュアルプログラミングを教えた話 | 登壇 | オンラインLTイベント（YouTube配信） | [connpass](https://iotlt.connpass.com/event/400538/) ／ [レポート](https://www.automate136.com/iotlt-24-power-automate-node-red/) |
| 2026/09/19 | 第57回 Microsoft 365 勉強会（Japan Microsoft 365 Users Group）で登壇：エージェントに渡す前に ── Power Automate で終わる仕事の見つけ方 | 登壇者 | オンライン勉強会 414名申込（connpass）・セッション50分 | [connpass](https://jpo365ug.connpass.com/event/405603/) |
| 2026/08/29 | PLUG MeetUp Vol.3「対話からはじまる現場の変革」（広島・ハイブリッド）を運営 | 運営メンバー（PLUG 発起人） | 参加51名（現地14 / オンライン33 / 運営4） | [connpass](https://plug.connpass.com/event/401829/) |
| 2026/06/06 | なんでもCopilot 大阪（初の出張会・現地）で登壇：学びを、成果に変える ── Copilot と Power Platform で進める社内DX | 登壇 | 現地コミュニティイベント（大阪出張会） | [スライド](https://haru-powerplatform.github.io/pa45/talks/2026-osaka-copilot/slides.html) ／ [登壇資料](https://haru-powerplatform.github.io/pa45/talks/) |
| 2026/05/31 | PLUG MeetUp Vol.2（広島・ハイブリッド）を運営 | 運営メンバー（PLUG 発起人） | 参加75名（現地8 / オンライン60 / 運営7） | [connpass](https://plug.connpass.com/event/392237/) |
| 2026/05/13 | なんでもCopilot #80（第3回なんコパLT大会）で登壇：会議コストBotを生み出した話 | 登壇 | ― | [connpass](https://nandemo.connpass.com/event/390633/) ／ [スライド](https://github.com/Haru-PowerPlatform/pa45/raw/main/assets/pa45/LT001_Copilot_MeetingCostBot_20260428.pptx) ／ [登壇資料](https://haru-powerplatform.github.io/pa45/talks/) |
| 2026/03/19 | 「一歩踏み出せTV」第25話にゲスト出演 | ゲスト出演 | ― | [connpass](https://ippo.connpass.com/event/386774/) |
| 2026/03/14 | DX推進 Power Platform MeetUp文化祭 in Hiroshima（PLUG 広島初の現地開催）を主催 | 主催（運営メンバー）/ 開会あいさつ / LT登壇 | 参加83名（現地21 / 現地運営12 / オンライン48 / LT2） | [connpass](https://plug.connpass.com/event/381240/) ／ [レポート](https://www.automate136.com/powerplatform_fes_202603/) |

### Microsoft への製品フィードバック

| 日付 | 内容 | 役割 | 規模 | リンク |
|---|---|---|---|---|
| 2026/10/29 | Microsoft へ製品フィードバックを提出：Power Automate の実行履歴で、入力・出力の項目名をデザイナーと同じラベルにする改善要望 | 報告者 | Power Automate Ideas（公開・投票可） | [公開ページ](https://ideas.powerautomate.com/d365community/idea/fe3d5e56-58d3-f111-aad1-7c1e52b8b616) |
| 2026/10/29 | Microsoft へ製品フィードバック：Copilot Studio Evaluate で、範囲外の質問を正しく断っても 0%・失敗になる問題を既存アイデアに再現つきで追加 | 報告者 | Copilot Studio Ideas（公開・投票可） | [公開ページ](https://ideas.powervirtualagents.com/d365community/idea/98037dab-9da5-f111-85cd-6045bd856ac7) |
| 2026/09/02 | Microsoft へ製品フィードバックを提出：Copilot Studio Evaluate で「Error（採点不能）」と「Fail（0点）」が区別できない問題の改善要望 | 報告者 | Copilot Studio Ideas（公開・投票可） | [公開ページ](https://ideas.powervirtualagents.com/d365community/idea/81439407-99a6-f111-85cd-7c1e52b98ad4) |

### Power Platform Community での回答

Microsoft のコミュニティフォーラムで、Power Automate や Copilot Studio の質問に答えた記録です。

<details>
<summary>回答の一覧を開く（55件）</summary>

| 日付 | 質問の内容 | リンク |
|---|---|---|
| 2026/10/28 | テナントをまたいでソリューションをインポートすると接続エラーになる | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=84bd5ce1-bad1-f111-a05b-00224834c045) |
| 2026/10/27 | 埋め込んだ Copilot Studio エージェントの前に同意画面を出したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=ff4db8b2-82d1-f111-a059-3833c5e85f91) |
| 2026/10/27 | FlowRun テーブルで使われていないフローを見つけたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=23006b69-b2d1-f111-a05b-7c1e520ce0ef) |
| 2026/10/25 | マルチセッション VM をマシングループで使いたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=28e1f2cf-adcf-f111-a059-3833c5e8605a) |
| 2026/10/24 | 送信済みアイテムから最新のメールを取りたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=a95b21c7-cbce-f111-a05c-6045bdff2b76) |
| 2026/10/23 | キャンバスアプリへの閲覧権限をまとめて付けたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=5ceda7e7-3fce-f111-a05c-00224834c045) |
| 2026/10/21 | 去年のフォームとリスト用のフローを今年も使いたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=0eefaa21-98cc-f111-a05a-3833c5e86001) |
| 2026/10/21 | フローのエラー「dynamic conditions not met」 | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=4b22ebb9-ddcc-f111-a05c-6045bdff2b76) |
| 2026/10/21 | ギャラリーの変更を SharePoint リストに書き戻したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=4440323b-2ccd-f111-a05c-3833c5e859ac) |
| 2026/10/21 | モデル駆動型アプリのビューのフィルターで結果が空になる | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=60ec3e7f-16cd-f111-a05c-3833c5e8602a) |
| 2026/10/21 | Power Automate for desktop でフィルター後の最初の行を参照したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=37308124-89cc-f111-a05a-3833c5e86001) |
| 2026/10/21 | Power Apps で100を掛けると小数がずれる | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=69b0ab86-00cd-f111-a05a-3833c5e85ed9) |
| 2026/10/20 | AI Builder のプロンプト実行が CrossGeoFlagDisabled で失敗する | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=9be27d6d-a7ca-f111-a05c-7c1e520ce2de) |
| 2026/10/20 | 画面表示時にコレクションを作るときの注意 | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=4788ff99-71cc-f111-a05c-3833c5e86048) |
| 2026/10/20 | Power Apps で2,000件超の関連レコードを欠けずに読み込みたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=c610facb-8dcb-f111-a05a-3833c5e85c0e) |
| 2026/10/20 | コピーを送信の機能が動かない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=80a2de81-decb-f111-a05c-7c1e520ce2de) |
| 2026/10/18 | 承認を開始して待機するとメールが2件目以降に送られない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=5579ac53-60ca-f111-a05c-00224834c045) |
| 2026/10/18 | Teams チャネルに貼られた画像をフローで送りたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=e7fe1d16-63ca-f111-a05a-6045bdd73b92) |
| 2026/10/18 | Teams のトランスクリプトを自動で取得するフローが失敗する | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=49224dad-36ca-f111-a05c-3833c5e85fd8) |
| 2026/10/17 | Copilot クレジットがすぐ減ってしまう | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=f669bbb5-3cc9-f111-aaad-7c1e52017561) |
| 2026/10/17 | メール本文に特定の文字列があるか判定できない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=70e26622-a7c9-f111-aaaf-6045bdff2b76) |
| 2026/10/16 | Copilot Studio の1回の依頼で添付付きの下書きを20件以上作りたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=5dc5c1f4-f6c7-f111-aaaf-7c1e520ce2de) |
| 2026/10/16 | 自動返信メールでフローが動かないようにしたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=c441a7bd-9bc8-f111-aaaf-3833c5e86048) |
| 2026/10/14 | Copilot でフローを作ろうとして空の条件エラーから抜けられない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=9842efad-41c7-f111-aaad-3833c5e85f91) |
| 2026/10/14 | GitHub Copilot ハーネスで Teams ユーザーの会話を自動でリセットしたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=8eb720df-a8c7-f111-aaaf-6045bdff2b76) |
| 2026/10/14 | Copilot Studio を単独で従量課金にしてエージェントを公開したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=ca12d281-56c7-f111-aaad-00224834cd63) |
| 2026/10/14 | Customer Voice のフォームからフローで質問文が取れない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=4d749646-5ac7-f111-aaaf-7c1e520ce2de) |
| 2026/10/14 | 従量課金の環境ごとの上限と AI Builder・Copilot クレジットの扱い | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=6974ab07-42c7-f111-aaaf-3833c5e85fd8) |
| 2026/10/14 | 作成元 ID でトリガー条件を書きたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=05098d12-b2c7-f111-aaaf-6045bdff210b) |
| 2026/10/13 | Copilot Studio の評価が24時間で20回までに制限される | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=59592d7e-2bc3-f111-aaaf-6045bdff210b) |
| 2026/10/13 | オンプレミス SQL Server を Copilot Studio のナレッジに使うときのライセンス | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=929d1930-eac2-f111-aaad-3833c5e85f91) |
| 2026/10/13 | 共有メールボックスから送信すると Forbidden になる | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=de98eeb7-30c6-f111-aaaf-00224834c045) |
| 2026/10/12 | 作成アクションでサムネイル画像の HTML リンクが作れない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=99685483-82c3-f111-aaad-3833c5e8605a) |
| 2026/10/12 | flowlog テーブル（エラスティック）を照会できない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=2ae1ca81-fd86-f011-b4cb-7c1e527f8bbe) |
| 2026/10/12 | OneDrive の Excel でスケジュール実行した Office スクリプトが効かない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=e0a4a84e-b500-f111-8407-7ced8ddcc3f3) |
| 2026/10/12 | レビュー期限まで30日超のファイルをメールで知らせたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=75b785fa-67c2-f111-aaaf-3833c5e86001) |
| 2026/10/01 | 共有メールボックスのメールに移動しても切れないリンクを付けたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=55d405ce-1ebd-f111-aaaf-00224834a8dc) |
| 2026/09/29 | Copilot Studio の SharePoint ナレッジに新しい文書が出てこない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=c23261c0-bbbb-f111-aaaf-3833c5e85f5f) |
| 2026/09/29 | SharePoint ナレッジが所有者には返り訪問者には返らない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=e9a2ee05-57bb-f111-aaaf-3833c5e85f91) |
| 2026/09/28 | 退職者がオーナーのフローが動かなくなった | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=169e4e11-21bb-f111-aaaf-000d3a54b202) |
| 2026/09/26 | pac CLI でソリューション外のアプリ・フローを移行したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=ff112885-8bb8-f111-aaac-3833c5e85ffd) |
| 2026/09/25 | Copilot Studio のテストパネルの会話は課金されるか | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=dee58f7a-b1b8-f111-aaac-3833c5e8602a) |
| 2026/09/23 | pac CLI で環境内の PCF コントロールを一覧したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=aaa166a8-aeb6-f111-aaac-000d3a54bc5d) |
| 2026/09/19 | ファイル名の変更で拡張子がおかしくなる（substring とピリオド） | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=9c3e4e6a-12b3-f111-aaac-3833c5e85f91) |
| 2026/09/18 | PAD コンソールに Premium 環境のフローが出ない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=a001cb5b-dfb2-f111-aaac-00224834af37) |
| 2026/09/18 | PAD の無人実行で OneDrive の同期が進まず Excel が開けない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=daf866fc-69b2-f111-aaac-00224834cd63) |
| 2026/09/17 | PAD で Outlook のフォルダーの添付を OneDrive に保存したい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=2e890072-fbb1-f111-aaac-70a8a58b23c2) |
| 2026/09/15 | Excel の Delete a row が No row was found になる | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=9f6690d1-0fb0-f111-aaac-000d3a54bc5d) |
| 2026/09/13 | 式の上限 131,072 文字は何に掛かるのか（実機検証） | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=987bd374-0bae-f111-aaac-00224834aaff) |
| 2026/09/13 | PAD で並んだ矢印のうち正しい1つを安定してクリックしたい | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=92c41d9b-e7ae-f111-aaac-00224834acc6) |
| 2026/09/12 | Populate a Word Template で「doesn't contain template elements」 | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=e9ad2164-e7ad-f111-aaac-7ced8d1df5e7) |
| 2026/09/11 | SQL の server/database を環境変数で環境ごとに切り替えられるか | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=c4aabdcf-c4ad-f111-aaac-7c1e520ce2de) |
| 2026/09/10 | フローをコピーできない（環境変数定義の読み取り権限） | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=ce8d1f71-b3aa-f111-aaac-7c1e520ce0ef) |
| 2026/09/05 | Generative Answers が6つのナレッジのうち2つしか参照しない | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=b78f3d69-ef21-f111-8341-7ced8dcd2148) |
| 2026/09/02 | SharePointの別リストから承認先を引く／Apply to each のネストを外す | [スレッド](https://community.powerplatform.com/forums/thread/details/?threadid=71e16edd-35a6-f111-b8de-6045bdff2fc0) |

</details>

すべての記録は [`data/activities/`](data/activities/) に1件1ファイルで置いています。サイト上では [活動の記録](https://haru-powerplatform.github.io/pa45/achievements/) で見られます。

## フローZIPの使い方

ZIPは Power Automate の「ソリューション」形式です。\
展開せずにそのままインポートします。

1. [フローのダウンロードページ](https://haru-powerplatform.github.io/pa45/flows/) から、使いたい回のZIPを保存する
2. make.powerautomate.com の左メニュー「ソリューション」→「インポート」→「ソリューションのインポート」でZIPを選ぶ
   - ソリューション形式にしているのは、フロー本体と接続の設定をまとめて持ち運べるため
3. インポートしたフローを開き、接続が必要と表示されたアクションに自分のアカウントで接続する
   - 接続は作った人のアカウントに紐づくため、インポートした側で付け直す必要がある
4. 宛先やサイトなど、仮の値になっているところを自分のものに変える
   - 配布しているZIPは、作った人の環境の値を仮の値に置き換えてある（宛先＝`you@example.com`、SharePoint サイト＝`https://contoso.sharepoint.com/sites/YourSite`、リストやフォームなど＝`Your…` で始まる値）
   - 回ごとに変える項目は、ダウンロードページの各カードに書いてある。リストや Excel など事前に用意するものは、各回の手順書の準備の章にある
5. 保存してフローをオンにし、講座スライドの手順に沿って動かす

組織の環境によっては、ソリューションのインポート権限が無いことがあります。\
その場合は環境の管理者への確認が要ります。

## 利用条件（ライセンス）

| 対象 | ライセンス | できること |
|---|---|---|
| コード（フローZIP・`scripts/`・`.github/`・サイトのCSS/JS） | [MIT License](LICENSE) | 改変・再配布・業務での利用 |
| 教材（スライド・サイトの文章と図・アンケートの集計結果） | [CC BY-NC 4.0](LICENSE-CONTENT.md) | 出典を書けば、複製・改変・社内勉強会や研修での利用が可。販売は不可 |

いらすとやのイラスト、Microsoft 製品の画面やロゴ、参加者が書いたアンケートの自由記述は、どちらのライセンスの対象にも含めていません。\
詳しくは [LICENSE-CONTENT.md](LICENSE-CONTENT.md) にあります。

## リポジトリの構成

このリポジトリは GitHub Pages で公開サイトとしてそのまま配信しています。\
URLを変えないため、フォルダはサイトの階層と一致させています。

**講座の教材（誰でも使えるもの）**

| フォルダ | 中身 |
|---|---|
| [`slides/`](slides/) | 各回の講座スライド（`vol-NN/`）と技術Tipsスライドの一覧 |
| [`flows/`](flows/) | 各回のフローのZIP（`vol-NN/`） |
| [`sessions/`](sessions/) | 次回の案内と過去回のアーカイブ |
| [`videos/`](videos/) | 録画の一覧 |
| [`achievements/`](achievements/) | アンケート結果と活動の記録 |
| [`talks/`](talks/) | 外部イベントでの登壇資料 |
| [`start-here/`](start-here/)・[`method/`](method/)・[`about/`](about/) | 初参加ガイド、講座の設計、運営者の紹介 |
| [`assets/x/html/`](assets/x/html/) | 技術Tipsスライドの元HTML |

**サイトを動かす仕組み**

| フォルダ | 中身 |
|---|---|
| [`data/`](data/) | アンケート（`surveys/`）、活動記録（`activities/`）、集計結果（`insights.json`）など、サイトの数字の元データ |
| [`scripts/`](scripts/) | 集計・一覧ページ・この README を生成するスクリプト |
| [`.github/workflows/`](.github/workflows/) | 開催後の集計や一覧の更新を自動で回す GitHub Actions |

上記以外のフォルダ（`admin/` `tools/` `sites/` `articles/` `outputs/` など）は運営者の作業用・個人用で、講座の教材には含まれません。

この README は `scripts/build-readme.py` が `data/` から生成しています。\
数字は開催のたびに更新されます。\
Microsoft、Power Automate、Copilot Studio、Microsoft Teams、SharePoint は Microsoft Corporation の商標です。\
PA45 は個人が運営するコミュニティ講座で、Microsoft とは関係ありません。

---

## English version

PA45 is a free online workshop, held every week, where people who are new to Power Automate finish building one flow in 45 minutes.

The slides, the finished flows as ZIP files, the recordings and the survey results are all published free of charge in this repository and on the website. They are kept in a form that lets anyone who did not attend follow the same steps later. The sessions are taught in Japanese; slides and step-by-step guides from Session 12 onward also have English versions.

[![The flow built in Session 36 running: it reads the rows of an Excel table and adds them one by one to a SharePoint list](slides/vol-36/assets/real-run.png)](https://haru-powerplatform.github.io/pa45/slides/vol-36/handson.en.html)

The flow from Session 36 reads an Excel table row by row and adds each row to a SharePoint list. Click the image to open the English hands-on guide for that session.

| I want to… | Open |
|---|---|
| Build it myself, following the steps | [Index of all sessions' slides and materials](https://haru-powerplatform.github.io/pa45/slides/links.html) (each session has an English slide deck: `slides/vol-NN/index.en.html`) |
| Get a finished flow and run it | [Flow download page](https://haru-powerplatform.github.io/pa45/flows/) (how to import is on the same page; see also [Quick start](#quick-start)) |
| Watch a recording (Japanese) | [Video archive](https://haru-powerplatform.github.io/pa45/videos/) |
| Join the next session (Japanese) | [connpass](https://powerautomate-create.connpass.com/) |

The website is called [Automation for Us Non-Experts](https://haru-powerplatform.github.io/pa45/) (専門家じゃない私たちの自動化). PA45 is the name of the weekly workshop on that site.

Run by Haru (X [@isamu_Automate](https://x.com/isamu_Automate) / blog [automate136.com](https://www.automate136.com/), both in Japanese)

### Contents

- [PA45 in numbers](#pa45-in-numbers)
- [Published materials](#published-materials)
- [All sessions](#all-sessions)
- [Community activities beyond the workshop](#community-activities-beyond-the-workshop)
- [Quick start](#quick-start)
- [License](#license)
- [Repository layout](#repository-layout)

### PA45 in numbers

From Session 1 (Mar 6, 2026) to Session 36 (Nov 19, 2026).

| Item | Value |
|---|---|
| Sessions held | 36 |
| Total attendees | 1,745 |
| Attendees per session | average 48.5 / max 76 |
| Attendance trend | average 31.0 in Sessions 1–5 → average 63.0 in the last 5 sessions |
| Survey responses | 449 |
| Understanding score (average of all sessions) | 88.4% |
| Usefulness score (average of all sessions) | 92.2% |
| Sessions with a published recording | 30 |
| Published flow ZIPs | 31 |
| Tech tip slides | 188 |

- Attendees are the connpass attendee counts; scores come from each session's survey (`data/insights.json`).
- Understanding score = weighted average of a 5-point answer (understood very well 100 / understood 75 / neutral 50 / a little difficult 25 / difficult 0).
- Usefulness score = weighted average of a 3-point answer (likely useful 100 / somewhat useful 50 / can't picture it yet 0).
- Per-session breakdowns and free-text comments (Japanese) are on the [survey results](https://haru-powerplatform.github.io/pa45/achievements/insights/) page.

### Published materials

| Material | What it is | Where |
|---|---|---|
| Workshop slides | One HTML deck per session; open it in a browser and follow the steps. English decks: `index.en.html` | [Index of all sessions](https://haru-powerplatform.github.io/pa45/slides/links.html) / [`slides/`](slides/) |
| Hands-on guides | Step-by-step guides with a table per action (Sessions 22 onward). English guides: `handson.en.html` | [`slides/vol-NN/handson.html`](slides/) |
| Flow ZIPs | The finished flow from each session. Import it into your own environment to see it run | [Download page](https://haru-powerplatform.github.io/pa45/flows/) / [`flows/`](flows/) |
| Recordings | Recordings of the live sessions (YouTube, Japanese) | [Video archive](https://haru-powerplatform.github.io/pa45/videos/) |
| Survey results | Understanding, usefulness and comments for each session | [Survey results](https://haru-powerplatform.github.io/pa45/achievements/insights/) |
| Tech tip slides | One-page slides, one Power Automate / Copilot Studio tip each (Japanese) | [Slide gallery](https://haru-powerplatform.github.io/pa45/slides/) |
| First-timer guide | What to prepare and how a session runs (Japanese) | [Start here](https://haru-powerplatform.github.io/pa45/start-here/) |
| Course design | Why 45 minutes and one topic per session (Japanese) | [PA45 Method](https://haru-powerplatform.github.io/pa45/method/) |
| Talk slides | Slides from talks at external community events (Japanese and English) | [Talks](https://haru-powerplatform.github.io/pa45/talks/) |

### All sessions

| # | Date | Topic | Attendees | Slides | Guide | Flow | Video | Survey | Report |
|---:|---|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 36 | Nov 19, 2026 | Stop retyping Excel sheets: one button copies them into a list | 52 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-36/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-36/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-36/PA45-Vol36-ExcelImport.zip) | ― | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-36.html) | ― |
| 35 | Nov 12, 2026 | No more "Where are the files?": meeting info arrives in Teams first | 68 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-35/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-35/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-35/PA45-Vol35-MeetingNotice.zip) | ― | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-35.html) | ― |
| 34 | Nov 5, 2026 | Notify Teams only when the list status changes | 57 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-34/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-34/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-34/PA45-Vol34-StatusNotify.zip) | ― | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-34.html) | ― |
| 33 | Oct 29, 2026 | Internal names made easy: let the flow look them up | 71 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-33/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-33/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-33/PA45-Vol33-InternalNames.zip) | [Watch](https://www.youtube.com/watch?v=eahDKL1qc98) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-33.html) | ― |
| 32 | Oct 22, 2026 | Drop a file and it is filed into a monthly folder | 67 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-32/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-32/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-32/PA45-Vol32-FileSort.zip) | [Watch](https://www.youtube.com/watch?v=JvyOqWzQt-U) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-32.html) | ― |
| 31 | Oct 15, 2026 | Pick a file and send it as a PDF in one click | 56 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-31/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-31/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-31/PA45-Vol31-PdfSend.zip) | [Watch](https://www.youtube.com/watch?v=-BgrN1pSsyo) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-31.html) | ― |
| 30 | Oct 8, 2026 | Turn a Teams request into a To Do task in one click | 76 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-30/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-30/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-30/PA45-Vol30-TeamsToDo.zip) | [Watch](https://www.youtube.com/watch?v=wSEYs5TMeZY) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-30.html) | ― |
| 29 | Oct 1, 2026 | Get values that dynamic content doesn't show, with Copilot and expressions | 72 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-29/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-29/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-29/PA45-Vol29-ExpressionPick.zip) | [Watch](https://www.youtube.com/watch?v=a7dNYZq8K7k) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-29.html) | ― |
| 28 | Sep 17, 2026 | Complete several tasks at once from one Teams card, with Copilot | 61 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-28/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-28/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-28/PA45-Vol28-CardBulk.zip) | [Watch](https://www.youtube.com/watch?v=aW_MSf5uvfg) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-28.html) | ― |
| 27 | Sep 10, 2026 | 5 ways to ask Copilot about a flow that is already running | 52 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-27/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-27/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-27/PA45-Vol27-Demo.zip) | [Watch](https://www.youtube.com/watch?v=h3L75SsbRXE) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-27.html) | ― |
| 26 | Sep 3, 2026 | Daily check-ins in one tap with a Teams card | 52 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-26/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-26/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-26/PA45-Vol26-HourenCard.zip) | [Watch](https://www.youtube.com/watch?v=VVGw6AUsAbk) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-26.html) | ― |
| 25 | Aug 27, 2026 | Save email attachments to SharePoint automatically | 51 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-25/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-25/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-25/PA45-Vol25-MailAttachment.zip) | [Watch](https://www.youtube.com/watch?v=oO1aHXgcjc8) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-25.html) | ― |
| 24 | Aug 22, 2026 | Take attendance with a 👍 reaction | 71 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-24/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-24/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-24/PA45-Vol24-StampAttendance.zip) | [Watch](https://www.youtube.com/watch?v=5j4O_vkfa6c) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-24.html) | ― |
| 23 | Aug 15, 2026 | Branch a flow on Excel's "answer" | 74 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-23/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-23/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-23/PA45-Vol23-ExcelBranch.zip) | [Watch](https://www.youtube.com/watch?v=UrbfQc6Iqps) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-23.html) | ― |
| 22 | Aug 6, 2026 | Automate Excel work without writing code | 76 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-22/index.en.html) | [Guide](https://haru-powerplatform.github.io/pa45/slides/vol-22/handson.en.html) | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-22/PA45-Vol22-RunScript.zip) | [Watch](https://www.youtube.com/watch?v=kNwyUHMtFt4) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-22.html) | ― |
| 21 | Jul 30, 2026 | Back to basics: a review session | 59 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-21/index.en.html) | ― | ― | [Watch](https://www.youtube.com/watch?v=24c58380CYg) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-21.html) | ― |
| 20 | Jul 23, 2026 | How to build adaptive cards | 48 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-20/index.en.html) | ― | ― | [Watch](https://www.youtube.com/watch?v=wOegDNZSeHU) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-20.html) | [Post](https://www.automate136.com/pa45-vol20-adaptive-card/) |
| 19 | Jul 16, 2026 | Show the results of automation | 48 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-19/index.en.html) | ― | ― | [Watch](https://youtu.be/OT2v3aWweT0) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-19.html) | [Post](https://www.automate136.com/pa45-vol19-powerbi-dashboard/) |
| 18 | Jul 9, 2026 | Approval escalation | 49 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-18/index.en.html) | ― | ― | [Watch](https://youtu.be/cghp6TOJfw8) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-18.html) | [Post](https://www.automate136.com/pa45-vol18-approval-escalation/) |
| 17 | Jul 2, 2026 | The deadline watchdog | 51 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-17/index.en.html) | ― | ― | [Watch](https://youtu.be/jwOECxCtUPE) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-17.html) | [Post](https://www.automate136.com/pa45-vol17-deadline-reminder/) |
| 16 | Jun 25, 2026 | Building Power Automate flows with Copilot | 48 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-16/index.en.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-16/PA45-Vol16-CopilotFormsMail.zip) | [Watch](https://youtu.be/dVM-WF1A79g) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-16.html) | [Post](https://www.automate136.com/pa45-vol16-copilot/) |
| 15 | Jun 18, 2026 | Watch a shared folder and send email alerts | 35 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-15/index.en.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-15/PA45-Vol15-FolderWatchMail.zip) | [Watch](https://youtu.be/yvzeXB73LFU) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-15.html) | [Post](https://www.automate136.com/pa45-vol15-folder-watch/) |
| 14 | Jun 11, 2026 | How to read JSON | 48 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-14/index.en.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-14/PA45-Vol14-JsonReading.zip) | [Watch](https://youtu.be/9fkbQmOR6Fo) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-14.html) | [Post](https://www.automate136.com/pa45-vol14-json/) |
| 13 | Jun 4, 2026 | Safer flows with Try-Catch | 28 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-13/index.en.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-13/PA45-Vol13-TryCatch.zip) | [Watch](https://youtu.be/2XjY3GWomMA) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-13.html) | [Post](https://www.automate136.com/pa45-vol13-try-catch/) |
| 12 | May 28, 2026 | Get over your fear of expressions | 27 | [Open](https://haru-powerplatform.github.io/pa45/slides/vol-12/index.en.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-12/PA45-Vol12-Expression.zip) | [Watch](https://youtu.be/QkrYCpP5hCc) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-12.html) | [Post](https://www.automate136.com/pa45-vol12-expressions/) |
| 11 | May 21, 2026 | Designing flows that don't fail | 26 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-11/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-11/PA45-Vol11-RunHistory.zip) | [Watch](https://youtu.be/0Wvv6Bf3n18) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-11.html) | [Post](https://www.automate136.com/pa45-vol11-run-history-report/) |
| 10 | May 14, 2026 | Review: connect four services in one flow | 28 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-10/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-10/PA45-Vol10-BizReview.zip) | ― | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-10.html) | [Post](https://www.automate136.com/pa45-vol10-expense-review/) |
| 9 | May 7, 2026 | Notify Teams when a SharePoint file changes | 35 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-09/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-09/PA45-Vol09-SharePointUpdate.zip) | [Watch](https://youtu.be/MIA3jPT_4YU) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-09.html) | [Post](https://www.automate136.com/pa45-vol9-sharepoint-teams-report/) |
| 8 | Apr 30, 2026 | Approval flows (Approvals) | 41 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-08/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-08/PA45-Vol08-ApprovalFlow.zip) | [Watch](https://youtu.be/4QmDeRgGGLk) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-08.html) | [Post](https://www.automate136.com/pa45-vol8-approvals/) |
| 7 | Apr 23, 2026 | Register Forms requests in SharePoint automatically | 26 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-07/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-07/PA45-Vol07-FormsSPTeams.zip) | [Watch](https://youtu.be/JOOlaiBvYgQ) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-07.html) | [Post](https://www.automate136.com/pa45-vol7-forms-sharepoint-teams/) |
| 6 | Apr 17, 2026 | Forms × Compose × Teams | 37 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-06/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-06/PA45-Vol06-FormsMail.zip) | [Watch](https://youtu.be/rvSX575fdbo) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-06.html) | [Post](https://www.automate136.com/pa45-vol6-forms-mail/) |
| 5 | Apr 9, 2026 | Basics week | 38 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-05/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-05/PA45-Vol05-Review.zip) | [Watch](https://youtu.be/cltHw91fYm4) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-05.html) | [Post](https://www.automate136.com/pa45-vol5-basics-week/) |
| 4 | Apr 2, 2026 | Using Apply to each | 29 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-04/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-04/PA45-Vol04-ApplyToEach.zip) | [Watch](https://youtu.be/RzHylaoTRrs) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-04.html) | [Post](https://www.automate136.com/pa45-vol4-apply-to-each/) |
| 3 | Mar 26, 2026 | Using conditions | 30 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-03/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-03/PA45-Vol03-Condition.zip) | ― | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-03.html) | [Post](https://www.automate136.com/pa45-vol3-condition/) |
| 2 | Mar 12, 2026 | Working with variables | 32 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-02/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-02/PA45-Vol02-SetVariable.zip) | ― | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-02.html) | [Post](https://www.automate136.com/pa45-vol2-set-variable/) |
| 1 | Mar 6, 2026 | Initializing variables | 26 | [Materials](https://haru-powerplatform.github.io/pa45/slides/vol-01/links.html) | ― | [ZIP](https://haru-powerplatform.github.io/pa45/flows/vol-01/PA45-Vol01-InitializeVariable.zip) | [Watch](https://youtu.be/GEB2zGcmF88) | [Results](https://haru-powerplatform.github.io/pa45/achievements/insights/vol-01.html) | [Post](https://www.automate136.com/pa45-vol1-initialize-variable/) |

"―" means that material for that session is not in this repository yet. Sessions 1–11 were taught with PowerPoint decks (Japanese), linked from each session's materials page. Recordings, survey pages and blog reports are in Japanese.

### Community activities beyond the workshop

Records of my involvement in the Power Platform / Copilot community outside PA45.

#### Talks and event organizing

| Date | What | Role | Scale | Links |
|---|---|---|---|---|
| Oct 31, 2026 | Talk at Kimama ni Benkyokai #151: make a SharePoint list the control panel that starts your Power Automate flows | Speaker | Online talk, 110 registrations (connpass) | [connpass](https://kimamani.connpass.com/event/410972/) |
| Oct 26, 2026 | Guest talk at Happy Low-Code: where PAD still shines when AI can operate the screen | Guest speaker | Online talk, 81 registrations (connpass) | [connpass](https://happylowcode.connpass.com/event/406298/) / [Slides](https://haru-powerplatform.github.io/pa45/talks/2026-10-26-happy-lowcode/) / [Report](https://www.automate136.com/happy-lowcode-pad-vs-computer-use/) |
| Oct 19, 2026 | Lightning talk at RPACommunity "Power Automate Special! Lightning Talks": automating workshop operations with cloud flows | Lightning talk | 10-min LT, 132 registrations (connpass) | [connpass](https://rpacommunity.connpass.com/event/407193/) / [Report](https://www.automate136.com/rpacommunity-lt-power-automate-koza-ops/) |
| Oct 1, 2026 | Lightning talk at CUGJ_MEETUP Vol.22 (Copilot User Group Japan): from agents that answer to agents that get work done — agent flows in Copilot Studio | Lightning talk | Online LT, 10 min, 50 attendees (connpass) | [connpass](https://cugj.connpass.com/event/407194/) / [Slides](https://haru-powerplatform.github.io/pa45/talks/2026-10-01-cugj-lt/) |
| Sep 24, 2026 | Lightning talk at Visual Programming IoTLT vol.24: get them using it before building — teaching visual programming to non-engineers at work | Speaker | Online LT event (streamed on YouTube) | [connpass](https://iotlt.connpass.com/event/400538/) / [Report](https://www.automate136.com/iotlt-24-power-automate-node-red/) |
| Sep 19, 2026 | Talk at the 57th Microsoft 365 study meetup (Japan Microsoft 365 Users Group): before you hand it to an agent — finding work that Power Automate can finish | Speaker | Online meetup, 414 registrations (connpass), 50-minute session | [connpass](https://jpo365ug.connpass.com/event/405603/) |
| Aug 29, 2026 | Ran PLUG MeetUp Vol.3 "Change on the front line starts with dialogue" (Hiroshima, hybrid) | Organizer (PLUG co-founder) | 51 attendees (14 on site / 33 online / 4 staff) | [connpass](https://plug.connpass.com/event/401829/) |
| Jun 6, 2026 | Talk at Nandemo Copilot Osaka (first in-person event): turning learning into results — internal DX with Copilot and Power Platform | Speaker | In-person community event (Osaka) | [Slides](https://haru-powerplatform.github.io/pa45/talks/2026-osaka-copilot/slides.html) / [Talk materials](https://haru-powerplatform.github.io/pa45/talks/) |
| May 31, 2026 | Ran PLUG MeetUp Vol.2 (Hiroshima, hybrid) | Organizer (PLUG co-founder) | 75 attendees (8 on site / 60 online / 7 staff) | [connpass](https://plug.connpass.com/event/392237/) |
| May 13, 2026 | Lightning talk at Nandemo Copilot #80 (3rd LT contest): how I built a meeting-cost bot | Speaker | ― | [connpass](https://nandemo.connpass.com/event/390633/) / [Slides](https://github.com/Haru-PowerPlatform/pa45/raw/main/assets/pa45/LT001_Copilot_MeetingCostBot_20260428.pptx) / [Talk materials](https://haru-powerplatform.github.io/pa45/talks/) |
| Mar 19, 2026 | Guest on the community show "Ippo Fumidase TV", episode 25 | Guest | ― | [connpass](https://ippo.connpass.com/event/386774/) |
| Mar 14, 2026 | Organized DX Power Platform MeetUp Festival in Hiroshima (PLUG's first in-person event in Hiroshima) | Organizer (core team) / opening remarks / lightning talk | 83 attendees (21 on site / 12 staff / 48 online / 2 LT speakers) | [connpass](https://plug.connpass.com/event/381240/) / [Report](https://www.automate136.com/powerplatform_fes_202603/) |

#### Product feedback to Microsoft

| Date | What | Role | Scale | Links |
|---|---|---|---|---|
| Oct 29, 2026 | Product feedback to Microsoft: show the same input/output labels in Power Automate run history as in the designer | Reporter | Power Automate Ideas (public, open for votes) | [Public page](https://ideas.powerautomate.com/d365community/idea/fe3d5e56-58d3-f111-aad1-7c1e52b8b616) |
| Oct 29, 2026 | Product feedback to Microsoft: Copilot Studio Evaluate scores a correct refusal of an out-of-scope question as 0% / fail (repro added to an existing idea) | Reporter | Copilot Studio Ideas (public, open for votes) | [Public page](https://ideas.powervirtualagents.com/d365community/idea/98037dab-9da5-f111-85cd-6045bd856ac7) |
| Sep 2, 2026 | Product feedback to Microsoft: Copilot Studio Evaluate cannot tell "Error (not gradable)" from "Fail (0 points)" | Reporter | Copilot Studio Ideas (public, open for votes) | [Public page](https://ideas.powervirtualagents.com/d365community/idea/81439407-99a6-f111-85cd-7c1e52b98ad4) |

#### Answers in the Power Platform Community

Questions about Power Automate, Copilot Studio and Power Apps that I answered in Microsoft's community forums.

<details>
<summary>Show all answers (55)</summary>

| Date | Question | Link |
|---|---|---|
| Oct 28, 2026 | Connection errors when importing a solution across tenants | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=84bd5ce1-bad1-f111-a05b-00224834c045) |
| Oct 27, 2026 | Show a consent screen before an embedded Copilot Studio agent | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=ff4db8b2-82d1-f111-a059-3833c5e85f91) |
| Oct 27, 2026 | Find unused flows with the FlowRun table | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=23006b69-b2d1-f111-a05b-7c1e520ce0ef) |
| Oct 25, 2026 | Use multi-session VMs in a machine group | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=28e1f2cf-adcf-f111-a059-3833c5e8605a) |
| Oct 24, 2026 | Get the latest email from Sent Items | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=a95b21c7-cbce-f111-a05c-6045bdff2b76) |
| Oct 23, 2026 | Grant view access to a canvas app for many users at once | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=5ceda7e7-3fce-f111-a05c-00224834c045) |
| Oct 21, 2026 | Reuse last year's form-and-list flow this year | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=0eefaa21-98cc-f111-a05a-3833c5e86001) |
| Oct 21, 2026 | Flow error "dynamic conditions not met" | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=4b22ebb9-ddcc-f111-a05c-6045bdff2b76) |
| Oct 21, 2026 | Write gallery changes back to a SharePoint list | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=4440323b-2ccd-f111-a05c-3833c5e859ac) |
| Oct 21, 2026 | A model-driven app view filter returns no results | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=60ec3e7f-16cd-f111-a05c-3833c5e8602a) |
| Oct 21, 2026 | Power Automate for desktop: refer to the first row after filtering | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=37308124-89cc-f111-a05a-3833c5e86001) |
| Oct 21, 2026 | Decimals drift when multiplying by 100 in Power Apps | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=69b0ab86-00cd-f111-a05a-3833c5e85ed9) |
| Oct 20, 2026 | AI Builder prompt fails with CrossGeoFlagDisabled | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=9be27d6d-a7ca-f111-a05c-7c1e520ce2de) |
| Oct 20, 2026 | Things to watch when building a collection in OnVisible | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=4788ff99-71cc-f111-a05c-3833c5e86048) |
| Oct 20, 2026 | Load more than 2,000 related records in Power Apps without gaps | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=c610facb-8dcb-f111-a05a-3833c5e85c0e) |
| Oct 20, 2026 | The "Send a copy" feature does not work | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=80a2de81-decb-f111-a05c-7c1e520ce2de) |
| Oct 18, 2026 | Start and wait for an approval does not send emails after the first one | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=5579ac53-60ca-f111-a05c-00224834c045) |
| Oct 18, 2026 | Send an image pasted in a Teams channel with a flow | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=e7fe1d16-63ca-f111-a05a-6045bdd73b92) |
| Oct 18, 2026 | A flow that fetches Teams transcripts automatically fails | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=49224dad-36ca-f111-a05c-3833c5e85fd8) |
| Oct 17, 2026 | Copilot credits run out quickly | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=f669bbb5-3cc9-f111-aaad-7c1e52017561) |
| Oct 17, 2026 | Cannot check whether an email body contains a specific string | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=70e26622-a7c9-f111-aaaf-6045bdff2b76) |
| Oct 16, 2026 | Create 20+ drafts with attachments from one Copilot Studio request | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=5dc5c1f4-f6c7-f111-aaaf-7c1e520ce2de) |
| Oct 16, 2026 | Stop a flow from running on automatic replies | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=c441a7bd-9bc8-f111-aaaf-3833c5e86048) |
| Oct 14, 2026 | Stuck on an empty-condition error when creating a flow with Copilot | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=9842efad-41c7-f111-aaad-3833c5e85f91) |
| Oct 14, 2026 | Automatically reset Teams users' conversations in a GitHub Copilot harness | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=8eb720df-a8c7-f111-aaaf-6045bdff2b76) |
| Oct 14, 2026 | Publish an agent with Copilot Studio on pay-as-you-go only | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=ca12d281-56c7-f111-aaad-00224834cd63) |
| Oct 14, 2026 | Cannot get question text from a Customer Voice form in a flow | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=4d749646-5ac7-f111-aaaf-7c1e520ce2de) |
| Oct 14, 2026 | Per-environment pay-as-you-go limits and AI Builder / Copilot credits | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=6974ab07-42c7-f111-aaaf-3833c5e85fd8) |
| Oct 14, 2026 | Write a trigger condition on the creator ID | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=05098d12-b2c7-f111-aaaf-6045bdff210b) |
| Oct 13, 2026 | Copilot Studio evaluation limited to 20 runs per 24 hours | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=59592d7e-2bc3-f111-aaaf-6045bdff210b) |
| Oct 13, 2026 | Licensing for on-premises SQL Server as Copilot Studio knowledge | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=929d1930-eac2-f111-aaad-3833c5e85f91) |
| Oct 13, 2026 | Sending from a shared mailbox returns Forbidden | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=de98eeb7-30c6-f111-aaaf-00224834c045) |
| Oct 12, 2026 | Cannot build an HTML link for a thumbnail image in Compose | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=99685483-82c3-f111-aaad-3833c5e8605a) |
| Oct 12, 2026 | Cannot query the flowlog (elastic) table | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=2ae1ca81-fd86-f011-b4cb-7c1e527f8bbe) |
| Oct 12, 2026 | A scheduled Office Script on an Excel file in OneDrive has no effect | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=e0a4a84e-b500-f111-8407-7ced8ddcc3f3) |
| Oct 12, 2026 | Email a list of files whose review date is more than 30 days away | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=75b785fa-67c2-f111-aaaf-3833c5e86001) |
| Oct 1, 2026 | A link to a shared-mailbox email that survives moving the message | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=55d405ce-1ebd-f111-aaaf-00224834a8dc) |
| Sep 29, 2026 | New documents do not show up in Copilot Studio SharePoint knowledge | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=c23261c0-bbbb-f111-aaaf-3833c5e85f5f) |
| Sep 29, 2026 | SharePoint knowledge answers owners but not visitors | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=e9a2ee05-57bb-f111-aaaf-3833c5e85f91) |
| Sep 28, 2026 | Flow stopped working after its owner left the company | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=169e4e11-21bb-f111-aaaf-000d3a54b202) |
| Sep 26, 2026 | Migrate apps and flows outside solutions with pac CLI | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=ff112885-8bb8-f111-aaac-3833c5e85ffd) |
| Sep 25, 2026 | Are Copilot Studio test pane conversations billed? | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=dee58f7a-b1b8-f111-aaac-3833c5e8602a) |
| Sep 23, 2026 | List PCF controls in an environment with pac CLI | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=aaa166a8-aeb6-f111-aaac-000d3a54bc5d) |
| Sep 19, 2026 | Renaming files breaks the extension (substring and the period) | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=9c3e4e6a-12b3-f111-aaac-3833c5e85f91) |
| Sep 18, 2026 | PAD console does not show flows from a Premium environment | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=a001cb5b-dfb2-f111-aaac-00224834af37) |
| Sep 18, 2026 | PAD unattended run: OneDrive does not sync, so Excel cannot open | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=daf866fc-69b2-f111-aaac-00224834cd63) |
| Sep 17, 2026 | PAD: save attachments from an Outlook folder to OneDrive | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=2e890072-fbb1-f111-aaac-70a8a58b23c2) |
| Sep 15, 2026 | Excel Delete a row returns "No row was found" | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=9f6690d1-0fb0-f111-aaac-000d3a54bc5d) |
| Sep 13, 2026 | What does the 131,072-character expression limit apply to? (tested) | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=987bd374-0bae-f111-aaac-00224834aaff) |
| Sep 13, 2026 | PAD: reliably clicking the right one of several identical arrows | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=92c41d9b-e7ae-f111-aaac-00224834acc6) |
| Sep 12, 2026 | Populate a Word Template: "doesn't contain template elements" | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=e9ad2164-e7ad-f111-aaac-7ced8d1df5e7) |
| Sep 11, 2026 | Can SQL server/database be switched per environment with environment variables? | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=c4aabdcf-c4ad-f111-aaac-7c1e520ce2de) |
| Sep 10, 2026 | Cannot copy a flow (read access to environment variable definitions) | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=ce8d1f71-b3aa-f111-aaac-7c1e520ce0ef) |
| Sep 5, 2026 | Generative Answers uses only 2 of 6 knowledge sources | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=b78f3d69-ef21-f111-8341-7ced8dcd2148) |
| Sep 2, 2026 | Get the approver from another SharePoint list / remove nested Apply to each (2 answers) | [Thread](https://community.powerplatform.com/forums/thread/details/?threadid=71e16edd-35a6-f111-b8de-6045bdff2fc0) |

</details>

Every record is one file in [`data/activities/`](data/activities/) (Japanese). On the website, see [Activity](https://haru-powerplatform.github.io/pa45/achievements/).

### Quick start

Every flow ZIP is a Power Automate *solution* package. Import it as is, without unzipping. The flows themselves keep their Japanese names, list names and messages, so they match the screenshots in the guides.

1. Download a ZIP from the [flow download page](https://haru-powerplatform.github.io/pa45/flows/) or the [`flows/`](flows/) folder (one folder per session, `vol-NN/`).
2. In [make.powerautomate.com](https://make.powerautomate.com/), go to **Solutions** → **Import solution** and select the ZIP.
   - The flows are packaged as solutions so that the flow and its connection settings travel together.
3. Open the imported flow and sign in to each connection (Outlook, Teams, SharePoint, etc.) with your own account.
   - Connections belong to the account that created them, so the person who imports the flow has to connect again.
4. Replace the placeholder values with your own: `you@example.com` (recipients), `https://contoso.sharepoint.com/sites/YourSite` (SharePoint site), and any value starting with `Your…` (list, form, file, Teams channel, Office Script).
   - Each card on the download page lists what to change for that session. Lists or Excel files to prepare are in the preparation part of each session's hands-on guide.
5. Save, turn the flow on, and run it, following the session's slides or hands-on guide.

Your organization may not allow you to import solutions. If so, ask your environment admin.

### License

| What | License | You may |
|---|---|---|
| Code (flow ZIPs, `scripts/`, `.github/`, the site's CSS/JS) | [MIT License](LICENSE) | Modify, redistribute and use at work |
| Learning materials (slides, site text and figures, aggregated survey results) | [CC BY-NC 4.0](LICENSE-CONTENT.md) | Copy, adapt and use in internal study groups or training with attribution. Selling is not allowed |

Illustrations from Irasutoya, screenshots and logos of Microsoft products, and attendees' free-text survey comments are not covered by either license. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md) for details.

### Repository layout

This repository is served as the website by GitHub Pages as it is. To keep URLs stable, the folders match the site structure.

**Learning materials (free for anyone to use)**

| Folder | Contents |
|---|---|
| [`slides/`](slides/) | Workshop slides for each session (`vol-NN/`, English: `*.en.html`) and the gallery of tech tip slides |
| [`flows/`](flows/) | Flow ZIPs for each session (`vol-NN/`) |
| [`sessions/`](sessions/) | The next session and the archive of past sessions |
| [`videos/`](videos/) | List of recordings |
| [`achievements/`](achievements/) | Survey results and activity records |
| [`talks/`](talks/) | Slides from talks at external events (English: `*.en.html`) |
| [`start-here/`](start-here/), [`method/`](method/), [`about/`](about/) | First-timer guide, course design, about the organizer |
| [`assets/x/html/`](assets/x/html/) | Source HTML of the tech tip slides |

**How the site runs**

| Folder | Contents |
|---|---|
| [`data/`](data/) | Source data for the site's numbers: surveys (`surveys/`), activity records (`activities/`), aggregates (`insights.json`) |
| [`scripts/`](scripts/) | Scripts that aggregate data and generate list pages and this README. `scripts/i18n/` builds the English versions of slides and guides |
| [`.github/workflows/`](.github/workflows/) | GitHub Actions that run post-session aggregation and list updates automatically |

Other folders (`admin/`, `tools/`, `sites/`, `articles/`, `outputs/`, etc.) are the organizer's working or personal files and are not part of the learning materials.

This README is generated from `data/` by `scripts/build-readme.py`, and the numbers are updated after every session. Microsoft, Power Automate, Copilot Studio, Microsoft Teams and SharePoint are trademarks of Microsoft Corporation. PA45 is a community workshop run by an individual and is not affiliated with Microsoft.
