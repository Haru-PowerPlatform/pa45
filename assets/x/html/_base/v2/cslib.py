# コパスタ（Copilot Studio）実画面4枚組の共通部品。v2lib の紫版（2027-01-01〜 #28以降）
import os, re
import v2lib as V
from v2lib import *
V.TR=r'C:\Users\isamu\.claude\projects\C--Users-isamu-Documents-pa45\79bc5158-0428-4e03-9063-bb88b42bfc8e\tool-results'
D='2027/01/01'; W='Copilot Studio（標準の方式・テスト画面）'
CS=f'<img src="{A}icons/cs_logo.png" style="width:40px;height:40px">'
H=V.HEAD
H=H.replace('<div class="vol-pill"><small>M365 Copilot</small>#{n} {pg}</div><div class="lic-pill paid">M365 Copilot ライセンスが要る</div>','<div class="vol-pill"><small>コパスタ</small>#{n} {pg}</div><div class="lic-pill">{lic}</div>')
H=H.replace('chara_{ch}.png','chara_{ch}_g.png')
CSS=''':root{--mc:#7C3AED;--mc-dark:#5B21B6;--mc-bg:#F5F3FF;--mc-bg2:#EDE9FE;--mc-line:#C9B4F4;--mc-mid:#A855F7;--mc-grad:linear-gradient(120deg,#5B21B6,#7C3AED 55%,#A855F7)}
.titlebar{background:linear-gradient(180deg,rgba(255,255,255,.30),rgba(255,255,255,.05) 46%,rgba(0,0,0,.06)),linear-gradient(135deg,#5B21B6,#7C3AED 50%,#A855F7);box-shadow:inset 0 0 0 3px rgba(255,255,255,.92),0 5px 14px rgba(91,33,182,.38)}
.lic-pill{background:#FEF9C3;color:#5B21B6}.title-apps{background:#fff}
.concl .chip{background:#fff;border:1.5px solid var(--mc-line);padding:4px}
.pt{padding:10px 13px}.pt .t{font-size:20px}.pt .t small{font-size:17px;margin-top:3px}.side{gap:12px;justify-content:center}
.stage>.col{padding:0;border-radius:0}
.box{background:#fff;border:2.5px solid var(--mc-line);border-radius:12px;overflow:hidden;box-shadow:0 4px 10px rgba(0,0,0,.1);display:flex;flex-direction:column}
.box .h{background:var(--mc);color:#fff;font-weight:900;font-size:16.5px;padding:5px 12px;display:flex;align-items:center}
.box .h i{margin-left:auto;font-style:normal;background:#fff;color:var(--mc);border-radius:99px;font-size:14px;padding:0 10px}
.box .b{padding:10px 14px;font-size:18px;line-height:1.5;font-weight:700;color:#1B2A44}.box .b b{color:#C2410C}
.box.doc .h{background:#475569}.box.doc .h i{color:#475569}.box.doc{border-color:#CBD5E1}
.box.grow{flex:1;min-height:0}.box.grow .b{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center}
.say{align-self:flex-end;background:#EDE9FE;border:2px solid var(--mc-line);border-radius:14px 14px 3px 14px;padding:9px 14px;font-size:18.5px;font-weight:800;color:#1B2A44;line-height:1.4}
.say small{display:block;font-size:14.5px;color:#5B21B6}
table.t{width:100%;border-collapse:collapse;font-size:18px;font-weight:700;color:#1B2A44;line-height:1.35}
table.t th{background:#EDE9FE;color:#5B21B6;font-weight:900;padding:7px 10px;border:1.5px solid #D8CCF7;text-align:left}
table.t td{padding:7px 10px;border:1.5px solid #E5E7EB}table.t td b{color:#C2410C}.box.grow table.t{font-size:20px}.box.grow table.t th,.box.grow table.t td{padding:11px 12px}
.bar{display:flex;align-items:center;gap:12px;margin:10px 0;font-size:19px;font-weight:900;color:#1B2A44}.bar u{display:block;height:46px;border-radius:8px;background:#A78BFA;text-decoration:none}.bar u.r{background:#EA580C}
.ok{color:#15803D;font-weight:900}.ng{color:#DC2626;font-weight:900}'''
def eb(tag,t): return f'<div class="easybar"><span>{tag}</span><div>{t}</div></div>'
def concl(h): return f'<div class="concl"><div class="chip"><img src="{A}icons/cs_logo.png" style="width:30px;height:30px"></div><div class="txt">{h}</div></div>'
def easy(e,t): return concl(f'<div class="easy"><span>楽になること</span>{e}</div>{t}')
def box(h,b,tag='',cls=''): return f'<div class="box {cls}"><div class="h">{h}{f"<i>{tag}</i>" if tag else ""}</div><div class="b">{b}</div></div>'
def src(h,b,cls=''): return box(h,b,'元の資料',cls+" doc")
def copy(b,h='指示に書いた文',cls='',fs=''): return box(h,f'<div style="{fs}">{b}</div>','そのまま使えます',cls)
def say(t,who='聞いたこと'): return f'<div class="say"><small>{who}</small>{t}</div>'
def table(head,rows): return '<table class="t"><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</table>'
def big(t,img,cls=''): return sh(t,img,cls,'flex:1;min-height:0')
def fit(t,img,cls=''): return sh(t,img,cls+' fit','align-self:stretch')
def pts(a,start=1): return ''.join(pt(i,*x) for i,x in enumerate(a,start))
def ck(t,s='',m='✓'): return pt(m,t,s)
def col(x,f='1'): return f'<div class="col" style="flex:{f}">{x}</div>'
def main(l,r,w,lw=700): return f'<div class="stage">{col(l,f"0 0 {lw}px")}<div class="side" style="flex:1">{r}</div></div>{warn(w)}'
def cols(w,*c,arrow=False): return '<div class="stage">'+(ARROW if arrow else '').join(c)+f'</div>{warn(w)}'
C=(903,112,1262,415)   # テスト画面の会話
def S(f,name,sid,crop=C,boxes=(),scale=2,mask=(),start=1):
    shot(sid,crop,f'cs-vol-{f}/shot-{name}.png',boxes,scale,mask,start)
def bar(n,v,mx,cls='',w=430): return f'<div class="bar"><u class="{cls}" style="width:{max(10,int(v/mx*w))}px"></u>{n}</div>'
def ep(N,ic,*ps,where=W,lic='標準の方式で確認'):
    n=len(ps); I=CS+icons(*ic)
    for i,(suf,(tt,ch,body,*o)) in enumerate(zip(('','b','c','d'),ps),1):
        d=os.path.join(HTML,f'cs-vol-{N}{suf}'); os.makedirs(d,exist_ok=True)
        h=H.format(title=f'コパスタ #{N} {i}/{n}',n=N,pg=f'{i}/{n}',tt=tt,ch=ch,body=body,icons=I,where=where,date=D,css=CSS,A=A,lic='公式の資料で確認' if o else lic)
        if o: h=h.replace('実機で確認','公式の資料で確認').replace(f'・{where}</div>','・Microsoft Learn</div>')   # o=実画面のない面
        open(os.path.join(d,'index.html'),'w',encoding='utf8').write(h)
TM,OL,WDI,XL,SP,OD,CP='teams.svg','outlook.svg','word.svg','excel.svg','sharepoint.svg','onedrive.svg','copilot.png'
