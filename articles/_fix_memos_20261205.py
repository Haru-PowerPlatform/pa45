"""公開記事に残っていた執筆メモを消す（2026-12-05 はる指示「後から書くみたいな部分が残っている 消して ほかの記事もチェックして」）。
_fix_memos.py（2026-11-05）と同じ型。対象は WP の全投稿を「あとで書く／★スクショ／要確認」で洗い出した結果のうち公開済みの記事。
status は触らない（content だけ更新）。直す前の本文は _shots/backup に保存。

python articles/_fix_memos_20261205.py          # 下見（WPは触らない）
python articles/_fix_memos_20261205.py --push   # 反映
"""
import re, sys, time
from pathlib import Path
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _shots  # noqa: E402

# 段落まるごとの「★スクショ…」と、行末に付いた「★スクショ…」
SHOT_P = (re.compile(r"<p>(?:<strong>)?★スクショ[^<]*(?:</strong>)?</p>\r?\n?"), "")
SHOT_TAIL = (re.compile(r"\r?\n★スクショ：[^<\r\n]*(</li>|</p>)"), r"\1")
TODO_BOX = re.compile(r"<!-- wp:paragraph -->\r?\n<p style=\"background:#fff8e1;[^\"]*\">&#x270d;&#xfe0f; <strong>あとで書く</strong>：.*?</p>\r?\n<!-- /wp:paragraph -->\r?\n\r?\n", re.S)

FIX = {
    2466: [(TODO_BOX, "", 2)],
    952: [SHOT_P + (5,)],
    466: [SHOT_P + (1,), SHOT_TAIL + (1,), (re.compile(r"\s*★ここでスクショを入れるとわかりやすい</p>"), "</p>", 1)],
    445: [SHOT_P + (2,), SHOT_TAIL + (1,), ("<h3>サンプルフロー（スクショ位置）</h3>", "<h3>サンプルフロー</h3>", 1)],
    443: [("<h3>サンプルフロー（スクショ位置）</h3>", "<h3>サンプルフロー</h3>", 1), SHOT_TAIL + (3,)],
    820: [(re.compile(r"フロー全体図（★スクショ位置）\s*<em>図解指示：[^<]*</em>\s*"), "", 1),
          (re.compile(r"\n*<em>図解指示：[^<]*</em>"), "", 1)],
    569: [SHOT_P + (2,), SHOT_TAIL + (4,),
          ("<p>★ここにPower Automateのフロー全体スクショを入れる\n（トリガー → 承認 → 条件分岐 → Teams通知）</p>","<p>トリガー → 承認 → 条件分岐 → Teams通知</p>", 1)],
    5024: [("（要確認）", "", 2)],
}

LEFT = re.compile(r"★|スクショ位置|図解指示|あとで書く|要確認|記事作成中|X投稿案")


def apply(pid, raw):
    for old, new, want in FIX[pid]:
        n = len(old.findall(raw)) if hasattr(old, "findall") else raw.count(old)
        if n != want:
            raise SystemExit(f"[{pid}] 置き換え対象が {n} 件（想定 {want}）: {getattr(old, 'pattern', old)[:70]!r}")
        raw = old.sub(new, raw) if hasattr(old, "sub") else raw.replace(old, new)
    return raw


def visible(html):
    t = re.sub(r"<(style|script)\b.*?</\1>", "", html, flags=re.S)
    return re.sub(r"<[^>]+>", "", t)


def main():
    wp, auth = _shots._env()
    push = "--push" in sys.argv
    bk = _shots.DIR / "backup"
    bk.mkdir(parents=True, exist_ok=True)
    for pid in FIX:
        j = requests.get(f"{wp}/wp-json/wp/v2/posts/{pid}", params={"context": "edit"}, auth=auth, timeout=60).json()
        raw = j["content"]["raw"]
        new = apply(pid, raw)
        left = sorted(set(LEFT.findall(visible(new))))
        print(f"{pid} ({j['status']}): {len(raw) - len(new)}文字削除 | 残り: {left or 'なし'}")
        if push:
            (bk / f"{pid}-memos-{time.strftime('%Y%m%d-%H%M%S')}.html").write_text(raw, encoding="utf-8")
            r = requests.post(f"{wp}/wp-json/wp/v2/posts/{pid}", auth=auth, json={"content": new}, timeout=120)
            r.raise_for_status()
            print("  UPDATED status:", r.json()["status"])


if __name__ == "__main__":
    main()
