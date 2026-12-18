# Translating PA45 materials into English

PA45 is a free weekly 45-minute online hands-on workshop that teaches Power Automate to Japanese
business users with no IT background. Each session has a slide deck (`slides/vol-NN/index.html`) and,
from session 22, a step-by-step hands-on guide (`handson.html`). We are adding English versions
next to the Japanese files. `scripts/i18n/html_i18n.py` pulls every piece of Japanese text out of an
HTML file into `scripts/i18n/work/<name>.ja.json`. A translator writes `<name>.en.json`, and the
script puts the English back in the same places, so the layout, images and copy buttons stay as they are.

## Input and output

`<name>.ja.json` = `{"file": ..., "segments": [{"id": "1", "kind": "text", "ja": "..."}, ...]}`

Write `<name>.en.json` = one JSON object `{"1": "English ...", "2": "...", ...}` with **every id**.
Write it as UTF-8 JSON (escape `"` and `\` properly; newlines as `\n`). Don't add other keys.

Kinds:
- `text` — text inside one block element, **with its inline tags** (`<b>`, `<span class="k">`, `<code>`, `<br>`, `<a href>` …).
  Keep **every tag exactly as written** (same attributes, same count). You may move tags to fit English word
  order, but don't add, drop or edit any tag. Keep HTML entities (`&nbsp;`, `&amp;`, `&lt;` …) and emoji.
  Keep newlines/indentation roughly as they are (they do not show).
- `attr` — an attribute value (`alt`, `title`, `aria-label`, `placeholder`, `<meta content>`). Plain text, no tags.
- `js` — the inside of a JavaScript string literal; `quote` says which quote delimits it (`'`, `"` or a backtick).
  Never put an unescaped copy of that quote in your English (for `'` write "don't" as `do not` or `\'`).
  Keep `${...}` placeholders and any HTML tags inside exactly.
- `pre` — the content of a `<pre>` block (things people copy and paste: prompts for Copilot, expressions, JSON, URLs).
  Translate natural-language prompts and messages; leave code, expressions, JSON keys, URLs and anything a flow
  depends on unchanged (see "Names that must stay Japanese").

## How to translate

- Plain, friendly, direct English for business users. Short sentences. The slides have fixed-size boxes
  (1280×720), so **keep English about as short as the Japanese looks on screen** — a 20-character Japanese
  title should become roughly 30–45 English characters, not 80. Drop filler, use imperatives in steps.
- Meaning over word-for-word. Don't add explanations that are not there.
- `第N回` → `Session N`. `PA45 第36回` → `PA45 Session 36`. `第1〜15回` → `Sessions 1–15`.
- `ハンズオン手順` / `手順書` → `Hands-on guide`. `資料` → `Materials`. `スライド` → `Slides`. `目次` → `Contents`.
- `専門家じゃない私たちの自動化` (site name) → `Automation for Us Non-Experts`.
- `報連相` → `report/update/consult (hō-ren-sō)` the first time, then `check-ins`.
- Dates: `2026/11/19（木）` → `Thu, Nov 19, 2026`. `20:00〜20:45` stays. `分` → `min`.
- Fictional people (山田太郎, 佐藤花子 …) → romanize in prose: `Taro Yamada`, `Hanako Sato`.
  But if the name is data that appears in a screenshot or sample file, keep it as written.

### Power Automate UI names
The screenshots show the **Japanese** Power Automate / Microsoft 365 UI. When the text quotes a UI label
(button, menu, action, trigger, field name), keep the Japanese label and add the English UI name in parentheses
the way the English UI shows it, e.g.:
- 「保存」 → 「保存」 (Save)
- 「表内に存在する行を一覧表示」 → 「表内に存在する行を一覧表示」 (List rows present in a table)
- 「項目の作成」 → 「項目の作成」 (Create item)
- 「手動でトリガー」/「フローを手動でトリガーする」 → (Manually trigger a flow)
- 「新しいステップ」 (New step), 「アクションの追加」 (Add an action), 「動的コンテンツ」 (dynamic content),
  「式」 (expression / fx), 「テスト」 (Test), 「マイフロー」 (My flows), 「ソリューション」 (Solutions),
  「インポート」 (Import), 「接続」 (Connection), 「条件」 (Condition), 「For each」/「Apply to each」 (keep),
  「作成」 (Compose — the data operation), 「変数を初期化する」 (Initialize variable),
  「チャットまたはチャネルにメッセージを投稿する」 (Post message in a chat or channel),
  「メールの送信 (V2)」 (Send an email (V2)), 「アダプティブ カードを投稿して応答を待機する」
  (Post adaptive card and wait for a response), 「繰り返し」 (Recurrence), 「詳細オプション」 (Advanced parameters).
If you are not sure of the exact English UI name, give a natural English gloss. Use the parentheses only for
on-screen labels, not for every noun. In tight places (TOC, chips, buttons, SVG labels) it is fine to give
**only the English** name when the Japanese label is not needed to find anything on screen.
General concepts are plain English: トリガー trigger, アクション action, フロー flow, コネクタ connector,
リスト list, 列 column, 式 expression.

### Names that must stay Japanese
The downloadable flow ZIPs and sample Excel files are in Japanese and are **not** translated. So keep these
exactly as written (you may add an English gloss in parentheses once, e.g. `「研修の受講者」 (Training attendees)`):
SharePoint list names, column names, Excel file/table/sheet names, folder names, Teams team/channel names,
flow names, form question titles, sample data values, and anything inside an expression or JSON that a flow reads.
In `<code>` that contains an expression, change nothing.

## Must not appear
No real company names, no employer, no internal data, and never the word "MVP". Microsoft product names are fine.

## Check before you finish
For each file: valid JSON, every id present, tags in `text` segments identical as a multiset to the Japanese,
`js` segments keep `${...}` and don't break the quote. Then run
`python scripts/i18n/html_i18n.py check <file>` (e.g. `check slides/vol-36/handson.html`) and fix every problem it lists. Applying is done by the coordinator — you only write the .en.json files. Do not edit any HTML, do not run git.
