# M365 Copilot 新版 v2 の4枚組を作る共通部品（実画面の切り出し＋HTML）
import glob, os
from PIL import Image, ImageDraw, ImageFont
TR=r'C:\Users\isamu\.claude\projects\C--Users-isamu-Documents-pa45\e9028b0b-5835-41a0-b9ea-17f6460dac5c\tool-results'
HTML=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT=r'C:\Windows\Fonts\meiryob.ttc'
def src(sid):
    g=glob.glob(os.path.join(TR,f'mcp-claude-in-chrome-blob-*-{sid}.*'))
    assert g, sid; return g[0]
def shot(sid,crop,out,boxes=(),scale=1,mask=(),start=1):
    """boxes: [((x0,y0,x1,y1),pos)] 元画像の座標。pos=l/r/t/b/tl"""
    im=Image.open(src(sid)).convert('RGB')
    for m in mask:  # 写り込みをモザイク
        reg=im.crop(m); w,h=reg.size; reg=reg.resize((max(1,w//12),max(1,h//12))).resize((w,h),Image.NEAREST); im.paste(reg,m[:2])
    im=im.crop(crop)
    if scale!=1: im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,int(24*max(1,scale*0.8)))
    for n,(b,pos) in enumerate(boxes,start):
        x0,y0,x1,y1=[(v-o)*scale for v,o in zip(b,(crop[0],crop[1],crop[0],crop[1]))]
        lw=int(5*max(1,scale*0.7)); r=int(17*max(1,scale*0.7))
        d.rounded_rectangle((x0,y0,x1,y1),radius=7,outline=(220,38,38),width=lw)
        cx,cy={'r':(x1+r+3,(y0+y1)/2),'l':(x0-r-4,(y0+y1)/2),'t':((x0+x1)/2,y0-r-2),'b':((x0+x1)/2,y1+r+2),'tl':(x0,y0),'tr':(x1,y0),'in':(x0+r+4,y0+r+4)}[pos]
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(220,38,38),outline='white',width=3)
        d.text((cx,cy-1),str(n),fill='white',font=f,anchor='mm')
    os.makedirs(os.path.dirname(os.path.join(HTML,out)),exist_ok=True)
    im.save(os.path.join(HTML,out)); return im.size
A='../../pptx/_assets/'
HEAD='''<!DOCTYPE html><html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, initial-scale=1"><title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../_base/mc-base.css"><link rel="stylesheet" href="../_base/v2/v2.css"><style>{css}</style></head><body><div id="slide">
<div class="titlebar"><div class="pills"><div class="vol-pill"><small>M365 Copilot</small>#{n} {pg}</div><div class="lic-pill paid">M365 Copilot ライセンスが要る</div></div>
<div class="title-text">{tt}</div>
<div class="title-apps" style="margin-left:auto;margin-right:150px;display:flex;gap:6px;align-items:center">{icons}</div>
<img class="title-chara" src="{A}chara/chara_{ch}.png" alt=""></div>
{body}
<div class="real"><i>✓</i>実機で確認 {date}・{where}</div>
<div class="src2">出典：Microsoft Learn・実機の記録／データは架空</div>
</div></body></html>'''
ARROW='<div class="big"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>'
def icons(*names):
    return ''.join(f'<img src="{A}icons/ms/{n}" style="width:40px;height:40px">' for n in names)
def concl(html):
    return f'<div class="concl"><div class="chip"><img src="{A}icons/ms/copilot.png" style="width:26px;height:26px"></div><div class="txt">{html}</div></div>'
def sh(title,img,cls='',style='',imgstyle=''):
    return f'<div class="shot {cls}" style="{style}"><div class="sh">{title}<span class="tag">実画面</span></div><img src="{img}" style="{imgstyle}"></div>'
def pt(n,t,small=''):
    s=f' <small>{small}</small>' if small else ''
    return f'<div class="pt"><span class="n">{n}</span><div class="t">{t}{s}</div></div>'
def warn(t,size=''):
    st=f' style="font-size:{size}"' if size else ''
    return f'<div class="warnbar2"{st}><span class="wl">使う前に確認</span>{t}</div>'
def page(folder,n,pg,tt,ch,body,icons_html,where,date='2026/12/22',css=''):
    os.makedirs(os.path.join(HTML,folder),exist_ok=True)
    open(os.path.join(HTML,folder,'index.html'),'w',encoding='utf8').write(
        HEAD.format(title=f'M365 Copilot 新版 #{n} {pg}',n=n,pg=pg,tt=tt,ch=ch,body=body,icons=icons_html,where=where,date=date,css=css,A=A))
