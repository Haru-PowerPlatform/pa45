"""ソリューションZIPから、作った人の環境に紐づく値を伏せた「配布版」を作る。

公開リポジトリ（flows/）に置くZIPは必ずこれを通す。
伏せるもの（取り込んだ人が自分の値に差し替える）：
  - メールアドレス（宛先・承認者など）           → you@example.com
  - SharePoint サイトの URL                        → https://contoso.sharepoint.com/sites/YourSite
  - SharePoint リスト／Excel テーブルの GUID       → YourList ／ Table1
  - OneDrive・SharePoint のドライブID・ファイルID   → YourDriveId ／ YourFileId ／ YourFolderId
  - Forms のフォームID                             → YourFormId
  - Teams のチームID・チャネルID                   → YourTeamId ／ 19:YourChannelId@thread.tacv2
  - Office スクリプトのID                          → YourScriptId
フローの組み立て（アクション・式）はそのまま。ZIP内のファイル名と順番も変えない。

あわせて、作った人の環境以外でも取り込めるようにする：
  - 接続参照の定義がZIPに入っていなければ足す（無いと、ほかの環境では依存関係の不足で取り込めない）
  - アンマネージドにする（取り込んだ人が編集できるように）

使い方：
  python scripts/sanitize-flow-zip.py 元.zip 出力.zip
  python scripts/sanitize-flow-zip.py --check flows/vol-*/*.zip   … 伏せ漏れがないかだけ調べる（漏れがあれば終了コード1）
"""
from __future__ import annotations

import json
import re
import sys
import zipfile

SITE = "https://contoso.sharepoint.com/sites/YourSite"
MAIL = "you@example.com"

RE_THREAD = re.compile(r"19:[0-9A-Za-z_-]+@thread\.(?:tacv2|skype|v2)")
RE_MAIL = re.compile(r"[A-Za-z0-9._%+-]+@(?!thread\.)(?!example\.com)[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
RE_SITE = re.compile(r"https://[A-Za-z0-9-]+(?:-my)?\.sharepoint\.com(?:/(?:sites|teams|personal)/[^/\"'\s]+)?")
RE_GUID = re.compile(r"^\{?[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}\}?$")
RE_DRIVE_ITEM = re.compile(r"^01[0-9A-Z]{30,}$")  # OneDrive/SharePoint のアイテムID
PLACEHOLDERS = {
    "__ONEDRIVE_DRIVE_ID__": "YourDriveId",
    "__EXPENSE_FILE_ID__": "YourFileId",
    "__OFFICE_SCRIPT_ID__": "YourScriptId",
}
# 伏せ漏れの検査に使う（どれか1つでも残っていたら NG）
RE_LEAK = re.compile(
    r"[A-Za-z0-9._%+-]+@(?!thread\.)(?!example\.com)[A-Za-z0-9-]+\.[A-Za-z0-9.-]*onmicrosoft\.com"
    r"|https://(?!contoso\.)[A-Za-z0-9-]+\.sharepoint\.com"
    r"|\"b![A-Za-z0-9_-]{20,}"
    r"|19:(?!YourChannelId)[0-9A-Za-z_-]+@thread"
    r"|\"form_id\":\s*\"(?!YourFormId|\")"
)


def clean_str(key: str, v: str) -> str:
    if v in PLACEHOLDERS:
        return PLACEHOLDERS[v]
    k = key.split("/")[-1].lower()
    if re.match(r"^__[A-Z0-9_]+__$", v):  # 生成スクリプトの差し込み用の印
        return {"drive": "YourDriveId", "file": "YourFileId", "scriptid": "YourScriptId"}.get(k, "YourValue")
    if k == "form_id" and v and not v.startswith("@"):
        return "YourFormId"
    if v.startswith("b!"):
        return "YourFolderId" if "folder" in k else "YourDriveId"
    if RE_DRIVE_ITEM.match(v):
        return "YourFolderId" if "folder" in k else "YourFileId"
    if k in ("groupid", "teamid") and RE_GUID.match(v):
        return "YourTeamId"
    if k in ("table", "tableid", "listid") and RE_GUID.match(v):
        return "Table1" if v.startswith("{") else "YourList"
    if k == "scriptid" and not v.startswith("@"):
        return "YourScriptId"
    v = RE_THREAD.sub("19:YourChannelId@thread.tacv2", v)
    v = RE_SITE.sub(SITE, v)
    v = RE_MAIL.sub(MAIL, v)
    return v


def clean(o, key: str = ""):
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            nk = "YourFileId" if RE_DRIVE_ITEM.match(k) else k
            out[nk] = clean(v, k)
        return out
    if isinstance(o, list):
        return [clean(v, key) for v in o]
    if isinstance(o, str):
        return clean_str(key, o)
    return o


API_NAMES = {
    "shared_office365": "Outlook", "shared_teams": "Teams", "shared_sharepointonline": "SharePoint",
    "shared_excelonlinebusiness": "Excel", "shared_microsoftforms": "Forms",
    "shared_onedriveforbusiness": "OneDrive", "shared_approvals": "承認",
}
RE_REF_DEF = re.compile(r'<connectionreference connectionreferencelogicalname="([^"]+)"')
RE_MISSING_REF = re.compile(
    r'\s*<MissingDependency>\s*<Required type="connectionreference".*?</MissingDependency>', re.S)


def complete_refs(files: dict[str, bytes]) -> None:
    """ZIPに定義が無い接続参照を足し、アンマネージドにする（files を書き換える）"""
    sol = files["solution.xml"].decode("utf-8-sig")
    cus = files["customizations.xml"].decode("utf-8-sig")
    unique = re.search(r"<UniqueName>([^<]+)</UniqueName>", sol).group(1).lower()
    defined = set(RE_REF_DEF.findall(cus))
    added: dict[str, str] = {}
    for name in [n for n in files if n.startswith("Workflows/") and n.endswith(".json")]:
        j = json.loads(files[name].decode("utf-8-sig"))
        for ref in (j["properties"].get("connectionReferences") or {}).values():
            conn = ref.get("connection") or {}
            logical = conn.get("connectionReferenceLogicalName")
            if not logical or logical in defined:
                continue
            api = ref["api"]["name"]
            # 作った人の環境の名前を引きずらず、ソリューションごとの名前にする
            conn["connectionReferenceLogicalName"] = f"pa45_{unique}_{api}"
            added[f"pa45_{unique}_{api}"] = api
        files[name] = json.dumps(j, ensure_ascii=False, indent=2).encode("utf-8")
    if added:
        defs = "".join(
            f'    <connectionreference connectionreferencelogicalname="{n}">\n'
            f"      <connectionreferencedisplayname>{API_NAMES.get(a, a)} - PA45</connectionreferencedisplayname>\n"
            f"      <connectorid>/providers/Microsoft.PowerApps/apis/{a}</connectorid>\n"
            "      <iscustomizable>1</iscustomizable><promptingbehavior>0</promptingbehavior>"
            "<statecode>0</statecode><statuscode>1</statuscode>\n"
            "    </connectionreference>\n" for n, a in sorted(added.items()))
        if "</connectionreferences>" in cus:
            cus = cus.replace("</connectionreferences>", defs + "  </connectionreferences>", 1)
        else:
            cus = cus.replace("<Languages>", f"<connectionreferences>\n{defs}  </connectionreferences>\n  <Languages>", 1)
        files["customizations.xml"] = cus.encode("utf-8")
    sol = RE_MISSING_REF.sub("", sol).replace("<Managed>1</Managed>", "<Managed>0</Managed>")
    files["solution.xml"] = sol.encode("utf-8")


def sanitize(src: str, dst: str) -> None:
    files: dict[str, bytes] = {}
    with zipfile.ZipFile(src) as zin:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.startswith("Workflows/") and info.filename.endswith(".json"):
                bom = data.startswith(b"\xef\xbb\xbf")
                j = json.loads(data.decode("utf-8-sig"))
                text = json.dumps(clean(j), ensure_ascii=False, indent=2)
                data = (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")
            elif info.filename.endswith(".xml") or info.filename.endswith(".json"):
                t = data.decode("utf-8-sig", errors="strict")
                t2 = RE_MAIL.sub(MAIL, RE_SITE.sub(SITE, RE_THREAD.sub("19:YourChannelId@thread.tacv2", t)))
                if t2 != t:
                    data = (b"\xef\xbb\xbf" if data.startswith(b"\xef\xbb\xbf") else b"") + t2.encode("utf-8")
            files[info.filename] = data
    complete_refs(files)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in files.items():
            # 日時を固定し、中身が同じなら毎回同じZIPになるようにする
            zi = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zi, data)


def leaks(path: str) -> list[str]:
    found = []
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            t = z.read(n).decode("utf-8", "ignore")
            found += [f"{n}: {m.group(0)[:60]}" for m in RE_LEAK.finditer(t)]
        # ほかの環境で取り込めない形も通さない
        cus = z.read("customizations.xml").decode("utf-8-sig")
        defined = set(RE_REF_DEF.findall(cus))
        for n in z.namelist():
            if n.startswith("Workflows/") and n.endswith(".json"):
                j = json.loads(z.read(n).decode("utf-8-sig"))
                for ref in (j["properties"].get("connectionReferences") or {}).values():
                    logical = (ref.get("connection") or {}).get("connectionReferenceLogicalName")
                    if logical and logical not in defined:
                        found.append(f"{n}: 接続参照の定義が無い {logical}")
        if "<MissingDependency>" in z.read("solution.xml").decode("utf-8-sig"):
            found.append("solution.xml: 足りない依存関係が残っている")
    return found


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if args and args[0] == "--check":
        bad = 0
        for p in args[1:]:
            l = leaks(p)
            print(("NG " if l else "OK ") + p)
            for x in l:
                print("    " + x)
            bad += bool(l)
        sys.exit(1 if bad else 0)
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    sanitize(args[0], args[1])
    l = leaks(args[1])
    print(("NG " if l else "OK ") + args[1])
    for x in l:
        print("    " + x)
    sys.exit(1 if l else 0)
