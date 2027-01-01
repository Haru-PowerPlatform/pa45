from v2lib import *
F='m365v2-vol-09'; N=9
IC=icons('outlook.svg','copilot.png'); W='Outlook（Web）の Copilot の実際の画面'
shot('b746ih',(20,290,985,435),F+'/shot-draft.png',[((50,365,740,392),'r')],scale=1.0)
shot('miu83m',(30,282,1060,540),F+'/shot-coach.png',[((40,290,258,348),'r')],scale=1.0)
shot('oekmjq',(20,405,390,670),F+'b/shot-menu.png',[((28,408,210,433),'r'),((62,515,250,543),'r')],scale=1.1)
shot('miu83m',(30,282,700,540),F+'b/shot-tabs.png',[((38,288,260,480),'r')],scale=1.0,start=3)
shot('miu83m',(268,295,1060,450),F+'c/shot-tone.png',[((280,380,1050,445),'t')],scale=1.0)
shot('4w57ll',(268,388,1060,520),F+'c/shot-clear.png',[((280,474,905,497),'r')],scale=1.0,start=2)
shot('lsh78k',(30,282,1392,470),F+'d/shot-rewrite.png',[((168,354,528,374),'b')],scale=1.0)
shot('lsh78k',(30,472,385,652),F+'d/shot-apply.png',[((36,478,340,505),'r')],scale=1.2,start=2)
page(F,N,'1/4','強めに書いた催促メールを、<br>送る前に<span class="hl">コーチング</span>に通す','point',
 concl('下書きのまま「コーチングを受ける」を押すと、<b>約20秒</b>で「トーン・閲覧者の感情・明瞭さ」の3つに分けて指摘が出ました。「何度もお伝えしているとおり」は<b>責めているように受け取られる</b>、と言い換えの例まで付きました')+f'''
<div class="stage" style="flex-direction:column">
 {sh('書いた下書き','shot-draft.png','bad fit','align-self:stretch')}
 {sh('コーチングの結果','shot-coach.png','good','flex:1;min-height:0')}
</div>
{warn('メールは架空で、宛先を入れずに試しました。送信はしていません')}''',IC,W)
page(F+'b',N,'2/4','使い方：本文の横の<span class="hl">Copilot アイコン</span>から<br>「コーチングを受ける」','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 420px">
  {sh('本文の横のアイコンを押す','shot-menu.png','','flex:1;min-height:0')}
  {pt(1,'行の左に出るアイコンを押す','本文を書き終えてから押した')}
  {pt(2,'「コーチングを受ける」を選ぶ','「自動リライト」と違い、本文はすぐには変わらない')}
 </div>
 <div class="col" style="flex:1">
  {sh('結果の画面','shot-tabs.png','','flex:1;min-height:0')}
  {pt(3,'左の3つの観点を切り替えて読む','トーン／閲覧者の感情／明瞭さ')}
 </div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。リボンのペンのボタンはエディター（校正）で、別の機能でした')}''',IC,W)
page(F+'c',N,'3/4','指摘は「言い換えの例」つき。<br><span class="hl">期限のあいまいさ</span>も指摘された','surprise',f'''
<div class="stage" style="flex-direction:column">
 <div class="stage" style="flex:1;min-height:0">
  {sh('トーン','shot-tone.png','fit','align-self:stretch')}
  <div class="side" style="flex:0 0 330px">{pt(1,'強い言い方ごとに言い換え','「何度もお伝えしているとおり」→「すでにご案内しておりますが」など')}</div>
 </div>
 <div class="stage" style="flex:1;min-height:0">
  {sh('明瞭さ','shot-clear.png','fit','align-self:stretch')}
  <div class="side" style="flex:0 0 330px">{pt(2,'「今週中」→「[提出期限]まで」','受け手ごとに解釈がずれないように、という理由つき')}</div>
 </div>
</div>
{warn('どの指摘を取り入れるかは自分で決めます。本文はこの時点ではまだ変わっていません')}''',IC,W)
page(F+'d',N,'4/4','「すべての提案を適用する」と<br>書き直し案に<span class="hl">空欄</span>が残った','smile',f'''
<div class="stage" style="flex-direction:column">
 {sh('すべての提案を適用したあと','shot-rewrite.png','fit','align-self:stretch')}
 <div class="stage" style="flex:1;min-height:0">
  {sh('下のメニュー','shot-apply.png','','flex:0 0 330px')}
  <div class="side" style="flex:1">
   {pt(1,'提出期限・提出先・提出方法は [ ] のまま','知らない情報は埋めずに空欄で残した')}
   {pt(2,'「置換」で本文と入れ替わる','押す前に [ ] を自分の言葉で埋める')}
  </div>
 </div>
</div>
{warn('[ ] を残したまま送らないよう、送る前に本文を読み直します')}''',IC,W)
