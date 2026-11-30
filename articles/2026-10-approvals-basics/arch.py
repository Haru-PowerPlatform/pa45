#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Post 4987（承認コネクタの基本）の冒頭に置く構成図（MS公式アイコン入り）。

2026-11-28 はる依頼（司令塔経由）「最初の導入にアーキテクチャ図、Microsoft の公式アイコンを使う」。
お手本＝Post 3124（copilot-studio-new-workflow）・Post 2670（a2a）。部品＝articles/_archkit.py。
図に書くのは記事本文にある事実だけ。
  python arch.py   … assets/arch.png を作る（差し込みは build_article.py）
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from _archkit import render  # noqa: E402

SPEC = {
    "title": "この記事で見る承認フローの構成",
    "accent": "#0B6BCB",
    "nodes": [
        {"icon": "forms", "role": "きっかけ（トリガー）", "name": "申請が届く",
         "sub": ["Forms の回答", "SharePoint の項目 など"]},
        {"icon": "approvals", "role": "記事の中心", "name": "開始して\n承認を待機",
         "sub": ["種類を選ぶ", "返事まで待つ"], "highlight": True},
        {"icon": "teams", "role": "承認者に届く", "name": "承認者",
         "sub": ["Teams・メール", "承認センター"]},
        {"icon": "flow", "role": "結果で分ける", "name": "条件",
         "sub": ["承認：通知する", "却下：理由を返す"]},
    ],
    "edges": ["申請の中身", "依頼を送る", "結果"],
    "notes": ["標準コネクタ（Standard approvals）", "記録は Dataverse", "1回の実行は30日まで"],
    "notes_label": "前提",
}

if __name__ == "__main__":
    out = HERE / "assets" / "arch.png"
    out.parent.mkdir(exist_ok=True)
    render(SPEC, out)
    print(out)
