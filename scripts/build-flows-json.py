"""flows/index.html（フローのダウンロードページ）が読む data/flows.json を冪等に生成する。

git に入っている flows/vol-NN/*.zip を全部拾うので、ZIP を追加すればページにも出る。
（以前は data/flows.json を手で足していて、第15回で止まっていた）

入力：
  git ls-files flows/vol-*/*.zip      … 実際に公開しているZIP
  data/config/flows-meta.json         … カードの文言の手書き分（第1〜15回）。あればこちらを優先
  data/config/links-index.json        … 各回のタイトルと説明（手書き分が無い回に使う）
  data/insights.json                  … 解説ブログのURL
  ZIPの中身                           … トリガー名・使っているサービス・取り込み後に置き換える値

⚠ 生成物なので data/flows.json を直接編集しない。文言は flows-meta.json か links-index.json を直す。
英語の併記（*_en）は flows-meta.json / links-index.json の title_en・desc_en と、このスクリプトの LABEL_EN から作る。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CONNECTORS = {
    "shared_office365": "Outlook",
    "shared_teams": "Teams",
    "shared_sharepointonline": "SharePoint",
    "shared_excelonlinebusiness": "Excel",
    "shared_microsoftforms": "Forms",
    "shared_onedriveforbusiness": "OneDrive",
    "shared_approvals": "承認",
    "shared_todo": "To Do",
    "shared_office365users": "Office 365 ユーザー",
    "shared_wordonlinebusiness": "Word",
    "shared_flowpush": "通知",
}
# 配布版ZIP（scripts/sanitize-flow-zip.py）が入れる仮の値 → 取り込んだ人が自分の値に変えるもの
REPLACE = [
    ("you@example.com", "宛先のメールアドレス"),
    ("contoso.sharepoint.com", "SharePoint サイト"),
    ("YourList", "SharePoint リスト"),
    ('"Table1"', "Excel のテーブル"),
    ("YourFormId", "フォーム"),
    ("YourFileId", "ファイル"),
    ("YourFolderId", "フォルダ"),
    ("YourTeamId", "Teams のチーム・チャネル"),
    ("YourScriptId", "Office スクリプト"),
]
# 英語表記（flows/index.html のカードに英語を併記するため）
LABEL_EN = {
    "承認": "Approvals", "Office 365 ユーザー": "Office 365 Users", "通知": "Notifications",
    "手動でトリガー": "Manually trigger a flow",
    "手動でフローをトリガーします": "Manually trigger a flow",
    "予定しているイベントが間もなく開始されるとき (V3)": "When an upcoming event is starting soon (V3)",
    "アイテムまたはファイルが修正されたとき": "When an item or a file is modified",
    "ファイルの作成時 (プロパティのみ)": "When a file is created (properties only)",
    "選択されたメッセージに対して (V2)": "For a selected message (V2)",
    "繰り返し": "Recurrence",
    "繰り返し（毎日16時に報連相カードを出す）": "Recurrence (posts the check-in card daily at 16:00)",
    "新しいメールが届いたとき (V3)": "When a new email arrives (V3)",
    "チャットでメッセージに応答があったとき": "When someone reacts to a message in chat",
    "新しい応答が送信されるとき": "When a new response is submitted",
    "宛先のメールアドレス": "Recipient email", "SharePoint サイト": "SharePoint site", "SharePoint リスト": "SharePoint list",
    "SharePoint ライブラリ": "SharePoint library", "Excel のテーブル": "Excel table", "フォーム": "Form", "ファイル": "File",
    "フォルダ": "Folder", "Teams のチーム・チャネル": "Teams team / channel", "Office スクリプト": "Office Script",
    "To Do のリスト": "To Do list",
}
COLORS = ["vol1", "vol2", "vol3", "vol4", "vol5", "vol6"]


def tracked(prefix: str) -> list[str]:
    out = subprocess.run(
        ["git", "-c", "core.quotepath=false", "ls-files", prefix],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    return [l for l in out.splitlines() if l]


def load(path: str, default=None):
    p = ROOT / path
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))


def params_to_fill(node) -> list[str]:
    """空欄のままの値と、名前が入ったままの SharePoint リストも「自分のものに変える項目」として拾う"""
    found: list[str] = []
    if isinstance(node, list):
        for x in node:
            found += params_to_fill(x)
    if not isinstance(node, dict):
        return found
    inputs = node.get("inputs")
    pr = inputs.get("parameters") if isinstance(inputs, dict) else None
    if isinstance(pr, dict):
        op = (inputs.get("host") or {}).get("operationId") or ""
        if any(pr.get(k) == "" for k in ("body/recipient", "emailMessage/To")):
            found.append("宛先のメールアドレス")
        if "dataset" in pr and "table" in pr:
            if pr["dataset"] == "":
                found.append("SharePoint サイト")
            is_library = "File" in op or node.get("type") == "Request"
            if not str(pr["table"]).startswith("@"):
                found.append("SharePoint ライブラリ" if is_library else "SharePoint リスト")
        if pr.get("form_id") == "":
            found.append("フォーム")
        if pr.get("file") == "":
            found.append("ファイル")
        if pr.get("folderId") == "" and "ToDo" in op:
            found.append("To Do のリスト")
    for x in node.values():
        found += params_to_fill(x)
    return found


def read_zip(path: Path) -> dict:
    """ZIPからトリガー名・使っているサービス・置き換える値を読む"""
    trigger, tags, text = "", [], ""
    fill: list[str] = []
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            t = z.read(n).decode("utf-8-sig", "ignore")
            text += t
            if n.startswith("Workflows/") and n.endswith(".json"):
                props = json.loads(t)["properties"]
                fill += params_to_fill(props["definition"])
                trig = list(props["definition"].get("triggers", {}))
                if trig and not trigger:
                    trigger = re.split(r"\s+-\s+", trig[0])[0].replace("_", " ")
                    if trigger.lower() in ("manual", "button"):
                        trigger = "手動でトリガー"
                for ref in props.get("connectionReferences", {}).values():
                    api = ref.get("api", {}).get("name", "")
                    name = CONNECTORS.get(api, api.replace("shared_", ""))
                    if name and name not in tags:
                        tags.append(name)
    replace = [label for key, label in REPLACE if key in text] + fill
    order = [label for _, label in REPLACE]
    replace.sort(key=lambda x: order.index(x) if x in order else len(order))
    return {"trigger": trigger, "tags": tags, "replace": list(dict.fromkeys(replace))}


def main() -> None:
    meta = (load("data/config/flows-meta.json", {}) or {}).get("flows", {})
    links = {r["vol"]: r for r in load("data/config/links-index.json", [])}
    blogs = {r["vol"]: r.get("blog") or "" for r in load("data/insights.json", {}).get("sessions", [])}
    slides = set(tracked("slides"))

    zips: dict[int, list[str]] = {}
    for p in tracked("flows"):
        m = re.match(r"flows/vol-(\d+)/[^/]+\.zip$", p)
        if m:
            zips.setdefault(int(m.group(1)), []).append(p)

    out = []
    for vol in sorted(zips, reverse=True):
        for i, p in enumerate(sorted(zips[vol])):
            info = read_zip(ROOT / p)
            m = meta.get(str(vol), {})
            li = links.get(vol, {})
            nn = f"{vol:02d}"
            if f"slides/vol-{nn}/handson.html" in slides:
                guide = f"../slides/vol-{nn}/handson.html"
            elif f"slides/vol-{nn}/index.html" in slides:
                guide = f"../slides/vol-{nn}/"
            else:
                guide = f"../slides/vol-{nn}/links.html"
            out.append({
                "vol": nn,
                "title": m.get("title") or li.get("title") or f"第{vol}回",
                "desc": m.get("desc") or li.get("desc") or "",
                "trigger": m.get("trigger") or info["trigger"],
                "tags": m.get("tags") or info["tags"],
                "replace": info["replace"],
                "title_en": m.get("title_en") or li.get("title_en") or "",
                "desc_en": m.get("desc_en") or li.get("desc_en") or "",
                "trigger_en": m.get("trigger_en") or LABEL_EN.get(m.get("trigger") or info["trigger"], m.get("trigger") or info["trigger"]),
                "tags_en": m.get("tags_en") or [LABEL_EN.get(t, t) for t in (m.get("tags") or info["tags"])],
                "replace_en": [LABEL_EN.get(x, x) for x in info["replace"]],
                "zip": Path(p).relative_to("flows").as_posix(),
                "guide": guide,
                "blog": m.get("blog") or blogs.get(vol, ""),
                "color": COLORS[(vol - 1) % len(COLORS)],
            })

    text = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    dst = ROOT / "data/flows.json"
    old = dst.read_text(encoding="utf-8") if dst.exists() else None
    if old == text:
        print(f"  変更なし: data/flows.json（{len(out)}本）")
    else:
        dst.write_text(text, encoding="utf-8", newline="\n")
        print(f"  更新: data/flows.json（{len(out)}本）")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
