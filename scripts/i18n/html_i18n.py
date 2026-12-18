"""日本語の講座スライド・手順書・登壇資料から英語版（*.en.html）を作る道具。

レイアウト・画像・コピーボタンを壊さないように、HTMLは書き換えずに
「日本語を含む文字の部分」だけを抜き出して訳し、同じ位置に戻す。

  python scripts/i18n/html_i18n.py extract slides/vol-36/index.html
      → scripts/i18n/work/slides__vol-36__index.ja.json（訳す対象の一覧）
  （訳した結果を同じ名前の .en.json に {"<id>": "英訳", ...} で置く）
  python scripts/i18n/html_i18n.py apply slides/vol-36/index.html
      → slides/vol-36/index.en.html を作り、日本語版に「English」リンクを入れる
  python scripts/i18n/html_i18n.py check slides/vol-36/index.html  … 訳の抜け・タグ崩れを確かめる
  python scripts/i18n/html_i18n.py status   … 全対象の進み具合

抜き出す単位
  text … ブロック要素の中の文（<b> <span> <code> <br> などのインラインタグを含んだまま1つ）
  attr … alt / title / aria-label / placeholder / meta の content など
  js   … <script> の中の文字列リテラル
  pre  … <pre> の中身（コピーして使う文・プロンプト）
訳すとき、タグはそのまま残す（数と種類を変えない）。JS の ${...} も残す。
"""
from __future__ import annotations

import html as htmlmod
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "scripts/i18n/work"

TARGETS = [
    *[f"slides/vol-{v:02d}/index.html" for v in range(12, 37)],
    *[f"slides/vol-{v:02d}/handson.html" for v in range(22, 37)],
    "talks/2026-osaka-copilot/slides.html",
    "talks/2026-10-01-cugj-lt/index.html",
    "talks/2026-10-26-happy-lowcode/index.html",
]

JA = re.compile(r"[぀-ヿ㐀-鿿＀-￯　-〿]")
INLINE = {"a", "b", "strong", "em", "i", "u", "s", "small", "span", "code", "kbd", "mark",
          "sup", "sub", "br", "tspan", "abbr", "q", "cite", "wbr", "font", "del", "ins", "var", "samp"}
RAW = ("script", "style", "pre", "textarea")
TOKEN = re.compile(
    r"<!--.*?-->"
    r"|<(script|style|pre|textarea)\b[^>]*>.*?</\1\s*>"
    r"|<[!/?]?[A-Za-z][^>]*>"
    r"|[^<]+|<", re.S | re.I)
ATTR = re.compile(r"""([A-Za-z_:][-A-Za-z0-9_:.]*)\s*=\s*("([^"]*)"|'([^']*)')""")
SKIP_ATTRS = {"href", "src", "id", "class", "style", "srcset", "for", "name", "type", "rel", "lang"}
JS_TOKEN = re.compile(
    r"//[^\n]*|/\*.*?\*/"
    r"|'(?:\\.|[^'\\\n])*'"
    r'|"(?:\\.|[^"\\\n])*"'
    r"|`(?:\\.|[^`\\])*`", re.S)
SWITCH_MARK = "<!--lang-switch-->"
SWITCH_CSS = ("position:fixed;top:8px;right:10px;z-index:99999;font:600 12px/1 'Segoe UI',sans-serif;"
              "padding:6px 10px;border-radius:999px;background:rgba(255,255,255,.92);color:#0b3e72;"
              "border:1px solid #b8c9e0;text-decoration:none;box-shadow:0 1px 3px rgba(0,0,0,.15)")


def tagname(tok: str) -> str:
    m = re.match(r"</?\s*([A-Za-z][A-Za-z0-9-]*)", tok)
    return m.group(1).lower() if m else ""


def segments(doc: str):
    """(start, end, kind, text) を順に返す。text は doc[start:end]（js/pre は中身だけ）"""
    out = []
    toks = [(m.start(), m.end(), m.group(0), (m.group(1) or "").lower()) for m in TOKEN.finditer(doc)]
    run: list = []

    def flush():
        nonlocal run
        r = run
        run = []
        # 端の空白・閉じタグ・開きタグを落とす
        while r and (r[0][2].strip() == "" or (r[0][2].startswith("<") and (r[0][2].startswith("</") or tagname(r[0][2]) in ("br", "wbr")))):
            r.pop(0)
        while r and (r[-1][2].strip() == "" or (r[-1][2].startswith("<") and not r[-1][2].startswith("</"))):
            r.pop()
        if not r:
            return
        if any(not t[2].startswith("<") and JA.search(t[2]) for t in r):
            s, e = r[0][0], r[-1][1]
            # 先頭が開きタグで、その閉じが run の外ならずらす（タグの釣り合いを保つ）
            out.append((s, e, "text", doc[s:e]))

    for s, e, tok, raw in toks:
        if raw:
            flush()
            open_end = doc.index(">", s) + 1
            close_start = doc.lower().rindex("</", s, e)
            inner_s, inner_e = open_end, close_start
            attrs_tok = doc[s:open_end]
            out += attr_segments(attrs_tok, s)
            if raw == "script":
                if re.search(r"\bsrc\s*=", attrs_tok):
                    continue
                body = doc[inner_s:inner_e]
                for m in JS_TOKEN.finditer(body):
                    t = m.group(0)
                    if t.startswith("/"):
                        continue
                    inner = t[1:-1]
                    if JA.search(inner):
                        out.append((inner_s + m.start() + 1, inner_s + m.end() - 1, "js" + t[0], inner))
            elif raw in ("pre", "textarea"):
                inner = doc[inner_s:inner_e]
                if JA.search(inner):
                    out.append((inner_s, inner_e, "pre", inner))
            continue
        if tok.startswith("<!--"):
            continue
        if tok.startswith("<") and len(tok) > 1:
            name = tagname(tok)
            out_attrs = attr_segments(tok, s) if not tok.startswith("</") else []
            if name in INLINE and not out_attrs:
                run.append((s, e, tok))
            else:
                flush()
                out += out_attrs
            continue
        run.append((s, e, tok))
    flush()
    out.sort()
    return out


def attr_segments(tok: str, base: int):
    res = []
    if tok.startswith("</") or tok.startswith("<!"):
        return res
    is_meta = tagname(tok) == "meta"
    for m in ATTR.finditer(tok):
        name = m.group(1).lower()
        if name in SKIP_ATTRS or name.startswith("on"):
            continue
        if name == "content" and not is_meta:
            continue
        val = m.group(3) if m.group(3) is not None else m.group(4)
        if val and JA.search(val):
            gi = 3 if m.group(3) is not None else 4
            res.append((base + m.start(gi), base + m.end(gi), "attr", val))
    return res


def key(path: str) -> str:
    return path.replace("/", "__").removesuffix(".html")


def en_path(path: str) -> str:
    return re.sub(r"\.html$", ".en.html", path)


def extract(path: str) -> Path:
    doc = (ROOT / path).read_text(encoding="utf-8")
    doc = strip_switch(doc)
    segs = segments(doc)
    uniq: dict[str, dict] = {}
    for _, _, kind, text in segs:
        if text not in uniq:
            u = {"id": str(len(uniq) + 1), "kind": kind[:2] if kind.startswith("js") else kind, "ja": text}
            if kind.startswith("js"):
                u["quote"] = kind[2:]
            uniq[text] = u
    WORK.mkdir(parents=True, exist_ok=True)
    dst = WORK / f"{key(path)}.ja.json"
    dst.write_text(json.dumps({"file": path, "segments": list(uniq.values())}, ensure_ascii=False, indent=1),
                   encoding="utf-8")
    chars = sum(len(u["ja"]) for u in uniq.values())
    print(f"{path}: {len(uniq)} segments, {chars} chars -> {dst.relative_to(ROOT)}")
    return dst


def strip_switch(doc: str) -> str:
    return re.sub(re.escape(SWITCH_MARK) + r".*?" + re.escape(SWITCH_MARK) + r"\n?", "", doc, flags=re.S)


def switch_html(href: str, label: str, lang: str) -> str:
    return (f'{SWITCH_MARK}<a class="lang-switch" href="{href}" hreflang="{lang}" lang="{lang}" '
            f'style="{SWITCH_CSS}">{label}</a>{SWITCH_MARK}\n')


def insert_after_body(doc: str, snippet: str) -> str:
    m = re.search(r"<body\b[^>]*>\n?", doc, re.I)
    if not m:
        raise SystemExit("no <body>")
    return doc[:m.end()] + snippet + doc[m.end():]


TAG_RE = re.compile(r"<[^>]+>")

# 英語は日本語より長くなるので、1280×720 のスライドからはみ出した枚だけ、中身を少し縮めて収める（英語版にだけ入れる）
FIT_MARK = "<!--en-fit-->"
FIT_SCRIPT = FIT_MARK + """<script>
(function () {
  function overflow(sl) {
    var sr = sl.getBoundingClientRect(), w = 0;
    if (!sr.height) return 0;
    sl.querySelectorAll('*').forEach(function (el) {
      if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') return;
      var cs = getComputedStyle(el);
      if (cs.position === 'fixed' || cs.display === 'none' || cs.visibility === 'hidden') return;
      var r = el.getBoundingClientRect();
      if (!r.height || r.height >= sr.height) return;
      w = Math.max(w, (r.bottom - sr.bottom) / sr.height, (r.right - sr.right) / sr.width);
    });
    return w;
  }
  function top(sl) { return !(sl.parentElement && sl.parentElement.closest('.slide')); }
  function fitOne(sl) {
    if (!top(sl) || !sl.getBoundingClientRect().height) return;
    var kids = Array.prototype.filter.call(sl.children, function (c) {
      var p = getComputedStyle(c).position;
      return p !== 'absolute' && p !== 'fixed' && c.tagName.toLowerCase() !== 'script';
    });
    if (!kids.length) return;
    kids.forEach(function (c) { c.style.zoom = ''; });
    var z = 1;
    while (overflow(sl) > 0.004 && z > 0.7) {
      z = Math.round((z - 0.03) * 100) / 100;
      kids.forEach(function (c) { c.style.zoom = z; });
    }
  }
  function fit() {
    document.querySelectorAll('section.slide, .slide').forEach(fitOne);
  }
  // 1枚ずつ表示するデッキは、表示された時に収める
  if (window.MutationObserver) {
    new MutationObserver(function (ms) {
      ms.forEach(function (m) {
        var t = m.target;
        if (t.classList && t.classList.contains('slide')) { try { fitOne(t); } catch (e) {} }
      });
    }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'], subtree: true });
  }
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(run, 300); });
  function run() { try { fit(); } catch (e) {} }
  if (document.readyState === 'complete') run(); else window.addEventListener('load', run);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(run);
})();
</script>""" + FIT_MARK + "\n"


def rewrite_links(doc: str, path: str) -> str:
    """英語版から、英語版がある同じ資料（index/handson/slides）へのリンクを .en.html に向ける"""
    here = (ROOT / path).parent
    targets = {(ROOT / t).resolve() for t in TARGETS}

    def fix(m):
        q, url = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:|^#|^/", url, re.I):
            return m.group(0)
        base, frag = (url.split("#", 1) + [""])[:2]
        base_q = base.split("?", 1)[0]
        p = (here / base_q)
        if base_q == "" :
            return m.group(0)
        if base_q.endswith("/") or p.is_dir():
            p = p / "index.html"
        try:
            rp = p.resolve()
        except OSError:
            return m.group(0)
        if rp in targets:
            if base_q.endswith("/") or (here / base_q).is_dir():
                b = base_q if base_q.endswith("/") else base_q + "/"
                new = b + "index.en.html"
            else:
                new = re.sub(r"\.html$", ".en.html", base_q)
            return f"href={q}{new}{('#' + frag) if frag else ''}{q}"
        return m.group(0)

    return re.sub(r"""href=(["'])([^"']*)\1""", fix, doc)


def check_tags(ja: str, en: str) -> bool:
    a = sorted(TAG_RE.findall(ja))
    b = sorted(TAG_RE.findall(en))
    return a == b


def apply(path: str) -> None:
    src = ROOT / path
    doc = strip_switch(src.read_text(encoding="utf-8"))
    tr_file = WORK / f"{key(path)}.en.json"
    ja_file = WORK / f"{key(path)}.ja.json"
    segs_meta = json.loads(ja_file.read_text(encoding="utf-8"))["segments"]
    tr = json.loads(tr_file.read_text(encoding="utf-8"))
    by_text = {}
    problems = []
    for sgm in segs_meta:
        en = tr.get(sgm["id"])
        if en is None:
            problems.append(f"missing id {sgm['id']}")
            continue
        if sgm["kind"] == "text" and not check_tags(sgm["ja"], en):
            problems.append(f"tags differ id {sgm['id']}")
        if sgm["kind"] == "js":
            if sorted(re.findall(r"\$\{[^}]*\}", sgm["ja"])) != sorted(re.findall(r"\$\{[^}]*\}", en)):
                problems.append(f"js placeholders differ id {sgm['id']}")
        by_text[sgm["ja"]] = en
    segs = segments(doc)
    out, pos = [], 0
    for s, e, kind, text in segs:
        if s < pos:
            continue
        en = by_text.get(text)
        if en is None:
            continue
        if kind == "attr":
            en = en.replace('"', "&quot;")
        out.append(doc[pos:s])
        out.append(en)
        pos = e
    out.append(doc[pos:])
    en_doc = "".join(out)
    en_doc = re.sub(r'(<html\b[^>]*\blang=)(["\'])ja\2', r"\1\2en\2", en_doc, count=1, flags=re.I)
    en_doc = rewrite_links(en_doc, path)
    en_doc = insert_after_body(en_doc, switch_html(src.name, "日本語", "ja"))
    if re.search(r'class="[^"]*\bslide\b', en_doc):
        i = en_doc.lower().rindex("</body>")
        en_doc = en_doc[:i] + FIT_SCRIPT + en_doc[i:]
    (ROOT / en_path(path)).write_text(en_doc, encoding="utf-8", newline="")
    ja_doc = insert_after_body(doc, switch_html(Path(en_path(path)).name, "English", "en"))
    src.write_text(ja_doc, encoding="utf-8", newline="")
    left = [t for _, _, k, t in segments(en_doc) if k != "pre" and JA.search(TAG_RE.sub("", t) if k == "text" else t)]
    print(f"{path} -> {en_path(path)}  problems={len(problems)}  ja-left={len(left)}")
    for p in problems[:20]:
        print("   ", p)


def check(path: str) -> int:
    """訳（.en.json）が揃っているか・タグや ${} が崩れていないかを、書き込まずに確かめる"""
    k = key(path)
    segs = json.loads((WORK / f"{k}.ja.json").read_text(encoding="utf-8"))["segments"]
    try:
        tr = json.loads((WORK / f"{k}.en.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"{path}: cannot read en.json: {e}")
        return 1
    bad = []
    for sg in segs:
        en = tr.get(sg["id"])
        if not isinstance(en, str):
            bad.append(f"id {sg['id']}: missing")
            continue
        if sg["kind"] == "text" and not check_tags(sg["ja"], en):
            bad.append(f"id {sg['id']}: tags differ")
        if sg["kind"] == "js":
            if sorted(re.findall(r"\$\{[^}]*\}", sg["ja"])) != sorted(re.findall(r"\$\{[^}]*\}", en)):
                bad.append(f"id {sg['id']}: ${{}} differ")
            q = sg.get("quote", "'")
            if re.search(r"(?<!\\)" + re.escape(q), en):
                bad.append(f"id {sg['id']}: unescaped {q}")
        if sg["kind"] == "attr" and "<" in en:
            bad.append(f"id {sg['id']}: tag in attribute")
        if "MVP" in en:
            bad.append(f"id {sg['id']}: contains MVP")
        plain = TAG_RE.sub("", en) if sg["kind"] == "text" else en
        if sg["kind"] != "pre" and JA.search(plain) and not re.search(r"[A-Za-z]", plain):
            bad.append(f"id {sg['id']}: still only Japanese")
    print(f"{path}: {len(segs)} segments, {len(bad)} problems")
    for b in bad[:40]:
        print("   ", b)
    return len(bad)


def status() -> None:
    for t in TARGETS:
        k = key(t)
        ja = (WORK / f"{k}.ja.json").exists()
        en = (WORK / f"{k}.en.json").exists()
        out = (ROOT / en_path(t)).exists()
        print(f"{'J' if ja else '-'}{'E' if en else '-'}{'H' if out else '-'}  {t}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1]
    if cmd == "extract":
        for p in sys.argv[2:] or TARGETS:
            extract(p)
    elif cmd == "apply":
        for p in sys.argv[2:]:
            apply(p)
    elif cmd == "check":
        sys.exit(1 if sum(check(p) for p in sys.argv[2:]) else 0)
    elif cmd == "status":
        status()
