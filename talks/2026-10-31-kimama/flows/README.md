# 気ままに勉強会（2026-10-31）配布フロー / Sample flows from Kimama ni Benkyokai (Oct 31, 2026)

- English → [Read in English](#english)
- 日本語 → [日本語で読む](#日本語)

## 日本語

登壇「PADから全自動の講座運営まで」で紹介したフローのサンプルです。
4つのソリューション（ZIP）に分けています。どれも個人の検証環境でゼロから作り直したもので、特定の会社の環境や値は入っていません。

| # | ZIP | できること | 使うコネクタ |
|---|---|---|---|
| ① | [KimamaKit1CountRuns.zip](KimamaKit1CountRuns.zip) | フローが動いた分だけ、実行の記録を SharePoint リストに残す | Teams・SharePoint |
| ② | [KimamaKit2SendSample.zip](KimamaKit2SendSample.zip) | アンケートに回答した人に、サンプルフローのリンクをメールで送る | Forms・Outlook・SharePoint |
| ③ | [KimamaKit3MeetingCost.zip](KimamaKit3MeetingCost.zip) | 会議の予定が作られたら、人数×時間からコストの目安を主催者に知らせる | Outlook・Teams |
| ④ | [KimamaKit4KozaOps.zip](KimamaKit4KozaOps.zip) | 講座の申込受付・前日リマインド・アンケート案内・参加バッジを自動で回す（4本） | Forms・SharePoint・Outlook |

すべて標準コネクタだけで組んでいます（Premium ライセンスは不要）。

---

## 共通：取り込み方

1. [Power Automate](https://make.powerautomate.com/) を開き、左の「ソリューション」を選ぶ
2. 「インポート」→ ZIP を選んで「次へ」
3. 接続の選択画面で、各コネクタの接続を選ぶ（なければ「新しい接続」）
4. 「インポート」を押す
5. 取り込んだフローは**オフ**で入る。下の「取り込んだあとに直す所」を直してから「オンにする」

アクション名は、画面で作ったときの既定名のままにしています。手で作り直すときも、同じ名前のアクションを順に置けば同じ形になります。

---

## ① 効果を数える（KimamaKit1CountRuns）

**アイデア**
配るフローの最後に「実行を記録するアクション」を1つ足しておくと、使われた回数が自動でたまります。
1回あたりの削減時間（原単位）を決めておけば、回数 × 原単位 で効果になります。
フローを止めればこのアクションも通らないので、数字は理論値ではなく実際に動いた分です。

**フローの中身**
`繰り返し`（毎朝8時）→ `チャットまたはチャネルでメッセージを投稿する`（本来の処理の例）→ `変数を初期化する`（フロー名）→ `変数を初期化する_1`（削減分）→ `現在の時刻` → `タイム ゾーンの変換` → `項目の作成`（実行登録）

**用意するリスト：自動化ログ**

| 列の表示名 | 種類 | メモ |
|---|---|---|
| タイトル | 1行テキスト | フロー名が入る |
| 実行日時 | 1行テキスト | 日本時間の `yyyy/MM/dd HH:mm` |
| 削減分 | 数値 | 1回あたりの削減時間（分） |

**取り込んだあとに直す所**
- `チャットまたはチャネルでメッセージを投稿する` の受信者を自分にする
- `項目の作成` のサイトのアドレスを自分のサイトにして、リスト「自動化ログ」を選び直す
- 集計は Power BI で「自動化ログ」に接続し、削減分を合計する

---

## ② 受講後にURLを自動で送る（KimamaKit2SendSample）

**アイデア**
講座の録画を見たあとにアンケートに答えると、サンプルフローのリンクが自動で届く仕組みです。
受講者はフローを作らず、受け取った ZIP を取り込むだけで使い始められます。

**フローの中身**
`新しい応答が送信されるとき` → `応答の詳細を取得する` → `メールの送信 (V2)`（宛先＝回答者のメールアドレス）→ ①と同じ実行登録

**取り込んだあとに直す所**
- トリガーと `応答の詳細を取得する` の「フォーム ID」で、自分のアンケートを選ぶ
- `メールの送信 (V2)` の本文のリンクを、配りたいサンプルフローのURLにする
- フォームの設定で「名前を記録する」にしておく（回答者のメールアドレスを取るため）

---

## ③ 会議コストBot（KimamaKit3MeetingCost）

**アイデア**
会議の予定が作られたら、参加人数 × 会議時間 × 時給 からコストの目安を出して、主催者に Teams で知らせます。
数字の正しさより、会議の人数や長さを見直すきっかけにするのがねらいです。

**フローの中身**
`新しいイベントが作成されたとき (V3)` → `作成`（必須の人数）→ `作成_1`（任意の人数）→ `作成_2`（合計＝主催者を足して＋1）→ `作成_3`（会議の分数）→ `変数を初期化する`（時給）→ `作成_4`（コスト）→ `チャットまたはチャネルでメッセージを投稿する`（主催者へ）

**式のポイント**
- 必須の出席者は `;` 区切りの文字列で、末尾にも `;` が付く → `split` した数から1を引く
- 任意の出席者がいないときは空文字
- 主催者は出席者に含まれないので、合計に1を足す
- 分数は `ticks()` の差を 600000000 で割る

**取り込んだあとに直す所**
- トリガーで自分の予定表を選ぶ
- `変数を初期化する` の時給（初期値 5000）は仮の値

---

## ④ 講座運営の自動化（KimamaKit4KozaOps）

**アイデア**
講座を回す事務作業（受付・案内・リマインド・アンケート・バッジ）を、SharePoint リストの状態を見て動くフローに分けました。
講師がやるのは、リストに講座の日程と URL を登録して、配信を承認することだけです。

| フロー | トリガー | すること |
|---|---|---|
| ④-1 申込受付 | `新しい応答が送信されるとき`（申込フォーム） | 申込キーで重複を調べ、なければ登録して受付メール |
| ④-2 前日リマインド | `繰り返し`（毎朝9時） | 明日開催・URLあり・未送信の回だけ、申込者に参加URLを送る |
| ④-3 アンケート案内 | `繰り返し`（毎朝10時） | 開催済み × 承認 × URLあり × 未送信 の回だけ、申込者に送る |
| ④-4 参加バッジ | `新しい応答が送信されるとき`（アンケート） | 同じ人に二重に渡さないようにして、バッジのメールを送る |

**送る条件の考え方**
「日時を過ぎたら送る」だけだと、延期した回にアンケートが届いたり、URL が空のまま案内が出たりします。
状態（開催実績・承認・URL・送信済み）を組み合わせて判定し、送ったあとに送信済みと日時を記録します。

**二重にしない考え方**
講座名とメールアドレス（小文字にそろえる）をつないだ「申込キー」を作り、登録の前に同じキーを探します。
バッジも同じように「バッジの種類＋メールアドレス」で探します。

**日付の扱い**
明日の日付は式で作らず、`現在の時刻` → `時間への追加`（1日）→ `タイム ゾーンの変換`（日本時間・`yyyy-MM-dd`）で作ります。
開催日も `タイム ゾーンの変換` で日本時間の日付にしてから比べます。

**用意するリスト**

講座スケジュール

| 列の表示名 | 内部名 | 種類 |
|---|---|---|
| タイトル | Title | 1行テキスト（講座名） |
| 開催日時 | SessionDate | 日付と時刻 |
| 状態 | Status | 選択肢（開催予定／開催済み／中止） |
| 配信の承認 | Approved | はい/いいえ |
| Teams URL | TeamsUrl | 1行テキスト |
| アンケートURL | SurveyUrl | 1行テキスト |
| リマインド送信済み | ReminderSent | はい/いいえ |
| 案内送信済み | Sent | はい/いいえ |
| 送信日時 | SentAt | 日付と時刻 |

出席管理

| 列の表示名 | 内部名 | 種類 |
|---|---|---|
| タイトル | Title | 1行テキスト（メールアドレス） |
| 申込キー | RegKey | 1行テキスト |
| 講座名 | Session | 1行テキスト |

バッジ獲得状況

| 列の表示名 | 内部名 | 種類 |
|---|---|---|
| タイトル | Title | 1行テキスト（メールアドレス） |
| 授与キー | AwardKey | 1行テキスト |

※ 列は先に英数字の名前（内部名）で作ってから、表示名を日本語に変えます。フローは内部名で列を参照しています。

**取り込んだあとに直す所**
- 各フローの SharePoint のアクションで、サイトのアドレスとリストを選び直す
- ④-1・④-4 のトリガーと `応答の詳細を取得する` で、自分のフォームを選ぶ
- ④-1 の `作成` の中にある「ここで「講座名」の質問を選ぶ」を、動的コンテンツの「講座名」（フォームの質問）に差し替える
- ④-4 のメール本文のバッジ画像のURLを、自分の画像にする

---

## 注意

- サンプルです。実際に使う前に、テスト用の宛先で動きを確かめてください
- メールは回答者や申込者に実際に届きます。テストのときは宛先に気をつけてください
- `繰り返し` のフローは、試し終わったらオフに戻してください
- 画面や項目名は 2026年10月時点のものです。最新は [Microsoft Learn](https://learn.microsoft.com/ja-jp/power-automate/) を確認してください

---

## English

Sample flows shown in the talk "From PAD to fully automated workshop operations" at Kimama ni Benkyokai #151.
They come as four solutions (ZIP). All of them were rebuilt from scratch in a personal test environment and contain no environment or values from any company.
The flows themselves keep their Japanese names, list names and messages.

| # | ZIP | What it does | Connectors |
|---|---|---|---|
| 1 | [KimamaKit1CountRuns.zip](KimamaKit1CountRuns.zip) | Logs every run of a flow to a SharePoint list | Teams, SharePoint |
| 2 | [KimamaKit2SendSample.zip](KimamaKit2SendSample.zip) | Emails a link to the sample flows to everyone who answers the survey | Forms, Outlook, SharePoint |
| 3 | [KimamaKit3MeetingCost.zip](KimamaKit3MeetingCost.zip) | When a meeting is created, tells the organizer the estimated cost (people × time) | Outlook, Teams |
| 4 | [KimamaKit4KozaOps.zip](KimamaKit4KozaOps.zip) | Runs workshop registration, day-before reminders, survey invitations and attendance badges (4 flows) | Forms, SharePoint, Outlook |

All flows use standard connectors only (no Premium license needed).

### How to import (all ZIPs)

1. Open [Power Automate](https://make.powerautomate.com/) and select **Solutions** on the left.
2. **Import** → select the ZIP → **Next**.
3. On the connections screen, choose a connection for each connector (or create a new one).
4. Select **Import**.
5. Imported flows are **off**. Fix the items under "After importing" below, then turn them on.

Action names are left as the default names from the designer (in the Japanese UI). If you rebuild a flow by hand, adding the same actions in order gives the same flow.

### 1. Count the effect (KimamaKit1CountRuns)

**Idea:** Add one "log the run" action at the end of every flow you hand out, and the number of uses adds up automatically.
Decide the time saved per run, and runs × time saved gives the effect. If a flow is turned off, the action does not run either, so the number reflects real runs, not estimates.

**Flow:** Recurrence (8:00 every morning) → Post message in a chat or channel (example of the real work) → Initialize variable (flow name) → Initialize variable_1 (minutes saved) → Current time → Convert time zone → Create item (log the run)

**List to prepare: 自動化ログ (automation log)**

| Column (display name) | Type | Note |
|---|---|---|
| タイトル (Title) | Single line of text | Flow name |
| 実行日時 (Run time) | Single line of text | Japan time, `yyyy/MM/dd HH:mm` |
| 削減分 (Minutes saved) | Number | Minutes saved per run |

**After importing:** set the recipient of Post message in a chat or channel to yourself; in Create item, set your site address and pick the list 自動化ログ again. To report the total, connect Power BI to the list and sum 削減分.

### 2. Send a URL after the session (KimamaKit2SendSample)

**Idea:** After watching the recording, attendees answer the survey and automatically receive a link to the sample flows. They do not build anything; they just import the ZIP they receive.

**Flow:** When a new response is submitted → Get response details → Send an email (V2) (to the respondent) → the same run log as in 1

**After importing:** pick your own survey in the Form ID of the trigger and of Get response details; change the link in the email body to the sample you want to share; set the form to record names (to get the respondent's email address).

### 3. Meeting-cost bot (KimamaKit3MeetingCost)

**Idea:** When a meeting is created, estimate its cost from attendees × duration × hourly rate and tell the organizer in Teams. The goal is not a precise number but a prompt to rethink the size and length of the meeting.

**Flow:** When a new event is created (V3) → Compose (required attendees) → Compose_1 (optional attendees) → Compose_2 (total, +1 for the organizer) → Compose_3 (minutes) → Initialize variable (hourly rate) → Compose_4 (cost) → Post message in a chat or channel (to the organizer)

**Expression notes:**
- Required attendees come as a `;`-separated string that also ends with `;`, so subtract 1 from the number of `split` items.
- With no optional attendees the value is an empty string.
- The organizer is not in the attendee list, so add 1 to the total.
- Minutes = difference of `ticks()` divided by 600000000.

**After importing:** pick your calendar in the trigger. The hourly rate in Initialize variable (5000 by default) is a placeholder.

### 4. Automating workshop operations (KimamaKit4KozaOps)

**Idea:** The admin work of running a workshop (registration, notices, reminders, surveys, badges) is split into flows that act on the state of SharePoint lists. The instructor only registers the date and URLs in the list and approves sending.

| Flow | Trigger | What it does |
|---|---|---|
| 4-1 Registration | When a new response is submitted (registration form) | Checks for duplicates with a registration key; if new, registers and sends a confirmation |
| 4-2 Day-before reminder | Recurrence (9:00 every morning) | For sessions held tomorrow, with a URL and not yet sent, sends the join URL to registrants |
| 4-3 Survey invitation | Recurrence (10:00 every morning) | For sessions that were held, approved, have a URL and are not yet sent, sends the survey to registrants |
| 4-4 Attendance badge | When a new response is submitted (survey) | Sends the badge email, making sure nobody gets the same badge twice |

**When to send:** "send after the date passes" alone would send surveys for postponed sessions or notices with an empty URL. The flows combine state (held, approved, URL, already sent) and record "sent" and the time after sending.

**No duplicates:** a registration key joins the session name and the lowercased email address, and the flow looks for the same key before registering. Badges use "badge type + email address" the same way.

**Dates:** tomorrow's date is not built with an expression but with Current time → Add to time (1 day) → Convert time zone (Japan time, `yyyy-MM-dd`). The session date is also converted to a Japan-time date before comparing.

**Lists to prepare**

講座スケジュール (Session schedule)

| Column (display name) | Internal name | Type |
|---|---|---|
| タイトル | Title | Single line of text (session name) |
| 開催日時 | SessionDate | Date and time |
| 状態 | Status | Choice (開催予定 planned / 開催済み held / 中止 canceled) |
| 配信の承認 | Approved | Yes/No |
| Teams URL | TeamsUrl | Single line of text |
| アンケートURL | SurveyUrl | Single line of text |
| リマインド送信済み | ReminderSent | Yes/No |
| 案内送信済み | Sent | Yes/No |
| 送信日時 | SentAt | Date and time |

出席管理 (Attendance)

| Column (display name) | Internal name | Type |
|---|---|---|
| タイトル | Title | Single line of text (email address) |
| 申込キー | RegKey | Single line of text |
| 講座名 | Session | Single line of text |

バッジ獲得状況 (Badges)

| Column (display name) | Internal name | Type |
|---|---|---|
| タイトル | Title | Single line of text (email address) |
| 授与キー | AwardKey | Single line of text |

Create each column first with its English internal name, then rename the display name to Japanese. The flows refer to columns by internal name.

**After importing:** in every SharePoint action, pick your site and list again; pick your own forms in the triggers and Get response details of 4-1 and 4-4; in 4-1, replace the placeholder "ここで「講座名」の質問を選ぶ" in Compose with the form question 講座名 from dynamic content; in 4-4, change the badge image URL in the email body to your own image.

### Notes

- These are samples. Before real use, test them with a test recipient.
- Emails really go to respondents and registrants, so be careful with recipients while testing.
- Turn Recurrence flows off again when you finish testing.
- Screens and field names are as of October 2026. For the latest, see [Microsoft Learn](https://learn.microsoft.com/power-automate/).
