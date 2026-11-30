#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Post 5058（承認の進み具合を台帳に書く）の冒頭に置く構成図（MS公式アイコン入り）。
2026-11-28 はる依頼（司令塔経由）。部品＝articles/_archkit.py。図に書くのは記事本文にある事実だけ。
  python arch.py   … assets/arch.png を作る（差し込みは build_article.py）
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from _archkit import render  # noqa: E402

SPEC = {
    "title": "この記事で組むフローの構成",
    "accent": "#0B6BCB",
    "nodes": [
        {"icon": "sharepoint", "role": "きっかけ（トリガー）", "name": "申請台帳に\n申請が登録",
         "sub": ["項目が作成されたとき"]},
        {"icon": "approvals", "role": "送るだけ", "name": "承認を作成",
         "sub": ["返事は待たない"]},
        {"icon": "sharepoint", "role": "記事の中心", "name": "台帳に書く",
         "sub": ["状態＝承認待ち", "承認者・依頼日時"], "highlight": True},
        {"icon": "approvals", "role": "返事を待つ", "name": "承認を待機",
         "sub": ["承認 ID で待つ"]},
    ],
    "edges": ["件名と承認者", "承認 ID", "次へ"],
    "back": "返事が来たら 結果・完了日時・コメントを同じ行に書く（タイムアウトなら 期限切れ）",
    "notes": ["標準コネクタだけ", "1回の実行は30日まで", "承認待ちビューで古い順に並べる"],
    "notes_label": "前提",
}

if __name__ == "__main__":
    out = HERE / "assets" / "arch.png"
    out.parent.mkdir(exist_ok=True)
    render(SPEC, out)
    print(out)
