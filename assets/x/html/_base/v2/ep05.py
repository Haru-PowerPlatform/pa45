from v2lib import *
F='m365v2-vol-05'; N=5
IC=icons('teams.svg','copilot.png'); W='Teams と Microsoft 365 Copilot アプリ（Web）の実際の画面'
shot('7b11ni',(655,380,1365,632),F+'/shot-chat.png',[],scale=1.0,mask=[(1085,440,1362,476)])
shot('720u7t',(340,270,1165,635),F+'/shot-table.png',[((1010,552,1123,588),'r'),((906,590,1008,632),'l')],scale=1.0)
shot('97w9g2',(383,262,1102,447),F+'b/shot-ask.png',[((396,300,1062,385),'t')],scale=1.1)
shot('zpm82l',(430,230,660,520),F+'b/shot-menu.png',[((440,428,625,460),'r')],scale=1.1,start=2)
shot('iuqc9m',(305,40,1130,445),F+'c/shot-today.png',[((356,185,790,212),'r'),((360,228,1124,365),'l')],scale=1.0)
shot('720u7t',(340,370,1130,635),F+'c/shot-miss.png',[((1010,552,1123,588),'l'),((906,590,1008,632),'l')],scale=1.0,start=3)
shot('wl9k9s',(316,44,1116,690),F+'d/shot-sched.png',[((350,318,1030,505),'l'),((355,563,660,592),'l')],scale=1.0)
page(F,N,'1/4','Teams にためた進捗メモから、<br><span class="hl">進捗表と「今日やること」</span>を作らせる','point',
 concl('Teams の自分用チャットに書きためた<b>5件のメモ</b>を、Copilot に「進捗表にして」と頼むと、<b>期限が近い順の表</b>と<b>今日やること3つ</b>が返ってきました。約20秒です')+f'''
<div class="stage">
 {sh('Teams の自分用チャット（架空のメモ）','shot-chat.png','bad fit','flex:0 0 560px')}
 {ARROW}
 <div class="col" style="flex:1">
  {sh('Copilot が作った進捗表','shot-table.png','good fit','align-self:stretch')}
  {pt(1,'担当を書いていない行は「未記載」','人の名前を推測で入れていない')}
  {pt(2,'期限がない行は「未定」','知らない日付を埋めずに空けておいた')}
 </div>
</div>
{warn('メモも人名も架空です。モザイクの行は、打ち直す前に消した自分のメッセージです')}''',IC,W)
page(F+'b',N,'2/4','使い方：一度頼んで形が決まったら、<br><span class="hl">「これをスケジュール」</span>で毎日に','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 720px">
  {sh('Copilot に頼んだ文','shot-ask.png','fit','align-self:stretch')}
  {pt(1,'どこのメモか・表の列・並べ方・最後に何を足すかを書く','上の「Work IQ」を押して、社内のデータを読める状態にしておく')}
 </div>
 <div class="col" style="flex:1">
  {sh('回答の下の「…」','shot-menu.png','','flex:1;min-height:0')}
  {pt(2,'「…」→「これをスケジュール」','同じ依頼文が、そのまま予約の画面に入る')}
 </div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。表示は「Copilot」アプリ（Web）のものです')}''',IC,W)
page(F+'c',N,'3/4','分からない所は<span class="hl">空けたまま</span>にして、<br>今日の確認先まで名前で書いた','surprise',f'''
<div class="stage">
 <div class="col" style="flex:0 0 820px">
  {sh('表の下に出た「今日やること」','shot-today.png','fit','align-self:stretch')}
 </div>
 <div class="side" style="flex:1;padding-top:70px">
  {pt(1,'出典は Teams の自分用チャット','押すと元のメモに戻れる')}
  {pt(2,'期限の近い順に、誰に何を確かめるかを書いた','「佐藤さんに12/24までの完了見込みを確認」')}
  <div class="prompt">最後に「アクセス権設定の期限が未定なので、早めに確定させることをおすすめします」とも添えていました。</div>
 </div>
</div>
{warn('メモに書いていないことは出てきません。期限と担当は、メモに書くときに入れておきます')}''',IC,W)
page(F+'d',N,'4/4','予約の画面で<span class="hl">開始日・時刻・曜日・終了日</span>を選ぶと、<br>結果がメールでも届く','smile',f'''
<div class="stage">
 {sh('「タスクのスケジュール」の画面','shot-sched.png','','flex:0 0 640px')}
 <div class="side" style="flex:1;padding-top:70px">
  {pt(1,'時刻と曜日を選ぶ','今日を開始日にすると、選べる時刻は今より後だけだった')}
  {pt(2,'「タスクが完了したときにメールを受信する」','朝のメールで進捗表を受け取れる')}
  <div class="prompt">終了日は最初から入っていました（この画面では2週間後）。期限のある仕事に合わせて変えます。</div>
 </div>
</div>
{warn('今回は保存せずに画面を閉じました。予約した実行で Teams のメモまで読むかは、まだ確かめていません')}''',IC,W)
