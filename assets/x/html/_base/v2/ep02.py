from v2lib import *
from PIL import Image
im=Image.open(src('3v8czf')).crop((59,11,85,37)).resize((80,80),Image.LANCZOS); im.save(os.path.join(HTML,'_base/v2/ppt.png'))
F='m365v2-vol-02'
IC=f'<img src="../_base/v2/ppt.png" style="width:40px;height:40px;border-radius:8px">'+icons('word.svg','copilot.png')
W='PowerPoint for the web の実際の画面'
# 切り出し
shot('qh2e96',(1040,462,1420,632),F+'/shot-ask.png',[((1083,472,1270,498),'r'),((1082,528,1310,548),'l')],scale=2)
shot('7ag6lq',(0,96,1400,462),F+'/shot-six.png')
shot('3v8czf',(287,164,1017,575),F+'/shot-s4.png')
shot('lou2ql',(1062,190,1420,600),F+'b/shot-slash.png',[((1088,254,1340,296),'r'),((1082,568,1180,592),'r')],scale=1.4)
shot('elsjlh',(1040,140,1420,535),F+'b/shot-design.png',[((1082,198,1400,268),'l')],scale=1.2,start=3)
shot('3v8czf',(287,164,1017,575),F+'c/shot-slide4.png',[((517,308,622,334),'t'),((766,328,915,356),'b'),((700,428,980,480),'b')],scale=1.3)
shot('l9uzg5',(1062,258,1420,345),F+'c/shot-note.png',scale=1.6)
shot('l9uzg5',(287,164,1017,575),F+'d/shot-slide6.png',[((376,486,885,508),'b')],scale=1.3)
shot('l9uzg5',(1062,348,1420,436),F+'d/shot-deadline.png',scale=1.6)
# 1枚目
page(F,2,'1/4','Word の報告書を「/」で指すだけ。<br><span class="hl">部長向け6枚のスライドが、そのまま PowerPoint に</span>','point',
 concl('PowerPoint の Copilot で<b>「/」から Word の報告書を指定</b>し、<b>「部長向けに6枚で」</b>と頼むと、表・グラフ入りの6枚ができました（待ち時間は3〜4分）')+f'''
<div class="stage">
 <div style="flex:0 0 380px;display:flex;flex-direction:column;gap:8px;min-height:0">
  {sh('頼んだ文（入力欄）','shot-ask.png','bad','flex:0 0 auto','flex:0 0 auto;height:auto')}
  {pt(1,'「/」で選んだ Word のファイル','入力欄の上にチップで付く')}
  {pt(2,'「部長向けに6枚で」と、相手と枚数を書く')}
 </div>
 {ARROW}
 <div class="col" style="flex:1">{sh('できた6枚（スライド一覧の表示）','shot-six.png','good fit','align-self:stretch')}{sh('4枚目を開いたところ','shot-s4.png','good','flex:1')}</div>
</div>
{warn('数字は元の報告書と同じでした。Copilot が計算して足した数字が2つあるので、3枚目に載せています')}''',IC,W)
# 2枚目
page(F+'b',2,'2/4','頼み方：入力欄で<span class="hl">「/」を打って</span>、<br>元にするファイルを選ぶ','point',f'''
<div class="stage">
 {sh('「/」を打ったところ','shot-slash.png','','flex:0 0 400px')}
 <div class="side" style="flex:1">
  {pt(1,'候補から Word のファイルを選ぶ','ファイル名の一部を打つと絞られる。アップロードした直後のファイルは、まだ候補に出なかった')}
  {pt(2,'続けて、誰向けか・枚数・入れたいものを書く')}
  <div class="prompt">以下についてのプレゼンテーションを作成する：<b>/ヘルプデスク運用報告書_上期</b>。<b>部長向けに6枚</b>で。<b>数字は表かグラフ</b>にして、最後に<b>下期にやることを1枚</b>入れてください。</div>
  <div style="display:flex;gap:8px;flex:1;min-height:0">{sh('送ると、デザインを聞かれた','shot-design.png','','flex:0 0 400px')}<div class="col" style="flex:1">{pt(3,'3案から1つ選んで「確認」','選ぶと作り始める。今回はネイビー・エグゼクティブ')}</div></div>
 </div>
</div>
{warn('入力欄の上は「編集を許可する」の状態で頼みました。元にした報告書は、架空の数字で作った Word です')}''',IC,W)
# 3枚目
page(F+'c',2,'3/4','できたスライドの数字を、<br><span class="hl">元の報告書と見比べる</span>','surprise',f'''
<div class="stage">
 {sh('4枚目「対応時間」','shot-slide4.png','fit','flex:0 0 720px')}
 <div class="side" style="flex:1">
  {pt(1,'5.4日・1.6日','元の報告書の数字のまま')}
  {pt(2,'一次回答 2.1時間・目標4時間以内','元の報告書の数字のまま')}
  {pt(3,'「約3.4倍」は Copilot が計算して足した','5.4÷1.6＝3.375。元の文書には無い数字')}
  {sh('Copilot の説明（抜粋）','shot-note.png','fit','align-self:stretch')}
 </div>
</div>
{warn('見出しは「結論が分かる文」にしたと Copilot が書いています。言い過ぎていないかは、自分で読んで直します')}''',IC,W)
# 4枚目
page(F+'d',2,'4/4','元の文書の<span class="hl">古い期限も、そのまま載る</span>。<br>Copilot の一言を読んでから使う','think',f'''
<div class="stage">
 {sh('6枚目「下期の取り組み」','shot-slide6.png','bad fit','flex:0 0 720px')}
 <div class="side" style="flex:1">
  {pt(1,'依頼事項に「11月14日までに」と載った','報告書にあった期限をそのまま写している')}
  {sh('Copilot の最後の説明','shot-deadline.png','','flex:0 0 auto','flex:0 0 auto;height:auto')}
  <div class="prompt">Copilot 自身が「現在は12月下旬なので、期限が過ぎています。最新の日付に直す必要があるか、確認をお願いします」と書いてきました。</div>
 </div>
</div>
{warn('元の文書の日付・数字・名前は、そのままスライドに入ります。出す前に、期限と宛先を今の情報に直します')}''',IC,W)
