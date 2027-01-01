# 強さA 3回目（2027-01-01）#24 25 26 27 … メールと予定と日報（自分あての練習データ）
import sys
import v2lib as V
from v2lib import *
V.TR=r'C:\Users\isamu\.claude\projects\C--Users-isamu-Documents-pa45\79bc5158-0428-4e03-9063-bb88b42bfc8e\tool-results'
V.HEAD=V.HEAD.replace('M365 Copilot ライセンスが要る','M365 Copilot ライセンスで確認')
D='2027/01/01'; W='Microsoft 365 Copilot アプリ（Web）の実際の画面'
def eb(tag,t): return f'<div class="easybar"><span>{tag}</span><div>{t}</div></div>'
def quote(title,t): return f'<div class="shot fit" style="align-self:stretch"><div class="sh" style="background:#475569">{title}<span class="tag" style="color:#475569">元の資料</span></div><div style="padding:9px 14px;font-size:17px;line-height:1.55;font-weight:700;color:#1B2A44">{t}</div></div>'
def big(t,img,cls=''): return sh(t,img,cls,'flex:1;min-height:0')
def fit(t,img,cls=''): return sh(t,img,cls+' fit','align-self:stretch')
def pts(a,start=1): return ''.join(pt(i,*x) for i,x in enumerate(a,start))
def main(left,side,w,lw=800): return f'<div class="stage"><div class="col" style="flex:0 0 {lw}px">{left}</div><div class="side" style="flex:1">{side}</div></div>{warn(w)}'
def two(l,r,w): return f'<div class="stage"><div class="col" style="flex:1">{l}</div>{ARROW}<div class="col" style="flex:1">{r}</div></div>{warn(w)}'
CSS='.pt{padding:11px 13px}.pt .t{font-size:20.5px}.pt .t small{font-size:17.5px;margin-top:3px}.side{gap:13px;justify-content:center}.ask{flex:0 0 430px;justify-content:center}.ask .box{background:#fff;border:2.5px solid #F0AEAE;border-radius:12px;overflow:hidden;box-shadow:0 4px 10px rgba(0,0,0,.1)}.ask .h{background:#DC2626;color:#fff;font-weight:900;font-size:17px;padding:5px 12px}.ask .b{padding:10px 14px;font-size:18.5px;line-height:1.55;font-weight:700;color:#1B2A44}.ask .b b{color:#C2410C}'
def ep(N,ic,p1,p2,p3,p4):
    F=f'm365v2-vol-{N-9:02d}'; I=icons(*ic)
    for suf,pg,(tt,ch,body) in zip(('','b','c','d'),('1/4','2/4','3/4','4/4'),(p1,p2,p3,p4)):
        page(F+suf,N,pg,tt,ch,body,I,W,D,CSS)
def first(easy,txt,lt,rt,w,lw=430): return concl(f'<div class="easy"><span>楽になること</span>{easy}</div>{txt}')+f'<div class="stage"><div class="col ask" style="flex:0 0 {lw}px"><div class="box"><div class="h">頼んだ文</div><div class="b">{lt}</div></div></div>{ARROW}{sh(rt,"shot-b.png","good","flex:1;min-height:0")}</div>{warn(w)}'
def S(N,suf,name,sid,crop,boxes=(),scale=1.3,start=1):
    if any(b[1]=='in' for b in boxes):
        crop=(min(crop[0],min(b[0][0] for b in boxes)-48),)+tuple(crop[1:]); boxes=[(b[0],'l' if b[1]=='in' else b[1]) for b in boxes]
    shot(sid,crop,f'm365v2-vol-{N-9:02d}{suf}/shot-{name}.png',boxes,scale,(),start)
CX,WD,OL,TM='copilot.png','word.svg','outlook.svg','teams.svg'

N=24
S(N,'','b','o9h2tc',(455,170,1101,540))
S(N,'b','a','z7su1y',(676,68,1226,240)); S(N,'b','b','kftp6w',(552,362,1390,604),scale=1.3)
S(N,'c','a','z7su1y',(455,330,1101,525),[((455,386,735,416),'r')]); S(N,'c','b','jgg6uq',(455,275,1235,468),[((470,324,1085,380),'r')],start=2)
S(N,'d','a','wcfksp',(455,190,1235,565),[((455,316,1222,372),'in')]); S(N,'d','b','z7su1y',(455,330,1101,525),[((462,463,792,520),'r')],start=2)
ep(N,(CX,TM),
 ('Teams の<span class="hl">「#日報」だけ</span>を集めて、<br>金曜の週報の下書きにする','point',first('週報のために、<b>1週間を思い出さなくて済みます</b>','自分とのチャットに書いた日報4日分が、<b>終わったこと・残っていること・来週やること</b>に分かれました。どの行にも、もとの日付が付いています','Teams の自分とのチャットに書いた<b>「#日報」</b>のうち、<b>本文の日付</b>が12月21日（月）から25日（金）のものを集めて、週報の下書きを作ってください。<b>最初に、日報がない日を教えてください。</b>見出しは「終わったこと・まだ残っていること・来週やること」の3つ。（続きは2枚目）','週報の下書き','日報は架空です。自分とのチャットに、4日分を書いて試しました')),
 ('ふだんやること：<span class="hl">「#日報」と日付</span>を<br>付けて、短く書く','point',eb('やること','<b>やったこと・困りごと・明日</b>の3つだけを、自分とのチャットに残します')+main(fit('書いておいた日報（Teams）','shot-b.png')+big('金曜に頼む文','shot-a.png'),pts([('先頭に「#日報」と日付を書く','ほかのメモと混ざらない'),('「もとにした日付を付けて」と頼む','怪しい行は、その日の日報を見れば済む'),('「日報にないことは足さないで」','きれいにまとめるための作り話を防ぐ')]),'チャットの相手は自分なので、書きかけでもほかの人には届きません',760)),
 ('<span class="hl">書き忘れた日</span>と、<br><span class="hl">片づいた困りごと</span>も分かる','surprise',eb('つまり','月曜の「困った」が水曜に終わっていれば、<b>週報では「終わったこと」</b>になります')+main(fit('最初に出た答え','shot-a.png','good')+fit('分けた理由の説明','shot-b.png','good'),pts([('24日（木）が抜けていると分かった','わざと書かずに試した'),('値引きの相談と、写真の不足','21日と22日の困りごと。あとの日報を読んで、終わったと判断した')])+pt('→','残ったのは請求書の2,700円だけ','来週やることにも、同じ件が入った'),'抜けた日は、思い出して自分で書き足します。Copilot は「推測していません」と答えました',690)),
 ('気をつけること：<span class="hl">まとめて書いた<br>日報</span>は、見つからないことがある','think',eb('つまり','「12月21日の週」だけだと、<b>その週に投稿したもの</b>から探したようです')+two(big('「12月21日の週の週報を作って」','shot-a.png','bad')+pt(1,'22日に投稿した別の仕事が週報になった','「ほかの日は確認できていない」とも書いてある'),big('「本文の日付が21日から25日」','shot-b.png','good')+pt(2,'あとから書いた4日分が全部そろった','4日分は、1月1日にまとめて投稿したもの'),'最初に「日報がない日」を聞いておくと、集めそこねたときにも気づけます')))

N=25
S(N,'','b','f0feqe',(0,0,1315,700),scale=1)
S(N,'b','a','izdxkx',(676,68,1226,240)); S(N,'b','b','vc7tk9',(16,376,880,672),scale=1)
S(N,'c','a','a1vtau',(0,0,1480,244),scale=1); S(N,'c','b','ohqix2',(984,182,1414,392),[((990,314,1190,350),'r')],scale=1.5); S(N,'c','c','skhbcf',(28,56,720,306),[((80,236,662,264),'b')],scale=1.3)
S(N,'d','a','f0feqe',(20,262,662,698),[((38,632,150,670),'r'),((346,452,654,510),'l'),((346,266,654,322),'l')],scale=1.5)
ep(N,(CX,OL,WD),
 ('メールと予定から、<br><span class="hl">今週やること</span>を Word 1枚にする','point',first('月曜の朝に、<b>メールと予定を行ったり来たりしなくて済みます</b>','メール8通と予定2件から、<b>やること7件</b>が期限の順に並びました。できた Word は OneDrive に入ります','件名が「［練習］」で始まるメールと予定を見て、1月4日（月）から8日（金）に私がやることを、<b>Word 1枚</b>にまとめてください。期限の近い順の表にして、列は<b>「期限・やること・相手・もとのメールか予定の件名」</b>。（続きは2枚目）','できた Word','メールも予定も、自分あてに作った架空のものです。赤い波線は Word の校正の印です',400)),
 ('使い方：<span class="hl">いつからいつまで</span>と、<br>表の列の名前を決めて頼む','point',eb('やること','最後に<b>「メールと予定で食い違っている所も書いて」</b>と足します')+main(fit('頼むとき','shot-a.png')+fit('終わったときの返事（一部）','shot-b.png','good'),pts([('「4日から8日に私がやること」','日付を書くと、いつの分かが決まる'),('「もとのメールか予定の件名」の列','あとで、もとのメールへ戻れる'),('「見るだけのメールは入れないで」','社内報と駐車場のお知らせは外れた'),('「送信や予定の変更はしないで」','見るだけで終わらせる')]),'「［練習］」は試すために付けた目印です。ふだんは「今週届いたメール」のように書きます',590)),
 ('<span class="hl">会議室の変更</span>が、予定表に<br>入っていないと気づけた','surprise',eb('つまり','メールでは会議室B、予定表では会議室A。<b>片方だけ見ていたら、違う部屋へ行く</b>ところでした')+f'<div class="stage" style="flex-direction:column;gap:12px">{fit("Word の最後に書いてあったこと","shot-a.png","good")}<div style="display:flex;gap:16px;flex:1;min-height:0;width:100%">{sh("予定表（会議室A のまま）","shot-b.png","bad","flex:1;min-width:0;min-height:0")}{sh("届いていたメール（会議室B）","shot-c.png","","flex:1;min-width:0;min-height:0")}</div></div>'+warn('予定表は自動では直りません。見つけてもらったら、自分で会議室Bに直します')),
 ('確かめ方：<span class="hl">期限と件名</span>を、<br>もとのメールと見くらべる','think',eb('つまり','Word ができて終わりではなく、<b>自分で決める所が3つ</b>残ります')+main(big('見なおした3つの行','shot-a.png','good'),pts([('「期限未指定」は自分で決める','相手は番号を待っている'),('「未締めなら」と条件が付いた仕事','終わっていれば、行ごと消す'),('見積は、送るのが6日、訪問が7日','印刷の2部も、送る日に一緒に済ませる')])+pt('✓','件数も数えておく','メール5通＋予定2件＝7件。読むだけの3通は入らない'),'あとから届いたメールは入りません。水曜にもう一度頼むと、週の後半の分を足せます',740)))

N=26
S(N,'','b','afi2y2',(455,78,1174,568))
S(N,'b','a','yxbzjy',(676,68,1226,240)); S(N,'b','b','yxbzjy',(455,385,1235,548))
S(N,'c','a','rl53ei',(455,378,1235,582),[((470,484,1222,518),'in')]); S(N,'c','b','afi2y2',(455,78,1174,304),[((470,196,1168,298),'in')],start=2)
S(N,'d','a','sp8tqz',(500,82,1235,568),[((1022,440,1226,564),'l')]); S(N,'d','b','h6xnrd',(600,232,1345,318))
ep(N,(CX,OL),
 ('未読メールを<span class="hl">「返す・やる・<br>読むだけ」</span>に分けてもらう','point',first('たまったメールを、<b>上から順に全部開かなくて済みます</b>','未読8通が、<b>返す3・やる2・読むだけ3</b>に分かれました。期限の近い順なので、上から片づけられます','今日届いた未読メールのうち、件名が「［練習］」で始まるものを、次の決まりで1つの表に分けてください。<b>返す＝相手が私の返事や資料を待っている。やる＝返事はいらないが、私の作業が要る。読むだけ＝どちらもいらない。</b>（続きは2枚目）','分けた表（上から4件）','メールは自分あてに作った架空のものです。「［練習］」は試すための目印です')),
 ('使い方：<span class="hl">3つの分け方の決まり</span>を<br>自分の言葉で書く','point',eb('やること','「返す・やる・読むだけ」の<b>意味を1行ずつ</b>書いて頼みます')+main(fit('頼むとき','shot-a.png')+fit('最初に出た件数','shot-b.png','good'),pts([('「返す＝相手が待っている」','自分の仕事に合わせて言い換えてよい'),('理由になる本文の一文も出してもらう','合っているかを、一目で確かめられる'),('「期限の近い順に」','急ぐものが一番上に来る'),('「返信や既読にする操作はしないで」','分けるだけで止まる')]),'一度うまくいった文は、メモに残しておくと次の日も使えます',690)),
 ('決まりを書くと、<br><span class="hl">「見積」の置き場所</span>が変わった','surprise',eb('つまり','Copilot の間違いではなく、<b>「返す」の意味を伝えていなかった</b>だけでした')+two(fit('「3つに分けて」とだけ頼んだ','shot-a.png','bad')+pt(1,'見積の依頼が「やる」に入った','作業は要るが、相手が6日17時まで待っている')+pt('?','「やる」は後回しにしがち','返事を待たせることになる'),fit('決まりを書いて頼んだ','shot-b.png','good')+pt(2,'見積の依頼が「返す」に移った','返事の期限が近い2通が、上に並んだ')+pt('✓','返すメールが2通から3通になった','ほかの分け方は変わらなかった'),'分け方に正解はありません。1回目の答えを見て、合わない所を決まりに書き足します')),
 ('<span class="hl">件名の「至急」</span>や、お知らせの<br>中の締め切りも確かめる','think',eb('つまり','件名だけで決めず、<b>本文まで読んで</b>分けていました')+f'<div class="stage"><div class="col" style="flex:1">{big("理由になった一文が横に出る","shot-a.png","good")}</div><div class="side" style="flex:0 0 630px">{fit("件名を押すと、もとのメールが横に開く","shot-b.png")}{pts([("お知らせの最後にあった締め切り","題名は「定期メンテナンス」。中に「8日15時までに締めの操作を」とあった")])}{pt("✓","「【至急】駐車場の空き情報」は読むだけ","急ぐ用事は書いていなかった")}</div></div>'+warn('大事な相手からのメールは、「読むだけ」に入っていても自分で一度開きます')))

exec(open(__file__.replace('ep_a3.py','ep_a3_27.py'),encoding='utf8').read())
