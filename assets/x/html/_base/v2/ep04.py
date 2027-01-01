from v2lib import *
F='m365v2-vol-04'; N=4
IC=icons('copilot.png','word.svg'); W='Microsoft 365 Copilot アプリ（Web）の実際の画面'
shot('zx3sfu',(320,395,1130,560),F+'/shot-ask.png',[((366,418,1104,500),'l')],scale=1.2)
shot('vhsovt',(330,90,1100,690),F+'/shot-report.png',[((376,405,1010,440),'l')],scale=1.0,start=2)
shot('8jt7zh',(8,186,510,222),F+'b/shot-menu.png',[((245,192,480,220),'r')],scale=1.5)
shot('ka23eh',(340,60,960,490),F+'b/shot-q.png',[((360,120,820,420),'r')],scale=1.0,start=2)
shot('fjg1x0',(345,40,940,470),F+'b/shot-plan.png',[((395,140,930,170),'l')],scale=1.0,start=3)
shot('3u23vx',(335,150,1100,380),F+'c/shot-diff.png',[((378,160,1090,290),'l')],scale=1.2)
shot('vhsovt',(330,578,1100,660),F+'c/shot-sample.png',[((376,582,1090,645),'l')],scale=1.2,start=2)
shot('l465lt',(335,140,1100,455),F+'d/shot-cite.png',[((870,258,925,284),'r'),((378,385,1090,450),'l')],scale=1.2)
page(F,N,'1/4','社内の報告書と Web をまとめて調べ、<br><span class="hl">出典付きの判断資料が約5分でできた</span>','point',
 concl('Copilot の<b>「リサーチ ツール」</b>に、社内の報告書の名前と「Web も見て」「部長向けに1ページで」と頼むと、<b>結論・社内の現状・公開事例・対策・出典</b>の順にまとまりました')+f'''
<div class="stage">
 <div class="col" style="flex:0 0 640px">
  {sh('頼んだ文','shot-ask.png','bad fit','align-self:stretch')}
  {pt(1,'社内資料の名前・Web も見ること・読む人を書いた','ファイルは添付せず、名前だけで探してもらった')}
  {pt(2,'冒頭に結論','「小規模試行は推奨するが、全社導入は効果検証後に判断する」')}
 </div>
 {ARROW}
 {sh('できたレポート（冒頭）','shot-report.png','good','flex:1')}
</div>
{warn('報告書・企画書とも、この検証のために作った架空のデータです')}''',IC,W)
page(F+'b',N,'2/4','使い方：<span class="hl">確認の質問に答える</span>と、<br>調べる順番を出してから動く','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 700px">
  {sh('左の「エージェント」から選ぶ','shot-menu.png','fit','align-self:stretch')}
  {pt(1,'「エージェント」→「リサーチ ツール」','画面の表示名。英語では Researcher')}
  {sh('送るとすぐ、確認の質問が来た','shot-q.png','','flex:1;min-height:0')}
 </div>
 <div class="col" style="flex:1">
  {sh('答えたあとに出た「リサーチ プラン」','shot-plan.png','','flex:1;min-height:0')}
  {pt(2,'目的・対象・資料の向きを聞かれる','「1はC、2はA、3はB」と番号で返せば足りる')}
  {pt(3,'「社内実績を推測で補わない」と計画に書いてある','計画は調べている途中でも見られる')}
 </div>
</div>
{warn('答えてから完成まで約5分かかりました。待つ間は別の作業ができます')}''',IC,W)
page(F+'c',N,'3/4','指定していない企画書まで読んで、<br><span class="hl">「数字が合わない」と書いてきた</span>','surprise',f'''
<div class="stage">
 <div class="col" style="flex:0 0 820px">
  {sh('レポートの最後のほう','shot-diff.png','fit','align-self:stretch')}
  {sh('レポートの冒頭','shot-sample.png','fit','align-self:stretch')}
 </div>
 <div class="side" style="flex:1;padding-top:70px">
  {pt(1,'OneDrive にあった別の企画書を見つけて照らし合わせた','月420件・30%削減などの計画値が、報告書の数字と合わないと指摘')}
  {pt(2,'報告書の「架空のサンプル」という注記を読んだ','「実際の社内実績として扱えない」と冒頭に書いた')}
 </div>
</div>
{warn('社内のファイルは、自分が開ける範囲から探します。見せたくない資料の置き場所は先に確かめます')}''',IC,W)
page(F+'d',N,'4/4','Web の数字には<span class="hl">出典</span>が付き、<br>「うちでも同じになるとは限らない」と添えた','smile',f'''
<div class="stage">
 {sh('「公開事例による裏付け」の部分','shot-cite.png','fit','flex:0 0 820px')}
 <div class="side" style="flex:1;padding-top:70px">
  {pt(1,'数字のすぐ後ろに出典のチップ','押すと元の記事が開く。最後に出典の一覧も付く')}
  {pt(2,'他社の削減率を、そのまま当てはめない書き方','「測定指標や導入環境が異なり」と理由も書いた')}
  <div class="prompt">レポートの下には「Word」「PowerPoint」「PDF」に変える押しボタンも出ました。</div>
 </div>
</div>
{warn('出典のリンクは自分で開いて、数字と日付が合っているかを確かめてから使います')}''',IC,W)
