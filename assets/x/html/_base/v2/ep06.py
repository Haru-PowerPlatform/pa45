from v2lib import *
F='m365v2-vol-06'; N=6
IC=icons('excel.svg','copilot.png'); W='Microsoft 365 Copilot アプリ（Web）の「アナリスト」の実際の画面'
shot('ixzin4',(340,45,1120,425),F+'/shot-concl.png',[((385,170,780,335),'r')],scale=1.0)
shot('rennxt',(348,100,1117,556),F+'/shot-chart1.png',[((900,215,980,260),'r')],scale=1.0)
shot('8nip3r',(320,160,1125,615),F+'b/shot-agent.png',[((325,165,545,212),'r')],scale=1.0)
shot('log97d',(351,279,1118,494),F+'b/shot-ask.png',[((372,312,557,360),'r'),((372,380,1085,430),'b')],scale=1.0,start=2)
shot('dsown2',(348,100,1117,556),F+'c/shot-chart2.png',[],scale=1.0)
shot('mom9a3',(348,100,1117,556),F+'c/shot-chart3.png',[],scale=1.0)
shot('s1qwqq',(340,100,1120,320),F+'d/shot-note.png',[((365,185,955,211),'r'),((365,213,975,239),'r')],scale=1.0)
shot('dnejje',(340,50,1120,560),F+'d/shot-plan.png',[((355,262,835,345),'r')],scale=1.0,start=3)
page(F,N,'1/4','Excel のログを渡して3つ聞くと、<br><span class="hl">結論とグラフ3枚</span>が返ってきた','point',
 concl('架空の問い合わせログ<b>1,039件</b>をアナリストに渡し、増えている分類・時間がかかる分類・曜日の偏りを聞くと、<b>約1分</b>で結論とグラフが出ました。元データで数え直すと、<b>件数と平均時間は全部一致</b>しました')+f'''
<div class="stage">
 {sh('最初に出た結論','shot-concl.png','good fit','flex:0 0 560px')}
 {ARROW}
 <div class="col" style="flex:1">
  {sh('グラフ①：分類ごとの月別件数','shot-chart1.png','good fit','align-self:stretch')}
 </div>
</div>
{warn('ログも数字も架空です。自分で作ったデータなので、答えを数え直して確かめました')}''',IC,W)
page(F+'b',N,'2/4','使い方：<span class="hl">アナリスト</span>を開いて、<br>ファイルを付けて聞きたいことを並べる','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 560px">
  {sh('アナリストの画面','shot-agent.png','fit','align-self:stretch')}
  {pt(1,'左の「エージェント」の一覧にない時は、「その他のエージェント」から開く','Microsoft が作ったエージェント')}
 </div>
 <div class="col" style="flex:1">
  {sh('ファイルを付けて頼んだ文','shot-ask.png','fit','align-self:stretch')}
  {pt(2,'「＋」から Excel を付ける','付けたファイルは OneDrive にコピーされると表示された')}
  {pt(3,'聞きたいことを番号で並べる','「グラフ付きで」「来月やることを2つ」まで書いた')}
 </div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。答えが出るまで約1分かかりました')}''',IC,W)
page(F+'c',N,'3/4','時間がかかる分類と曜日の偏りも、<br><span class="hl">色を分けたグラフ</span>で出た','surprise',f'''
<div class="stage">
 {sh('グラフ②：分類ごとの平均対応時間','shot-chart2.png','good fit','flex:1')}
 {sh('グラフ③：曜日ごとの1日あたり件数','shot-chart3.png','good fit','flex:1')}
</div>
<div class="prompt">一番長いネットワーク（55.7分）と一番多い月曜（11.79件）を、指定していないのにオレンジで目立たせていました。</div>
{warn('グラフの数字は、元の Excel から集計し直した値と一致しました')}''',IC,W)
page(F+'d',N,'4/4','12月が途中までなことや祝日の扱いを、<br><span class="hl">自分から断っていた</span>','smile',f'''
<div class="stage">
 <div class="col" style="flex:0 0 620px">
  {sh('最後の「分析上の注意点」','shot-note.png','fit','align-self:stretch')}
  {pt(1,'12月は18日までなので、月の比較に注意','途中の月をそのまま比べないよう書いていた')}
  {pt(2,'祝日を除かずに計算した','計算のしかたまで書いてある')}
 </div>
 <div class="col" style="flex:1">
  {sh('来月やることの提案','shot-plan.png','fit','align-self:stretch')}
  {pt(3,'提案は、すぐ動ける作業3つに分けてあった','下には効果を測る指標も付いていた')}
 </div>
</div>
{warn('提案は一般的な内容です。原因はログに無いので、現場に聞いてから決めます')}''',IC,W)
