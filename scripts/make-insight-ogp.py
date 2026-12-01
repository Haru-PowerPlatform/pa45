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
OUT_DIR = ROOT / "assets" / "ogp"

sys.path.insert(0, str(ROOT / "articles"))
from _eyecatch_kit import render as render_card  # noqa: E402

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
        "top": dict(out="og-top.png", cat=ORANGE,
                    pill="毎週木曜 20:15｜オンライン・無料",
                    l1="Power Automateを、さわったことがない方へ",
                    l2="<b>45分</b>ずつ、最初の一歩",
                    sub=f"これまで{n}回・のべ{pt}名の方に参加いただきました"),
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
        out[f"ab730-{n:02d}"] = dict(out=f"ab730-{n:02d}-survey.png", cat=M365,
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
        out = render_card(sp["cat"], sp["pill"], sp["l1"], sp["l2"], sp["sub"], OUT_DIR / sp["out"])
        print(f"[OK] {out}")


if __name__ == "__main__":
    main()
