from v2lib import *
F='m365v2-vol-10'; N=10
IC=icons('copilot.png','agent.png'); W='Microsoft 365 Copilot アプリ（Web）のエージェント ビルダーの実際の画面'
shot('h4df4n',(362,318,1138,484),F+'/shot-ask.png',[],scale=1.0)
shot('07ucxg',(622,165,1385,590),F+'/shot-answer.png',[((632,240,1160,300),'b'),((632,492,940,520),'b')],scale=1.0)
shot('h4df4n',(362,318,1138,484),F+'b/shot-ask.png',[((378,335,1120,420),'b')],scale=0.9)
shot('llp5lk',(585,95,1395,590),F+'b/shot-draft.png',[((668,110,1300,225),'b'),((612,340,1350,580),'t')],scale=0.9,start=2)
shot('5gexf0',(598,268,1385,592),F+'c/shot-rule.png',[((635,407,1345,447),'t'),((635,447,1345,487),'b'),((1270,288,1316,324),'l')],scale=1.0)
shot('ilz7da',(598,340,1385,600),F+'d/shot-empty.png',[((790,445,920,473),'b')],scale=0.85)
shot('v3t1m1',(598,50,1385,470),F+'d/shot-added.png',[((640,365,915,402),'r')],scale=0.85,start=2)
page(F,N,'1/4','<span class="hl">社内資料にだけ答える</span>エージェントを、<br>やりたいことを書くだけで作る','point',
 concl('エージェント ビルダーに「この資料だけを根拠に答えて」と書くと、<b>約45秒</b>で下書きができました。資料にある質問には件数と出典を、資料にない質問には<b>「資料にはありません」</b>と返しました')+f'''
<div class="stage">
 {sh('書いた文','shot-ask.png','bad fit','flex:0 0 470px')}
 {ARROW}
 {sh('できたエージェントに2つ聞いた','shot-answer.png','good','flex:1;min-height:0')}
</div>
{warn('資料は架空の運用報告書です。ナレッジに資料を足すのは自分で行いました（4枚目）')}''',IC,W)
page(F+'b',N,'2/4','使い方：エージェントの<span class="hl">「新しいエージェント」</span>で<br>答え方を文で書く','point',f'''
<div class="stage">
 <div class="col" style="flex:0 0 470px">
  {sh('最初に書いた文','shot-ask.png','fit','align-self:stretch')}
  {pt(1,'根拠にする資料の名前と、ないときの返し方を書く','返し方は一字一句そのまま書いた')}
 </div>
 <div class="col" style="flex:1">
  {sh('約45秒でできた下書き','shot-draft.png','','flex:1;min-height:0')}
  {pt(2,'名前・説明・指示（③）まで書かれた','左のチャットで続けて直しを頼める。指示の中身は3枚目')}
 </div>
</div>
{warn('Microsoft 365 Copilot のライセンスで試しました。右上の「作成」を押すまでは下書きのままです')}''',IC,W)
page(F+'c',N,'3/4','書いた1文が、<br><span class="hl">守るルール</span>として指示に入った','surprise',f'''
<div class="stage">
 <div class="col" style="flex:0 0 880px">
  {sh('自動で書かれた指示（基本方針）','shot-rule.png','fit','align-self:stretch')}
 </div>
 <div class="side" style="flex:1;padding-top:70px">
  {pt(1,'Web・メール・Teams・一般知識を根拠にしない','「だけ」と書いた部分が、具体的な除外に直された')}
  {pt(2,'記載がないときの返し方','資料が開けないときも同じ文で返すと書かれた')}
  {pt(3,'ペンのボタンで指示を直接直せる','足りないルールはここに書き足す')}
 </div>
</div>
{warn('指示どおりに答えるかは、プレビューで資料にある質問とない質問の両方を聞いて確かめます')}''',IC,W)
page(F+'d',N,'4/4','注意：資料の名前を書いても、<br><span class="hl">ナレッジは空のまま</span>だった','smile',f'''
<div class="stage">
 <div class="col" style="flex:0 0 500px">
  {sh('下書き直後のナレッジ','shot-empty.png','bad fit','align-self:stretch')}
  {pt(1,'「ナレッジの追加」で資料を検索して選ぶ','この操作は自分で行った')}
 </div>
 {ARROW}
 <div class="col" style="flex:1">
  {sh('資料を1つ足したあと','shot-added.png','good fit','align-self:stretch')}
  {pt(2,'クラウド ファイルがオンになり、資料が1件入った','このあとプレビューで答えを確かめた')}
 </div>
</div>
{warn('同僚に渡す前に、答えてほしくない質問も数個聞いて、返し方を見ておきます')}''',IC,W)
