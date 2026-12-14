"""
PA45 サイト全体の OGP画像ジェネレーター（1200x630・2x で書き出し）

2026-11-30 はる指示で、automate136 のブログ記事のアイキャッチと同じ型にそろえた
（白地・グラデーションの枠・中央のピル・1行目＋大きい2行目・区切り線・下の一言・右下に はる バッジ）。
描画は articles/_eyecatch_kit.py の render() をそのまま使う。色はブログのカテゴリ色から選ぶ。
文言は実績を誇らない控えめな書き方（「全部」「全振り」「大丈夫」などは使わない）。

数字は data/insights.json から読むので、新しい回を取り込んで build-insights.py を
回したあとに再実行すれば、カードの数字も自動で最新になる。

使い方:
  python scripts/build-insights.py
  python scripts/make-insight-ogp.py                 # 全部
  python scripts/make-insight-ogp.py numbers videos  # 指定した分だけ
  python scripts/make-insight-ogp.py ab730-01        # AB-730 勉強会 第1回（data/surveys/ab730-01.json）
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "insights.json"
# 見本だけ別の場所に出すときは 環境変数 OGP_OUT_DIR に出力先を入れる（未指定なら assets/ogp）
OUT_DIR = Path(__import__("os").environ.get("OGP_OUT_DIR") or (ROOT / "assets" / "ogp"))

sys.path.insert(0, str(ROOT / "articles"))
from _eyecatch_kit import THEMES as KIT_THEMES, AVATAR, CHROME  # noqa: E402

# 製品名を大きく出す（2026-12-01 はる指摘「Copilot とか Power Automate であることが分かりにくい。もっと大きく製品名を」）。
# ブログ記事と共用の _eyecatch_kit.py は変えず、色とアバターだけ借りて、ここで製品名の帯を足した型を描く。
ICONS = ROOT / "assets" / "x" / "pptx" / "_assets" / "icons"
PRODUCTS = {
    "pa":  ("Power Automate", ICONS / "pa_logo.png"),
    "both": ("Power Automate &amp; Copilot", ICONS / "pa_logo.png"),
    "m365": ("Microsoft 365 Copilot", ICONS / "ms" / "copilot.png"),
    "cs":  ("Copilot Studio", ICONS / "ms" / "copilotstudio.png"),
}

TPL = """<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box;}html,body{overflow:hidden;width:1200px;height:630px;background:%(bg)s;}
body{font-family:'Noto Sans JP','BIZ UDPGothic','Yu Gothic UI','Meiryo',sans-serif;}
.frame{position:absolute;left:18px;top:18px;width:1164px;height:594px;border-radius:30px;padding:5px;
  background:linear-gradient(135deg,%(g1)s,%(g2)s);box-shadow:0 6px 24px rgba(40,40,80,.10);}
.card{width:100%%;height:100%%;border-radius:25px;background:#fff;position:relative;text-align:center;overflow:hidden;}
.prod{position:absolute;left:0;right:0;top:0;height:132px;display:flex;align-items:center;justify-content:center;gap:22px;
  background:linear-gradient(90deg,%(g1)s,%(g2)s);}
.prod img{width:84px;height:84px;object-fit:contain;background:#fff;border-radius:20px;padding:9px;box-shadow:0 4px 14px rgba(0,0,0,.18);}
.prod span{color:#fff;font-weight:900;font-size:64px;letter-spacing:.5px;text-shadow:0 2px 6px rgba(0,0,0,.18);white-space:nowrap;}
.pill{position:absolute;left:50%%;top:158px;transform:translateX(-50%%);white-space:nowrap;padding:7px 28px;border-radius:999px;
  background:%(badgebg)s;border:2px solid %(badgebd)s;color:%(badgec)s;font-weight:900;font-size:28px;}
.l1{position:absolute;left:0;right:0;top:232px;color:#334155;font-weight:900;font-size:40px;}
.l2{position:absolute;left:0;right:0;top:288px;color:#1e293b;font-weight:900;font-size:80px;line-height:1.1;white-space:nowrap;}
.l2 b{color:%(hl)s;}
.bar{position:absolute;left:50%%;top:404px;transform:translateX(-50%%);width:120px;height:6px;border-radius:3px;background:linear-gradient(90deg,%(g1)s,%(g2)s);}
.sub{position:absolute;left:0;right:0;top:434px;color:#475569;font-weight:800;font-size:32px;}
.badge{position:absolute;right:30px;bottom:18px;display:flex;align-items:center;gap:12px;}
.badge span{background:%(badgebg)s;border:2px solid %(badgebd)s;color:%(badgec)s;font-weight:900;font-size:22px;padding:6px 16px;border-radius:999px;}
.badge img{width:78px;height:78px;border-radius:50%%;object-fit:cover;border:4px solid #fff;box-shadow:0 4px 14px rgba(0,0,0,.18);}
</style></head><body><div class="frame"><div class="card">
<div class="prod"><img src="data:image/png;base64,%(icon)s"><span>%(pname)s</span></div>
<div class="pill">%(p)s</div><div class="l1">%(t1)s</div><div class="l2">%(t2)s</div><div class="bar"></div><div class="sub">%(s)s</div>
<div class="badge"><span>%(badge)s</span><img src="data:image/png;base64,%(ava)s"></div>
</div></div></body></html>"""


def render_card(category, pill, line1, line2, sub, out_png, product="pa"):
    import base64, subprocess
    th = KIT_THEMES[category]
    pname, icon = PRODUCTS[product]
    html = TPL % dict(th, p=pill, t1=line1, t2=line2, s=sub, pname=pname,
                      icon=base64.b64encode(icon.read_bytes()).decode(),
                      ava=base64.b64encode(AVATAR.read_bytes()).decode())
    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_png.with_suffix(".tmp.html")
    tmp.write_text(html, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,630",
                    "--force-device-scale-factor=2", f"--screenshot={out_png}", "file:///" + str(tmp).replace("\\", "/")],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp.unlink(missing_ok=True)
    return out_png

# ブログのカテゴリ色（_eyecatch_kit.THEMES のキー）
ORANGE, INDIGO, BLUE, GREEN = 77, 93, 76, 78


def build_specs(d):
    s = d["summary"]
    det = {r["label"]: r for r in d["can_do_detail"]}
    meaning = det["今日のアクションの意味が分かった"]["rate"]
    use = det["今日のアクションを自分で使えるようになった"]["rate"]
    t = d["time_preference_pcts"]
    slot = t[d["time_preference"][0][0]]
    n, pt, rt = s["sessions"], f'{int(s["participants_total"]):,}', s["responses_total"]
    und, usef = f'{float(s["understanding_avg"]):.1f}', f'{float(s["usefulness_avg"]):.1f}'
    vid = s["archive_videos"]

    # cat, pill, line1, line2（<b>…</b> が色つき・全角10〜12字まで）, sub
    return {
        "numbers": dict(out="insights-numbers.png", cat=ORANGE,
                        pill=f"PA45 第1回〜第{n}回のデータ",
                        l1=f"毎週木曜45分のハンズオンを{n}回",
                        l2="数字で見る<b>PA45</b>",
                        sub=f"のべ{pt}名｜理解できた {und}%｜役立ちそう {usef}%"),
        "can-do": dict(out="insights-can-do.png", cat=ORANGE,
                       pill="アンケート｜できるようになったこと",
                       l1="45分で、どこまで届いたか",
                       l2=f"意味が分かった <b>{meaning}%</b>",
                       sub=f"自分で使えるようになった {use}%｜回答{rt}件から"),
        "voices": dict(out="insights-voices.png", cat=ORANGE,
                       pill="参加者の声",
                       l1="JSON・式・実行履歴",
                       l2="苦手だった方の<b>声</b>",
                       sub=f"アンケート{rt}件から、そのまま載せています"),
        "design": dict(out="insights-design.png", cat=ORANGE,
                       pill="時間の設計",
                       l1=f"希望の時間帯は {round(float(slot))}% が 20:15〜21:00",
                       l2="なぜ<b>45分・木曜20:15</b>",
                       sub="開催の時間は、アンケートをもとに決めています"),

        # ───── サイト各ページのカード ─────
        "top": dict(out="og-top.png", cat=ORANGE, product="both",
                    pill="講座・資料・録画・参加した方の声",
                    l1="専門家じゃない",
                    l2="私たちの<b>自動化</b>",
                    sub="45分で、ひとつできる。ひとりも置いていかない"),
        "survey": dict(out="og-survey.png", cat=INDIGO,
                       pill="参加者アンケート",
                       l1="理解度・役立ち度と、コメントの原文",
                       l2="毎回の結果を<b>公開</b>",
                       sub="「少し難しかった」という声も残しています"),
        "videos": dict(out="og-videos.png", cat=BLUE,
                       pill="録画アーカイブ",
                       l1=f"{vid}本・テーマで絞って見られます",
                       l2="過去回の<b>録画</b>",
                       sub="登録なしで、必要な回だけ再生できます"),
        "sessions": dict(out="og-sessions.png", cat=ORANGE,
                         pill="毎週木曜 20:15｜参加無料",
                         l1="Power Automateをさわったことがない方へ",
                         l2="45分、一緒に<b>手を動かす</b>",
                         sub="初めての方も、見るだけの方も参加できます"),
        "slides": dict(out="og-slides.png", cat=BLUE,
                       pill="解説スライド",
                       l1="当日追いつけなくても、あとから同じ手順で",
                       l2=f"全{n}回の<b>スライド</b>",
                       sub="登録なしで見られます｜録画とあわせて"),
        "achievements": dict(out="og-achievements.png", cat=ORANGE,
                             pill="活動の記録",
                             l1="開催・アンケート・登壇・記事",
                             l2="PA45の<b>これまで</b>",
                             sub=f"{n}回・のべ{pt}名・アンケート{rt}件"),
        "talks": dict(out="og-talks.png", cat=GREEN,
                      pill="登壇・LT資料",
                      l1="勉強会でお話しした資料です",
                      l2="<b>LT資料</b>を置いています",
                      sub="なんでもCopilot・広島のPower Platform勉強会"),
        "method": dict(out="og-method.png", cat=INDIGO,
                       pill="講座の設計",
                       l1="詰め込まないほうが、あとで手が動く",
                       l2="<b>1回1テーマ</b>の理由",
                       sub="なぜ45分か、なぜ1回1つか"),
        "start-here": dict(out="og-start-here.png", cat=GREEN,
                           pill="はじめての方へ",
                           l1="用意するもの・当日の流れ・戻り方",
                           l2="初参加<b>ガイド</b>",
                           sub="カメラとマイクはオフのまま参加できます"),
    }


M365 = 96  # AB-730 勉強会（M365 Copilot の青緑。PA45 のオレンジと分ける）


def build_ab730_specs():
    """AB-730 勉強会の回別アンケート（data/surveys/ab730-NN.json）のカード。
    PA45 の集計（insights.json）とは混ぜない。結果ページ achievements/insights/ab730-NN.html の OGP にも使う。"""
    out = {}
    for f in sorted((ROOT / "data" / "surveys").glob("ab730-*.json")):
        sv = json.loads(f.read_text(encoding="utf-8"))
        n, res = sv["round"], sv["total_responses"]
        und, use = sv["understanding"]["pct"], sv["usefulness"]["pct"]
        out[f"ab730-{n:02d}"] = dict(out=f"ab730-{n:02d}-survey.png", cat=M365, product="m365",
                                    pill=f"AB-730 勉強会 第{n}回 アンケート結果",
                                    l1=f"回答{res}件、ありがとうございました",
                                    l2=f"理解しやすかった <b>{und}%</b>",
                                    sub=f"役立ちそう {use}%｜★5段階の平均を％にした値")
    return out


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    specs = build_specs(d)
    specs.update(build_ab730_specs())
    wanted = sys.argv[1:] or list(specs)
    for key in wanted:
        if key not in specs:
            print(f"[SKIP] 不明なキー: {key}（{', '.join(specs)}）")
            continue
        sp = specs[key]
        out = render_card(sp["cat"], sp["pill"], sp["l1"], sp["l2"], sp["sub"], OUT_DIR / sp["out"],
                          product=sp.get("product", "pa"))
        print(f"[OK] {out}")


if __name__ == "__main__":
    main()
