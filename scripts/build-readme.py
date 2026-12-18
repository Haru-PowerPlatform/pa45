"""README.md（リポジトリの表紙）と flows/README.md・slides/README.md を data/ から冪等に生成する。

GitHub でリポジトリを開いた人が、何が公開されていて誰の役に立つのかを
最初の画面で把握できるようにするためのもの。数字はすべて data/ から取り直す。

入力：
  data/insights.json                … 開催回数・参加者・アンケート（build-insights.py の出力）
  data/config/links-index.json      … 各回のタイトル（参加者が得られることを書いた版）と英語のタイトル（title_en / desc_en）
  data/config/activities-en.json    … 活動記録の英語表記（英語版の表で使う。無い活動は日本語のまま）
  data/config/upcoming-event.json   … 次回
  data/activities/*.json            … 講座以外のコミュニティ活動
  git ls-files                      … 実際に公開されているフローZIP・スライド
  slides/index.html                 … 技術Tipsスライドの枚数

⚠ 公開リポジトリ。社名・申請関係の語・個人情報を出さない。
⚠ 生成物なので README.md を直接編集しない。文言はこのスクリプトを直す。
⚠ README は日英併記。日本語の各章と同じ内容の英語版（English version）を後半に出す。日本語を直したら英語も直す。
"""
from __future__ import annotations

import datetime as dt
import glob
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://haru-powerplatform.github.io/pa45"
CONNPASS_GROUP = "https://powerautomate-create.connpass.com/"
BLOG = "https://www.automate136.com/"
X_URL = "https://x.com/isamu_Automate"

# 講座以外の活動として README に載せる type と、載せない id
EXTERNAL_TYPES = {"Event", "Support", "Feedback"}
SKIP_IDS = {"2025-11-15-ppec-itsukushima"}  # 公開URLの証跡が無い
# 活動レコードにあるが、開くと404になるリンク（2026-09-15に確認）。記事が公開されたら外す
DEAD_LINKS = {"https://www.automate136.com/ippo-fumidasete-tv-ep25/"}


def load(path: str):
    with open(ROOT / path, encoding="utf-8") as f:
        return json.load(f)


def tracked(prefix: str) -> list[str]:
    out = subprocess.run(
        ["git", "-c", "core.quotepath=false", "ls-files", prefix],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    return [l for l in out.splitlines() if l]


def md_escape(s: str) -> str:
    return s.replace("|", "｜").replace("\n", " ").strip()


def fmt_date(iso: str) -> str:
    return iso.replace("-", "/")


def write_if_changed(path: Path, text: str) -> None:
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old == text:
        print(f"  変更なし: {path.relative_to(ROOT)}")
        return
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"  更新: {path.relative_to(ROOT)}")


# ───────── データ収集 ─────────
ins = load("data/insights.json")
summ = ins["summary"]
sessions = sorted(ins["sessions"], key=lambda r: r["vol"])

titles = {r["vol"]: r for r in load("data/config/links-index.json")}

flow_zips: dict[int, list[str]] = {}
for p in tracked("flows"):
    m = re.match(r"flows/vol-(\d+)/[^/]+\.zip$", p)
    if m:
        flow_zips.setdefault(int(m.group(1)), []).append(p)

slide_vols = {int(m.group(1)) for p in tracked("slides")
              if (m := re.match(r"slides/vol-(\d+)/index\.html$", p))}
en_vols = {int(m.group(1)) for p in tracked("slides")
           if (m := re.match(r"slides/vol-(\d+)/index\.en\.html$", p))}
en_guides = {int(m.group(1)) for p in tracked("slides")
             if (m := re.match(r"slides/vol-(\d+)/handson\.en\.html$", p))}
hub_vols = {int(m.group(1)) for p in tracked("slides")
            if (m := re.match(r"slides/vol-(\d+)/links\.html$", p))}
survey_vols = {int(m.group(1)) for p in tracked("achievements/insights")
               if (m := re.match(r"achievements/insights/vol-(\d+)\.html$", p))}

gallery = (ROOT / "slides/index.html").read_text(encoding="utf-8")
x_slides = gallery.count('class="x-card"')

videos = sum(1 for r in sessions if r.get("youtube"))

first5 = [r["participants"] or 0 for r in sessions[:5]]
last5 = [r["participants"] or 0 for r in sessions[-5:]]
avg = lambda xs: round(sum(xs) / max(len(xs), 1), 1)

upcoming = None
try:
    u = load("data/config/upcoming-event.json")
    if u.get("date_iso") and u["date_iso"] > summ["last_date"]:
        upcoming = u
except FileNotFoundError:
    pass

external = []
for f in sorted(glob.glob(str(ROOT / "data/activities/*.json"))):
    name = os.path.basename(f)
    if name.startswith("_") or name == "index.json":
        continue
    j = json.load(open(f, encoding="utf-8"))
    if j.get("type") not in EXTERNAL_TYPES or not j.get("public") or j.get("id") in SKIP_IDS:
        continue
    if not j.get("evidence"):
        continue
    external.append(j)
external.sort(key=lambda j: j["date"])
act_en = (load("data/config/activities-en.json") if (ROOT / "data/config/activities-en.json").exists() else {}).get("activities", {})


def session_title(r) -> str:
    t = titles.get(r["vol"], {}).get("title") or r["theme"]
    return md_escape(t)


def session_title_en(r) -> str:
    t = titles.get(r["vol"], {}).get("title_en") or titles.get(r["vol"], {}).get("title") or r["theme"]
    return md_escape(t)


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt_date_en(iso: str) -> str:
    try:
        d = dt.date.fromisoformat(iso)
    except ValueError:
        return iso
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def link(label: str, url: str | None) -> str:
    return f"[{label}]({url})" if url else "―"


def para(sink, text: str) -> None:
    """句点ごとに改行する。行末のバックスラッシュでハード改行にする（日本語の文の間に空白が入らないように）。"""
    parts = re.findall(r"[^。]+。?", text)
    for i, x in enumerate(parts):
        sink(x + ("\\" if i < len(parts) - 1 else ""))


def slide_cell(v: int, en: bool = False) -> str:
    # 第1〜11回はHTMLスライド化の前でPPTX配布。回ごとの資料ページ（links.html）へ飛ばす
    if v in slide_vols:
        if en:
            return link("Open", f"{SITE}/slides/vol-{v:02d}/index.en.html" if v in en_vols else f"{SITE}/slides/vol-{v:02d}/")
        return link("開く", f"{SITE}/slides/vol-{v:02d}/")
    if v in hub_vols:
        return link("Materials" if en else "資料", f"{SITE}/slides/vol-{v:02d}/links.html")
    return "―"


def guide_cell(v: int) -> str:
    # 英語の手順書（handson.en.html）がある回だけリンクする
    return link("Guide", f"{SITE}/slides/vol-{v:02d}/handson.en.html") if v in en_guides else "―"


# ───────── README.md ─────────
L: list[str] = []
w = L.append

w("# PA45 ― Power Automate 45分ハンズオン / 45-minute Power Automate hands-on")
w("")
w("| English | 日本語 |")
w("|---|---|")
w("| A free, weekly, 45-minute online hands-on workshop where business users with no IT background build one Power Automate flow. "
  "Slides, step-by-step guides (Japanese and English), flow ZIPs, recordings and survey results. "
  "<br>**→ [Read in English](#english)** "
  "| Power Automate を初めて触る人が、45分で1本のフローを作り終える無料の週1回オンライン講座。スライド・手順書・フローZIP・録画・アンケート結果を公開しています。"
  "<br>**→ [日本語で読む](#日本語)** |")
w("")
w("## 日本語")
w("")
w("")
para(w, "Power Automate を初めて触る人が、45分で1本のフローを作り終えるオンライン講座です。週1回、無料で開催しています。")
w("")
para(w, "講座で使ったスライド、完成したフローのZIP、録画、アンケートの集計は、このリポジトリと公開サイトですべて無料で公開しています。参加していない人でも、同じ手順をあとから再現できる形で残しています。")
w("")
w(f"[![第36回で作ったフローを動かした画面。Excelの表の行を読み取り、1行ずつSharePointのリストに登録している](slides/vol-36/assets/real-run.png)]({SITE}/slides/vol-36/handson.html)")
w("")
w("第36回で作ったフローです。Excel の表を1行ずつ読み取り、SharePoint のリストに登録します。画像を押すと、この回の手順書が開きます。")
w("")
w("| やりたいこと | 開くページ |")
w("|---|---|")
w(f"| 手順を見ながら自分で作る | [全回のスライド・資料の目次]({SITE}/slides/links.html) |")
w(f"| 完成したフローをもらって動かす | [フローのダウンロードページ]({SITE}/flows/)（取り込み方も同じページにあります） |")
w(f"| 録画で見る | [動画アーカイブ]({SITE}/videos/) |")
w(f"| 次回の講座に参加する | [connpass]({CONNPASS_GROUP}) |")
w("")
para(w, f"公開サイトの名前は[専門家じゃない私たちの自動化]({SITE}/)です。PA45 は、そのサイトで毎週開いている講座の名前です。")
w("")
w(f"運営：Haru（X [@isamu_Automate]({X_URL})／ブログ [automate136.com]({BLOG})）")
w("")
w("### 目次")
w("")
w("- [数字で見る PA45](#数字で見る-pa45)")
w("- [公開している教材](#公開している教材)")
w("- [全回の一覧](#全回の一覧)")
w("- [講座以外のコミュニティ活動](#講座以外のコミュニティ活動)")
w("- [フローZIPの使い方](#フローzipの使い方)")
w("- [利用条件（ライセンス）](#利用条件ライセンス)")
w("- [リポジトリの構成](#リポジトリの構成)")
w("- [English](#english)")
w("")

w("### 数字で見る PA45")
w("")
w(f"第{sessions[0]['vol']}回（{fmt_date(summ['first_date'])}）〜第{sessions[-1]['vol']}回（{fmt_date(summ['last_date'])}）の集計です。")
w("")
w("| 項目 | 値 |")
w("|---|---|")
w(f"| 開催回数 | {summ['sessions']}回 |")
w(f"| 延べ参加者 | {summ['participants_total']:,}名 |")
w(f"| 1回あたりの参加者 | 平均 {summ['participants_avg']}名／最多 {summ['participants_max']}名 |")
w(f"| 参加者の推移 | 第1〜5回の平均 {avg(first5)}名 → 直近5回の平均 {avg(last5)}名 |")
w(f"| アンケート回答 | {summ['responses_total']:,}件 |")
w(f"| 理解度スコア（全回平均） | {summ['understanding_avg']}% |")
w(f"| 役立ち度スコア（全回平均） | {summ['usefulness_avg']}% |")
w(f"| 録画を公開した回 | {videos}回 |")
w(f"| 公開しているフローZIP | {sum(len(v) for v in flow_zips.values())}本 |")
w(f"| 技術Tipsスライド | {x_slides}本 |")
w("")
w("- 参加者数は connpass の参加者数、スコアは各回のアンケートから集計しています（`data/insights.json`）。")
w("- 理解度スコア＝5択（とても理解できた100／理解できた75／普通50／少し難しかった25／難しかった0）の回答数による加重平均。")
w("- 役立ち度スコア＝3択（役立ちそう100／少し役立ちそう50／まだイメージがついていない0）の加重平均。")
w(f"- 回ごとの内訳と自由記述は [アンケート結果]({SITE}/achievements/insights/) にあります。")
w("")

w("### 公開している教材")
w("")
w("| 教材 | 中身 | 場所 |")
w("|---|---|---|")
w(f"| 講座スライド | 各回のHTMLスライド。ブラウザで開けば、そのまま手順を追える | [全回の目次]({SITE}/slides/links.html)／[`slides/`](slides/) |")
w(f"| フローのZIP | 講座で作ったフローの完成品。自分の環境にインポートして動きを確認できる | [ダウンロードページ]({SITE}/flows/)／[`flows/`](flows/) |")
w(f"| 録画 | 講座当日の録画（YouTube） | [動画アーカイブ]({SITE}/videos/) |")
w(f"| アンケート結果 | 回ごとの理解度・役立ち度・自由記述 | [アンケート結果]({SITE}/achievements/insights/) |")
w(f"| 技術Tipsスライド | Power Automate／Copilot Studio の小技を1テーマ1枚にまとめたスライド | [スライド一覧]({SITE}/slides/) |")
w(f"| 初参加ガイド | 参加前に用意するもの、当日の流れ | [初めての方へ]({SITE}/start-here/) |")
w(f"| 講座の設計 | 45分に収める理由、1回1テーマに絞る理由 | [PA45 Method]({SITE}/method/) |")
w(f"| 登壇資料 | 外部のコミュニティイベントで話したときのスライド | [登壇・LT資料]({SITE}/talks/) |")
w("")

w("### 全回の一覧")
w("")
if upcoming:
    w(f"次回は **第{upcoming['vol']}回 {md_escape(upcoming['theme'])}**"
      f"（{upcoming.get('date_label', fmt_date(upcoming['date_iso']))} {upcoming.get('time_range', '')}）です。"
      f"申込は [connpass]({upcoming['connpass_url']}) から。")
    w("")
w("| 回 | 開催日 | テーマ | 参加 | スライド・資料 | フロー | 録画 | アンケート | レポート |")
w("|---:|---|---|---:|:---:|:---:|:---:|:---:|:---:|")
for r in reversed(sessions):
    v = r["vol"]
    slide = slide_cell(v)
    zips = flow_zips.get(v, [])
    flow = " ".join(link("ZIP", f"{SITE}/{z}") for z in zips) if zips else "―"
    video = link("見る", r.get("youtube"))
    survey = link("結果", f"{SITE}/achievements/insights/vol-{v:02d}.html") if v in survey_vols else "―"
    report = link("記事", r.get("blog"))
    w(f"| {v} | {fmt_date(r['date'])} | {session_title(r)} | {r['participants'] or '―'}名 "
      f"| {slide} | {flow} | {video} | {survey} | {report} |")
w("")
w("「―」は、その回の公開物をまだこのリポジトリに置いていないことを表します。")
w("")

w("### 講座以外のコミュニティ活動")
w("")
w("PA45 の外で、Power Platform／Copilot のコミュニティに関わった記録です。")
w("")
EV_LABEL = {"connpass": "connpass", "event": "connpass", "blog": "レポート", "slide": "スライド",
            "talks": "登壇資料", "idea": "公開ページ", "thread": "スレッド"}


def activity_table(rows) -> None:
    w("| 日付 | 内容 | 役割 | 規模 | リンク |")
    w("|---|---|---|---|---|")
    for j in sorted(rows, key=lambda j: j["date"], reverse=True):
        ev = j.get("evidence") or {}
        links = " ／ ".join(f"[{EV_LABEL.get(k, k)}]({u})" for k, u in ev.items() if u and u not in DEAD_LINKS)
        impact = j.get("impact") or {}
        scale = md_escape(impact.get("scale", "")) or "―"
        role = j.get("role") or {"Support": "回答者", "Feedback": "報告者"}.get(j["type"])
        if not role:
            role = "ゲスト出演" if "ゲスト出演" in j["title"] else "登壇"
        role = md_escape(role)
        w(f"| {fmt_date(j['date'])} | {md_escape(j['title'])} | {role} | {scale} | {links} |")
    w("")


w("#### 登壇・運営")
w("")
activity_table([j for j in external if j["type"] == "Event"])
w("#### Microsoft への製品フィードバック")
w("")
activity_table([j for j in external if j["type"] == "Feedback"])
support = [j for j in external if j["type"] == "Support"]
w("#### Power Platform Community での回答")
w("")
w("Microsoft のコミュニティフォーラムで、Power Automate や Copilot Studio の質問に答えた記録です。")
w("")
w("<details>")
w(f"<summary>回答の一覧を開く（{len(support)}件）</summary>")
w("")
w("| 日付 | 質問の内容 | リンク |")
w("|---|---|---|")
for j in sorted(support, key=lambda j: j["date"], reverse=True):
    # 見出しと同じ「Power Platform Community で回答：」を行ごとに繰り返さない
    q = re.sub(r"^Power Platform Community で回答(?:（\d+本）)?：", "", j["title"])
    w(f"| {fmt_date(j['date'])} | {md_escape(q)} | [スレッド]({j['evidence']['thread']}) |")
w("")
w("</details>")
w("")
w(f"すべての記録は [`data/activities/`](data/activities/) に1件1ファイルで置いています。"
  f"サイト上では [活動の記録]({SITE}/achievements/) で見られます。")
w("")

w("### フローZIPの使い方")
w("")
para(w, "ZIPは Power Automate の「ソリューション」形式です。展開せずにそのままインポートします。")
w("")
w("1. [フローのダウンロードページ](" + SITE + "/flows/) から、使いたい回のZIPを保存する")
w("2. make.powerautomate.com の左メニュー「ソリューション」→「インポート」→「ソリューションのインポート」でZIPを選ぶ")
w("   - ソリューション形式にしているのは、フロー本体と接続の設定をまとめて持ち運べるため")
w("3. インポートしたフローを開き、接続が必要と表示されたアクションに自分のアカウントで接続する")
w("   - 接続は作った人のアカウントに紐づくため、インポートした側で付け直す必要がある")
w("4. 宛先やサイトなど、仮の値になっているところを自分のものに変える")
w("   - 配布しているZIPは、作った人の環境の値を仮の値に置き換えてある（宛先＝`you@example.com`、SharePoint サイト＝`https://contoso.sharepoint.com/sites/YourSite`、リストやフォームなど＝`Your…` で始まる値）")
w("   - 回ごとに変える項目は、ダウンロードページの各カードに書いてある。リストや Excel など事前に用意するものは、各回の手順書の準備の章にある")
w("5. 保存してフローをオンにし、講座スライドの手順に沿って動かす")
w("")
para(w, "組織の環境によっては、ソリューションのインポート権限が無いことがあります。その場合は環境の管理者への確認が要ります。")
w("")

w("### 利用条件（ライセンス）")
w("")
w("| 対象 | ライセンス | できること |")
w("|---|---|---|")
w("| コード（フローZIP・`scripts/`・`.github/`・サイトのCSS/JS） | [MIT License](LICENSE) | 改変・再配布・業務での利用 |")
w("| 教材（スライド・サイトの文章と図・アンケートの集計結果） | [CC BY-NC 4.0](LICENSE-CONTENT.md) | 出典を書けば、複製・改変・社内勉強会や研修での利用が可。販売は不可 |")
w("")
para(w, "いらすとやのイラスト、Microsoft 製品の画面やロゴ、参加者が書いたアンケートの自由記述は、どちらのライセンスの対象にも含めていません。詳しくは [LICENSE-CONTENT.md](LICENSE-CONTENT.md) にあります。")
w("")

w("### リポジトリの構成")
w("")
para(w, "このリポジトリは GitHub Pages で公開サイトとしてそのまま配信しています。URLを変えないため、フォルダはサイトの階層と一致させています。")
w("")
w("**講座の教材（誰でも使えるもの）**")
w("")
w("| フォルダ | 中身 |")
w("|---|---|")
w("| [`slides/`](slides/) | 各回の講座スライド（`vol-NN/`）と技術Tipsスライドの一覧 |")
w("| [`flows/`](flows/) | 各回のフローのZIP（`vol-NN/`） |")
w("| [`sessions/`](sessions/) | 次回の案内と過去回のアーカイブ |")
w("| [`videos/`](videos/) | 録画の一覧 |")
w("| [`achievements/`](achievements/) | アンケート結果と活動の記録 |")
w("| [`talks/`](talks/) | 外部イベントでの登壇資料 |")
w("| [`start-here/`](start-here/)・[`method/`](method/)・[`about/`](about/) | 初参加ガイド、講座の設計、運営者の紹介 |")
w("| [`assets/x/html/`](assets/x/html/) | 技術Tipsスライドの元HTML |")
w("")
w("**サイトを動かす仕組み**")
w("")
w("| フォルダ | 中身 |")
w("|---|---|")
w("| [`data/`](data/) | アンケート（`surveys/`）、活動記録（`activities/`）、集計結果（`insights.json`）など、サイトの数字の元データ |")
w("| [`scripts/`](scripts/) | 集計・一覧ページ・この README を生成するスクリプト |")
w("| [`.github/workflows/`](.github/workflows/) | 開催後の集計や一覧の更新を自動で回す GitHub Actions |")
w("")
w("上記以外のフォルダ（`admin/` `tools/` `sites/` `articles/` `outputs/` など）は運営者の作業用・個人用で、講座の教材には含まれません。")
w("")
# ───────── English version ─────────
EV_LABEL_EN = {"connpass": "connpass", "event": "connpass", "blog": "Report", "slide": "Slides",
               "talks": "Talk materials", "idea": "Public page", "thread": "Thread"}
ROLE_EN = {"回答者": "Answerer", "報告者": "Reporter", "登壇": "Speaker", "ゲスト出演": "Guest"}


def activity_table_en(rows) -> None:
    w("| Date | What | Role | Scale | Links |")
    w("|---|---|---|---|---|")
    for j in sorted(rows, key=lambda j: j["date"], reverse=True):
        e = act_en.get(j["id"], {})
        ev = j.get("evidence") or {}
        links = " / ".join(f"[{EV_LABEL_EN.get(k, k)}]({u})" for k, u in ev.items() if u and u not in DEAD_LINKS)
        role = e.get("role") or ROLE_EN.get(j.get("role") or "", "") or ("Answerer" if j["type"] == "Support" else "Reporter" if j["type"] == "Feedback" else "Speaker")
        scale = e.get("scale") or "―"
        w(f"| {fmt_date_en(j['date'])} | {md_escape(e.get('title') or j['title'])} | {md_escape(role)} | {md_escape(scale)} | {links} |")
    w("")


para(w, "この README は `scripts/build-readme.py` が `data/` から生成しています。数字は開催のたびに更新されます。"
        "Microsoft、Power Automate、Copilot Studio、Microsoft Teams、SharePoint は Microsoft Corporation の商標です。"
        "PA45 は個人が運営するコミュニティ講座で、Microsoft とは関係ありません。")
w("")
w("---")
w("")
w("## English")
w("")
para(w, "PA45 is a free online workshop, held every week, where people who are new to Power Automate finish building one flow in 45 minutes.")
w("")
para(w, "The slides, the finished flows as ZIP files, the recordings and the survey results are all published free of charge in this repository and on the website. "
        "They are kept in a form that lets anyone who did not attend follow the same steps later. "
        f"The sessions are taught in Japanese; slides and step-by-step guides from Session {min(en_vols) if en_vols else 12} onward also have English versions.")
w("")
w(f"[![The flow built in Session 36 running: it reads the rows of an Excel table and adds them one by one to a SharePoint list](slides/vol-36/assets/real-run.png)]({SITE}/slides/vol-36/handson.en.html)")
w("")
w("The flow from Session 36 reads an Excel table row by row and adds each row to a SharePoint list. Click the image to open the English hands-on guide for that session.")
w("")
w("| I want to… | Open |")
w("|---|---|")
w(f"| Build it myself, following the steps | [Index of all sessions' slides and materials]({SITE}/slides/links.html) (each session has an English slide deck: `slides/vol-NN/index.en.html`) |")
w(f"| Get a finished flow and run it | [Flow download page]({SITE}/flows/) (how to import is on the same page; see also [Quick start](#quick-start)) |")
w(f"| Watch a recording (Japanese) | [Video archive]({SITE}/videos/) |")
w(f"| Join the next session (Japanese) | [connpass]({CONNPASS_GROUP}) |")
w("")
para(w, f"The website is called [Automation for Us Non-Experts]({SITE}/) (専門家じゃない私たちの自動化). PA45 is the name of the weekly workshop on that site.")
w("")
w(f"Run by Haru (X [@isamu_Automate]({X_URL}) / blog [automate136.com]({BLOG}), both in Japanese)")
w("")
w("### Contents")
w("")
w("- [PA45 in numbers](#pa45-in-numbers)")
w("- [Published materials](#published-materials)")
w("- [All sessions](#all-sessions)")
w("- [Community activities beyond the workshop](#community-activities-beyond-the-workshop)")
w("- [Quick start](#quick-start)")
w("- [License](#license)")
w("- [Repository layout](#repository-layout)")
w("")

w("### PA45 in numbers")
w("")
w(f"From Session {sessions[0]['vol']} ({fmt_date_en(summ['first_date'])}) to Session {sessions[-1]['vol']} ({fmt_date_en(summ['last_date'])}).")
w("")
w("| Item | Value |")
w("|---|---|")
w(f"| Sessions held | {summ['sessions']} |")
w(f"| Total attendees | {summ['participants_total']:,} |")
w(f"| Attendees per session | average {summ['participants_avg']} / max {summ['participants_max']} |")
w(f"| Attendance trend | average {avg(first5)} in Sessions 1–5 → average {avg(last5)} in the last 5 sessions |")
w(f"| Survey responses | {summ['responses_total']:,} |")
w(f"| Understanding score (average of all sessions) | {summ['understanding_avg']}% |")
w(f"| Usefulness score (average of all sessions) | {summ['usefulness_avg']}% |")
w(f"| Sessions with a published recording | {videos} |")
w(f"| Published flow ZIPs | {sum(len(v) for v in flow_zips.values())} |")
w(f"| Tech tip slides | {x_slides} |")
w("")
w("- Attendees are the connpass attendee counts; scores come from each session's survey (`data/insights.json`).")
w("- Understanding score = weighted average of a 5-point answer (understood very well 100 / understood 75 / neutral 50 / a little difficult 25 / difficult 0).")
w("- Usefulness score = weighted average of a 3-point answer (likely useful 100 / somewhat useful 50 / can't picture it yet 0).")
w(f"- Per-session breakdowns and free-text comments (Japanese) are on the [survey results]({SITE}/achievements/insights/) page.")
w("")

w("### Published materials")
w("")
w("| Material | What it is | Where |")
w("|---|---|---|")
w(f"| Workshop slides | One HTML deck per session; open it in a browser and follow the steps. English decks: `index.en.html` | [Index of all sessions]({SITE}/slides/links.html) / [`slides/`](slides/) |")
w(f"| Hands-on guides | Step-by-step guides with a table per action (Sessions 22 onward). English guides: `handson.en.html` | [`slides/vol-NN/handson.html`](slides/) |")
w(f"| Flow ZIPs | The finished flow from each session. Import it into your own environment to see it run | [Download page]({SITE}/flows/) / [`flows/`](flows/) |")
w(f"| Recordings | Recordings of the live sessions (YouTube, Japanese) | [Video archive]({SITE}/videos/) |")
w(f"| Survey results | Understanding, usefulness and comments for each session | [Survey results]({SITE}/achievements/insights/) |")
w(f"| Tech tip slides | One-page slides, one Power Automate / Copilot Studio tip each (Japanese) | [Slide gallery]({SITE}/slides/) |")
w(f"| First-timer guide | What to prepare and how a session runs (Japanese) | [Start here]({SITE}/start-here/) |")
w(f"| Course design | Why 45 minutes and one topic per session (Japanese) | [PA45 Method]({SITE}/method/) |")
w(f"| Talk slides | Slides from talks at external community events (Japanese and English) | [Talks]({SITE}/talks/) |")
w("")

w("### All sessions")
w("")
if upcoming:
    ut = titles.get(upcoming["vol"], {}).get("title_en") or upcoming["theme"]
    w(f"Next up: **Session {upcoming['vol']}: {md_escape(ut)}** ({fmt_date_en(upcoming['date_iso'])}, "
      f"{upcoming.get('time_range', '').replace('～', '–')} JST). Register on [connpass]({upcoming['connpass_url']}).")
    w("")
w("| # | Date | Topic | Attendees | Slides | Guide | Flow | Video | Survey | Report |")
w("|---:|---|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|")
for r in reversed(sessions):
    v = r["vol"]
    zips = flow_zips.get(v, [])
    flow = " ".join(link("ZIP", f"{SITE}/{z}") for z in zips) if zips else "―"
    video = link("Watch", r.get("youtube"))
    survey = link("Results", f"{SITE}/achievements/insights/vol-{v:02d}.html") if v in survey_vols else "―"
    report = link("Post", r.get("blog"))
    w(f"| {v} | {fmt_date_en(r['date'])} | {session_title_en(r)} | {r['participants'] or '―'} "
      f"| {slide_cell(v, en=True)} | {guide_cell(v)} | {flow} | {video} | {survey} | {report} |")
w("")
w("\"―\" means that material for that session is not in this repository yet. Sessions 1–11 were taught with PowerPoint decks (Japanese), linked from each session's materials page. Recordings, survey pages and blog reports are in Japanese.")
w("")

w("### Community activities beyond the workshop")
w("")
w("Records of my involvement in the Power Platform / Copilot community outside PA45.")
w("")
w("#### Talks and event organizing")
w("")
activity_table_en([j for j in external if j["type"] == "Event"])
w("#### Product feedback to Microsoft")
w("")
activity_table_en([j for j in external if j["type"] == "Feedback"])
w("#### Answers in the Power Platform Community")
w("")
w("Questions about Power Automate, Copilot Studio and Power Apps that I answered in Microsoft's community forums.")
w("")
w("<details>")
w(f"<summary>Show all answers ({len(support)})</summary>")
w("")
w("| Date | Question | Link |")
w("|---|---|---|")
for j in sorted(support, key=lambda j: j["date"], reverse=True):
    q = act_en.get(j["id"], {}).get("title") or re.sub(r"^Power Platform Community で回答(?:（\d+本）)?：", "", j["title"])
    w(f"| {fmt_date_en(j['date'])} | {md_escape(q)} | [Thread]({j['evidence']['thread']}) |")
w("")
w("</details>")
w("")
w(f"Every record is one file in [`data/activities/`](data/activities/) (Japanese). On the website, see [Activity]({SITE}/achievements/).")
w("")

w("### Quick start")
w("")
para(w, "Every flow ZIP is a Power Automate *solution* package. Import it as is, without unzipping. "
        "The flows themselves keep their Japanese names, list names and messages, so they match the screenshots in the guides.")
w("")
w(f"1. Download a ZIP from the [flow download page]({SITE}/flows/) or the [`flows/`](flows/) folder (one folder per session, `vol-NN/`).")
w("2. In [make.powerautomate.com](https://make.powerautomate.com/), go to **Solutions** → **Import solution** and select the ZIP.")
w("   - The flows are packaged as solutions so that the flow and its connection settings travel together.")
w("3. Open the imported flow and sign in to each connection (Outlook, Teams, SharePoint, etc.) with your own account.")
w("   - Connections belong to the account that created them, so the person who imports the flow has to connect again.")
w("4. Replace the placeholder values with your own: `you@example.com` (recipients), "
  "`https://contoso.sharepoint.com/sites/YourSite` (SharePoint site), and any value starting with `Your…` "
  "(list, form, file, Teams channel, Office Script).")
w("   - Each card on the download page lists what to change for that session. Lists or Excel files to prepare are in the preparation part of each session's hands-on guide.")
w("5. Save, turn the flow on, and run it, following the session's slides or hands-on guide.")
w("")
para(w, "Your organization may not allow you to import solutions. If so, ask your environment admin.")
w("")

w("### License")
w("")
w("| What | License | You may |")
w("|---|---|---|")
w("| Code (flow ZIPs, `scripts/`, `.github/`, the site's CSS/JS) | [MIT License](LICENSE) | Modify, redistribute and use at work |")
w("| Learning materials (slides, site text and figures, aggregated survey results) | [CC BY-NC 4.0](LICENSE-CONTENT.md) | Copy, adapt and use in internal study groups or training with attribution. Selling is not allowed |")
w("")
para(w, "Illustrations from Irasutoya, screenshots and logos of Microsoft products, and attendees' free-text survey comments are not covered by either license. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md) for details.")
w("")

w("### Repository layout")
w("")
para(w, "This repository is served as the website by GitHub Pages as it is. To keep URLs stable, the folders match the site structure.")
w("")
w("**Learning materials (free for anyone to use)**")
w("")
w("| Folder | Contents |")
w("|---|---|")
w("| [`slides/`](slides/) | Workshop slides for each session (`vol-NN/`, English: `*.en.html`) and the gallery of tech tip slides |")
w("| [`flows/`](flows/) | Flow ZIPs for each session (`vol-NN/`) |")
w("| [`sessions/`](sessions/) | The next session and the archive of past sessions |")
w("| [`videos/`](videos/) | List of recordings |")
w("| [`achievements/`](achievements/) | Survey results and activity records |")
w("| [`talks/`](talks/) | Slides from talks at external events (English: `*.en.html`) |")
w("| [`start-here/`](start-here/), [`method/`](method/), [`about/`](about/) | First-timer guide, course design, about the organizer |")
w("| [`assets/x/html/`](assets/x/html/) | Source HTML of the tech tip slides |")
w("")
w("**How the site runs**")
w("")
w("| Folder | Contents |")
w("|---|---|")
w("| [`data/`](data/) | Source data for the site's numbers: surveys (`surveys/`), activity records (`activities/`), aggregates (`insights.json`) |")
w("| [`scripts/`](scripts/) | Scripts that aggregate data and generate list pages and this README. `scripts/i18n/` builds the English versions of slides and guides |")
w("| [`.github/workflows/`](.github/workflows/) | GitHub Actions that run post-session aggregation and list updates automatically |")
w("")
w("Other folders (`admin/`, `tools/`, `sites/`, `articles/`, `outputs/`, etc.) are the organizer's working or personal files and are not part of the learning materials.")
w("")
para(w, "This README is generated from `data/` by `scripts/build-readme.py`, and the numbers are updated after every session. "
        "Microsoft, Power Automate, Copilot Studio, Microsoft Teams and SharePoint are trademarks of Microsoft Corporation. "
        "PA45 is a community workshop run by an individual and is not affiliated with Microsoft.")
w("")


write_if_changed(ROOT / "README.md", "\n".join(L))


# ───────── flows/README.md ─────────
F: list[str] = []
f = F.append
f("# flows ― 講座で作ったフローのZIP / Flow ZIPs from each session")
f("")
f("- English → [Read in English](#english)")
f("- 日本語 → [日本語で読む](#日本語)")
f("")
f("## 日本語")
f("")
para(f, "PA45 の各回で作ったフローの完成品です。Power Automate の「ソリューション」形式なので、展開せずにそのままインポートできます。"
      f"手順つきのダウンロードページは {SITE}/flows/ にあります。")
f("")
f("| 回 # | テーマ / Topic | ZIP | 講座スライド / Slides |")
f("|---:|---|---|:---:|")
by_vol = {r["vol"]: r for r in sessions}
for v in sorted(flow_zips, reverse=True):
    r = by_vol.get(v)
    title = session_title(r) if r else md_escape(titles.get(v, {}).get("title", ""))
    title_en = md_escape(titles.get(v, {}).get("title_en", ""))
    if title_en:
        title += f"<br>*{title_en}*"
    zips = "<br>".join(f"[{Path(z).name}]({Path(z).relative_to('flows').as_posix()})" for z in flow_zips[v])
    slide = slide_cell(v)
    if v in en_vols:
        slide += " ／ " + link("English", f"{SITE}/slides/vol-{v:02d}/index.en.html")
    f(f"| {v} | {title} | {zips} | {slide} |")
f("")
f("- 一覧に無い回は、完成品のZIPをこのフォルダに置いていない回です。手順は各回の講座スライドにあります。")
f("- インポート後は、接続が必要と表示されたアクションに自分のアカウントで接続し直す必要があります。接続は作った人のアカウントに紐づくためです。")
f("- 宛先・SharePoint サイト・リスト・フォームなどは仮の値（`you@example.com`、`contoso.sharepoint.com`、`Your…`）に置き換えてあります。自分のものに変えてから動かしてください。")
f("- ZIPを追加・更新するときは `scripts/sanitize-flow-zip.py` で配布版にしてから置きます（作った人の環境の値を伏せるため）。")
f("- `PA45Handson_1_0_0_*.zip` は、複数回のフローを1つのソリューションにまとめた旧版のパックです。")
f("- フローZIPは [MIT License](../LICENSE) です。改変・再配布・業務での利用ができます。")
f("")
f("## English")
f("")
f(f"The finished flow from each PA45 session. Each ZIP is a Power Automate *solution* package, so import it as is, without unzipping. "
  f"The download page with import steps is {SITE}/flows/.")
f("")
f("- Sessions not in the table have no finished ZIP in this folder; the steps are in that session's slides.")
f("- After importing, reconnect every action that says it needs a connection, using your own account. Connections belong to the account that created them.")
f("- Recipients, SharePoint sites, lists, forms and so on are replaced with placeholders (`you@example.com`, `contoso.sharepoint.com`, `Your…`). Change them to your own before running the flow.")
f("- The flows keep their Japanese names, list names and messages (the ZIP contents are not translated), so they match the screenshots in the guides.")
f("- New or updated ZIPs are run through `scripts/sanitize-flow-zip.py` first, to hide values from the creator's environment.")
f("- `PA45Handson_1_0_0_*.zip` are older packs that bundle the flows of several sessions in one solution.")
f("- Flow ZIPs are under the [MIT License](../LICENSE): you may modify, redistribute and use them at work.")
f("")
f("この README は `scripts/build-readme.py` が生成しています。 / This README is generated by `scripts/build-readme.py`.")
f("")
write_if_changed(ROOT / "flows/README.md", "\n".join(F))


# ───────── slides/README.md ─────────
S: list[str] = []
s = S.append
s("# slides ― 講座スライド / Workshop slides")
s("")
s("- English → [Read in English](#english)")
s("- 日本語 → [日本語で読む](#日本語)")
s("")
s("## 日本語")
s("")
para(s, "PA45 の各回で使ったスライドです。1回ぶんが1つのHTMLで完結しているので、ブラウザで開けばそのまま手順を追えます。"
      f"回ごとの配布物（スライド・ZIP・アンケート）をまとめた目次は {SITE}/slides/links.html にあります。")
para(s, "第12回以降のスライドと第22回以降の手順書には英語版（`index.en.html`・`handson.en.html`）があります。")
s("")
s("| 回 # | 開催日 Date | テーマ / Topic | スライド Slides | English |")
s("|---:|---|---|:---:|:---:|")
for v in sorted(slide_vols, reverse=True):
    r = by_vol.get(v)
    if r:
        date, title = fmt_date(r["date"]), session_title(r)
    elif upcoming and upcoming["vol"] == v:
        date, title = fmt_date(upcoming["date_iso"]) + "（予定）", md_escape(upcoming["theme"])
    else:
        t = titles.get(v, {})
        date, title = fmt_date(t.get("date", "")), md_escape(t.get("title", ""))
    title_en = md_escape(titles.get(v, {}).get("title_en", ""))
    if title_en:
        title += f"<br>*{title_en}*"
    en_links = []
    if v in en_vols:
        en_links.append(link("Slides", f"{SITE}/slides/vol-{v:02d}/index.en.html"))
    if v in en_guides:
        en_links.append(link("Guide", f"{SITE}/slides/vol-{v:02d}/handson.en.html"))
    s(f"| {v} | {date} | {title} | [開く]({SITE}/slides/vol-{v:02d}/) | {' / '.join(en_links) or '―'} |")
s("")
s(f"- `index.html` は技術Tipsスライド（{x_slides}本）の一覧です。元HTMLは `assets/x/html/` にあります。")
s("- `links.html` は全回の目次です。どちらも `scripts/` のスクリプトで生成しています。")
s("- 英語版は `scripts/i18n/html_i18n.py` で、日本語版の文字だけを訳して作っています。")
s("- スライドは [CC BY-NC 4.0](../LICENSE-CONTENT.md) です。出典を書けば、社内勉強会や研修で使えます。販売は不可です。")
s("")
s("## English")
s("")
s("The slides used in each PA45 session. Each session is one self-contained HTML file: open it in a browser and follow the steps. "
  f"The index of each session's materials (slides, ZIP, survey) is {SITE}/slides/links.html.")
s("")
s("- English versions sit next to the Japanese files: `vol-NN/index.en.html` (slides, Session 12 onward) and `vol-NN/handson.en.html` "
  "(step-by-step hands-on guide, Session 22 onward). Each page has a link to switch between English and 日本語.")
s("- The screenshots show the Japanese Microsoft 365 UI, so the English pages keep the Japanese on-screen labels and add the English UI name in parentheses.")
s("- The English pages are built by `scripts/i18n/html_i18n.py`, which translates only the text of the Japanese page, so the layout, images and copy buttons are the same.")
s(f"- `index.html` is the gallery of tech tip slides ({x_slides}, Japanese); the source HTML is in `assets/x/html/`. `links.html` is the index of all sessions. Both are generated by scripts in `scripts/`.")
s("- The slides are under [CC BY-NC 4.0](../LICENSE-CONTENT.md): with attribution, you may use them in internal study groups and training. Selling is not allowed.")
s("")
s("この README は `scripts/build-readme.py` が生成しています。 / This README is generated by `scripts/build-readme.py`.")
s("")
write_if_changed(ROOT / "slides/README.md", "\n".join(S))
