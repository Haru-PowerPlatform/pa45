from v2lib import *
F='m365v2-vol-03'; N=3
IC=icons('outlook.svg','copilot.png'); W='Outlook on the web の実際の画面'
shot('ek55vo',(963,140,1424,734),F+'/shot-mail.png',[((1031,440,1370,570),'l')],scale=1.1)
shot('u28smy',(963,228,1424,580),F+'/shot-sum.png',[((990,306,1390,344),'l')],scale=1.1)
shot('u28smy',(963,190,1424,410),F+'b/shot-sumtop.png',[((975,196,1065,224),'r')],scale=1.4)
shot('ufjas0',(963,370,1424,530),F+'b/shot-ask.png',[((1006,434,1366,524),'t')],scale=1.4,start=2)
shot('wp4dnx',(963,190,1424,410),F+'c/shot-sat.png',[((990,267,1390,320),'l'),((990,346,1390,370),'l')],scale=1.4)
shot('u28smy',(963,228,1424,300),F+'c/shot-year.png',[((1098,238,1245,262),'b')],scale=1.4,start=3)
shot('7ne749',(420,255,840,730),F+'d/shot-draft.png',[((455,620,790,712),'l')],scale=1.2)
shot('3j32t0',(420,255,840,630),F+'d/shot-draft2.png',[((430,568,800,622),'t')],scale=1.2,start=2)
page(F,N,'1/4','5通続いたメールのやり取り。<br><span class="hl">「要約」1回で、決まったことと残りの課題が分かる</span>','point',
 concl('Outlook でメールを開き、上の<b>「このメールを要約」</b>を押すと、引用で5通続いたやり取りが<b>5項目</b>にまとまりました。押してから約10秒です')+f'''
<div class="stage">
 {sh('開いたメール（下に5通の引用が続く）','shot-mail.png','bad','flex:0 0 470px')}
 {ARROW}
 <div class="col" style="flex:1">
  {sh('「このメールを要約」を押したあと','shot-sum.png','good','flex:1')}
  {pt(1,'金額は Copilot が掛け算して書いた','1枚4万8千円×3枚＝合計144,000円（税別）。メールには合計の数字は無い')}
 </div>
</div>
{warn('メールも人名も架空です。自分あてに送ったテスト用のメールで試しました')}''',IC,W)
page(F+'b',N,'2/4','使い方：<span class="hl">要約で流れをつかんで</span>、<br>返信は「返信を手伝って」に頼む','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 560px">
  {sh('メールの上に出る要約','shot-sumtop.png','fit','align-self:stretch')}
  {pt(1,'「このメールを要約」を押す','開いたメールの件名の下にある')}
 </div>
 <div class="col" style="flex:1">
  {sh('返信の本文にある「返信を手伝ってください」','shot-ask.png','fit','align-self:stretch',start=None) if False else sh('返信の本文にある「返信を手伝ってください」','shot-ask.png','fit','align-self:stretch')}
  {pt(2,'返信を開き、本文の「返信を手伝ってください」に、伝えたいことを箇条で書く','宛先・決めたこと・確認したいこと・トーン')}
  <div class="prompt">小林さんへの返信。<b>パネル3枚で確定</b>、<b>新ロゴのデータは12月24日に送る</b>。<b>入稿日の12月26日が曜日と合わない</b>ので、正しい日を確認したい。丁寧に短く。</div>
 </div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。下書きは送信されず、下書きとして保存されます')}''',IC,W)
page(F+'c',N,'3/4','要約が<span class="hl">メールの曜日の誤り</span>まで<br>指摘してきた','surprise',f'''
<div class="stage">
 <div class="col" style="flex:0 0 680px">{sh('要約の後半','shot-sat.png','fit','align-self:stretch')}{sh('要約の最初の行','shot-year.png','fit','align-self:stretch')}</div>
 <div class="side" style="flex:1">
  {pt(1,'「実際は土曜日」と指摘した','メールの「12月26日（金）」は、架空のメールを作ったときのこちらの書き間違い。2026年12月26日は土曜日')}
  {pt(2,'「金曜まで」を「12月25日（金）まで」と読み替えた','メールの「金曜までに決めたい」から日付を出している')}
  {pt(3,'年は Copilot が補った','メールには「1月21日」としか書いていない')}
  <div class="prompt">ロゴの公開が12月24日、入稿が26日で「期間が短い」ことにも触れていました。読み落としやすい日付の重なりを拾ってくれます。</div>
 </div>
</div>
{warn('要約の年（2027年1月21日など）は Copilot が補ったものです。メールには年が書いてありません')}''',IC,W)
page(F+'d',N,'4/4','返信の下書きは、<span class="hl">頼んだ3点</span>が<br>そのまま入った','smile',f'''
<div class="stage">
 {sh('できた返信の下書き（上）','shot-draft.png','','flex:0 0 520px')}
 <div class="col" style="flex:1">
  {sh('できた返信の下書き（下）','shot-draft2.png','','flex:1')}
  {pt(1,'曜日の確認を、相手を責めない言い方で書いた','「曜日が一致していないため、正しい締切日をご確認いただけますでしょうか」')}
  {pt(2,'下に「新ロゴで進めます」「入稿日を確認します」などの案が出る','押すと、その方向で書き直す')}
 </div>
</div>
{warn('送る前に、宛先・日付・金額を自分で読み直します。下書きは送信ボタンを押すまで送られません')}''',IC,W)
