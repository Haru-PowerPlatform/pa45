from v2lib import *
F='m365v2-vol-07'; N=7
IC=icons('copilot.png'); W='Microsoft 365 Copilot アプリ（Web）の Copilot Pages の実際の画面'
shot('720u7t',(340,270,1130,635),F+'/shot-chat.png',[],scale=1.0)
shot('v3mu66',(590,90,1345,615),F+'/shot-page.png',[((1145,235,1340,685),'l')],scale=1.0)
shot('zpm82l',(430,230,660,520),F+'b/shot-menu.png',[((440,290,625,322),'r')],scale=1.1)
shot('u4yl9w',(515,0,1432,560),F+'b/shot-open.png',[((540,12,710,42),'b')],scale=0.8,start=2)
shot('5mb7p1',(68,490,500,695),F+'c/shot-ask.png',[((84,505,288,565),'r'),((84,578,470,648),'t')],scale=1.2)
shot('v3mu66',(60,200,505,430),F+'c/shot-reply.png',[((72,305,320,390),'r')],scale=1.2,start=3)
shot('fmechq',(478,304,954,430),F+'d/shot-share.png',[((495,382,845,404),'b')],scale=1.8,mask=[(498,355,852,384),(620,384,664,404)])
page(F,N,'1/4','チャットで作った表を<span class="hl">ページ</span>に移して、<br>列の追加もチャットで頼む','point',
 concl('Copilot の回答を<b>「Pages で編集」</b>でページにして、「次の確認日の列を足して」と頼むと、<b>約30秒</b>で5行すべてに日付が入りました。期限が未定の行も、指定どおり12/23になりました')+f'''
<div class="stage">
 {sh('チャットで作った進捗表','shot-chat.png','bad fit','flex:0 0 520px')}
 {ARROW}
 {sh('ページに移して列を足したあと','shot-page.png','good','flex:1;min-height:0')}
</div>
{warn('表の中身は架空です。#5 で作った進捗表をそのまま使いました')}''',IC,W)
page(F+'b',N,'2/4','使い方：回答の下の「…」から<br><span class="hl">「Pages で編集」</span>を押す','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 380px">
  {sh('回答の下の「…」','shot-menu.png','','flex:1;min-height:0')}
  {pt(1,'「Pages で編集」を押す','右に開くので、チャットと並べて見られる')}
 </div>
 <div class="col" style="flex:1">
  {sh('右にページが開いた','shot-open.png','','flex:1;min-height:0')}
  {pt(2,'名前は会話のタイトルから付いた','表は列ごとに並べ替えや絞り込みができる形になった')}
 </div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。ページは OneDrive に保存されるファイルです')}''',IC,W)
page(F+'c',N,'3/4','ページを開いたまま頼むと、<br>チャットではなく<span class="hl">ページの表</span>が直った','surprise',f'''
<div class="stage">
 <div class="col" style="flex:0 0 560px">
  {sh('ページを開いたまま頼んだ文','shot-ask.png','fit','align-self:stretch')}
  {pt(1,'入力欄にページが「コンテキスト」として付いている','どのページを直すかを書かなくてよかった')}
  {pt(2,'足す列の名前と、日付の決め方だけを書く','未定の行の扱いも1文で指定した')}
 </div>
 <div class="col" style="flex:1">
  {sh('Copilot の返事','shot-reply.png','fit','align-self:stretch')}
  {pt(3,'直した内容を3行で返した','期限あり・期限未定・その他は変更なし')}
 </div>
</div>
<div class="prompt">足した列は「期限」と「担当」のあいだに入りました。1/8 の前日も 1/7 と正しく入っています。</div>
{warn('日付の計算は合っていましたが、表を人に渡す前に1行ずつ見直します')}''',IC,W)
page(F+'d',N,'4/4','右上の共有ボタンは、押すと<br><span class="hl">すぐにリンクができる</span>','smile',f'''
<div class="stage">
 <div class="col" style="flex:0 0 860px">
  {sh('共有ボタンを押したあと','shot-share.png','fit','align-self:stretch')}
  {pt(1,'「リンクを知っている組織のユーザーが編集できます」','確認の画面を挟まずに、編集できるリンクが作られた')}
 </div>
 <div class="side" style="flex:1;padding-top:70px">
  <div class="prompt">見せるだけにしたいときは、リンクを送る前に横の「設定」で権限を変えます。</div>
 </div>
</div>
{warn('組織名と URL はモザイクで消しています。リンクは作っただけで、誰にも送っていません')}''',IC,W)
