from v2lib import *
F='m365v2-vol-08'; N=8
IC=icons('word.svg','copilot.png'); W='Word（Web）の Copilot の実際の画面'
shot('k6lh8y',(418,142,998,262),F+'/shot-ask.png',[((428,175,980,214),'b')],scale=1.0)
shot('r45kph',(120,142,915,712),F+'/shot-doc.png',[((236,480,820,525),'r')],scale=1.0)
shot('k6lh8y',(418,142,998,262),F+'b/shot-ask.png',[((428,155,980,214),'b')],scale=1.0)
shot('dcpgpz',(418,264,998,392),F+'b/shot-pick.png',[((710,278,945,310),'l'),((430,340,700,378),'r')],scale=1.0,start=2)
shot('r45kph',(120,140,1430,560),F+'b/shot-sent.png',[((1070,440,1420,530),'l')],scale=0.7,start=4)
shot('ir8x20',(200,138,860,665),F+'c/shot-plan.png',[((236,170,820,195),'r'),((236,365,820,410),'r'),((236,565,820,612),'r')],scale=1.0)
shot('x3fww3',(1040,320,1432,522),F+'d/shot-note.png',[((1080,323,1415,430),'l'),((1080,433,1415,520),'l')],scale=1.3)
shot('r45kph',(0,708,430,734),F+'d/shot-page.png',[],scale=1.6)
page(F,N,'1/4','資料を<span class="hl">「/」で2つ指定</span>するだけで、<br>報告書の下書きが Word に入る','point',
 concl('白紙の Word で、運用報告書と企画書を「/」で指定して「部長への報告書を」と頼むと、<b>約50秒</b>で実績・課題・下期の3章ができました。件数の<b>4,820件・12%減</b>など、数字は資料の値が入りました')+f'''
<div class="stage">
 <div class="col" style="flex:0 0 470px">
  {sh('書いた依頼','shot-ask.png','bad fit','align-self:stretch')}
 </div>
 {ARROW}
 {sh('できた下書き（1ページ目）','shot-doc.png','good','flex:1;min-height:0')}
</div>
{warn('資料は2つとも架空です。部署名も Copilot が資料から書いたものです')}''',IC,W)
page(F+'b',N,'2/4','使い方：白紙の文書の上の欄に書き、<br><span class="hl">「/」でファイル</span>を選ぶ','point',f'''
<div class="stage" style="flex:0 0 auto">
 <div class="col" style="flex:1">
  {sh('上の欄に書いた依頼','shot-ask.png','fit','align-self:stretch')}
  {pt(1,'章の順番と「数字は資料のまま」を書く','資料は文の中にリンクで入る。2つ目は「と」でつないだ')}
 </div>
 <div class="col" style="flex:1">
  {sh('「/」のあとファイル名で検索','shot-pick.png','fit','align-self:stretch')}
  {pt(2,'「/」を打ち、検索欄にファイル名の一部を入れる','')}
  {pt(3,'出てきたファイルを選ぶ','文の中で漢字を打つと検索語が崩れたので、検索欄で入れ直した')}
 </div>
</div>
<div class="stage" style="flex:1;min-height:0">
 {sh('送ったあと：本文が文書に入り、右の欄に説明が出た','shot-sent.png','','flex:1;min-height:0')}
 <div class="side" style="flex:0 0 330px">{pt(4,'約50秒で書き終わった','右の欄に、どの資料をどう使ったかが書かれた')}</div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。白紙の文書を開くと、この欄が最初から出ています')}''',IC,W)
page(F+'c',N,'3/4','課題と下期の計画は、<br><span class="hl">企画書の数字</span>がそのまま入った','surprise',f'''
<div class="stage">
 <div class="col" style="flex:0 0 700px">
  {sh('2ページ目の課題と下期にやること','shot-plan.png','','flex:1;min-height:0')}
 </div>
 <div class="side" style="flex:1;padding-top:70px">
  {pt(1,'承認待ち 平均5.4日','運用報告書の数字')}
  {pt(2,'承認フローで平均2日以内に','企画書の目標')}
  {pt(3,'月420件 → 6月に294件以下','2つの資料の数字を1文にまとめた')}
 </div>
</div>
{warn('数字は資料の値を写したものです。出す前に元の資料と1つずつ照らします')}''',IC,W)
page(F+'d',N,'4/4','注意：「1ページで」と頼んでも、<br><span class="hl">2ページのまま</span>だった','smile',f'''
<div class="stage">
 <div class="col" style="flex:0 0 560px">
  {sh('Copilot の返事（右の欄）','shot-note.png','fit','align-self:stretch')}
 </div>
 <div class="col" style="flex:1">
  {sh('画面下の表示','shot-page.png','bad fit','align-self:stretch')}
  {pt(1,'縮めたが1ページか確認できていない、と自分で書いた','画面下の表示は 1/2 ページのままだった')}
  {pt(2,'資料の期限が今日より前だと知らせた','11月14日のまま写したので、直すよう書いていた')}
 </div>
</div>
{warn('返事の最後の注意まで読んでから使います。ページ数と日付は自分で確かめて直します')}''',IC,W)
