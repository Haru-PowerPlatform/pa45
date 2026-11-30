# Power Automate で承認がいま誰で止まっているかを台帳に書く

- ステータス：**下書き（status=draft）**。公開・予約ははる本人
- post_id：5058
- 編集URL：https://www.automate136.com/wp-admin/post.php?post=5058&action=edit
- slug：power-automate-approval-status-ledger ／ カテゴリ：76 ／ CTA：spot（utm_content=p5058）
- 生成元：build_article.py（`python build_article.py --push` で同じ Post を上書き）。article.html は WP 本文と同一
- 本文の画像：X技術Tips Vol.136 のスライド PNG（assets/x/html/vol-136・vol-136b）を media 5056・5057 として掲載
- アイキャッチ：make_eyecatch.py → assets/eyecatch-5058.png（media 5060 を featured に設定済み。型＝_brief/make_eyecatches_2026-10.py を import するだけで元は変更していない）
- 2026-10-17 作成（X技術Tips Vol.136 → ハウツー記事。約7,800字）

## 狙う検索語（未計測）
- power automate 承認 進捗 ／ 承認を作成 承認を待機 ／ 承認 状況 sharepoint リスト

## 既存記事との分担
- 5046（承認者を上司に自動で決める・下書き）＝**誰に頼むか**。本記事＝**頼んだ承認がいまどこにあるかを台帳で見える化**。上司の取得は一切出していない
- 4987（Approvals コネクタの基本・下書き）＝4アクションの紹介で「承認を作成／承認を待機は分けたいときに使う」と1段落触れるだけ。台帳への書き込みはなし
- 2780（承認エスカレーション 第18回）＝作成/待機の分割を**催促**に使う。本記事は分割を**台帳への書き込み**に使う。本文で 2780 にリンクして役割を分けた
- 2697（経費申請 総復習 第10回）＝承認の**後**に記録。本記事は承認の**待ち中**に記録
- 内部リンク：2374（承認フロー第8回）・2780・2697・1340（日付計算まとめ）。4987・5046 は未公開のためリンクしていない（公開後に足すとよい）

## 出典（2026-10-17 に開いて確認）
- https://learn.microsoft.com/en-us/connectors/approvals/ （Standard・Create an approval＝完了を待たない／Wait for an approval＝Approval ID 必須／タイムスタンプは常に UTC／承認の詳細には常にフロー作成者／Approve・Reject は大文字小文字を区別）
- https://learn.microsoft.com/en-us/connectors/sharepointonline/ （Standard・When an item is created・Update item）
- https://learn.microsoft.com/en-us/power-automate/limits-and-config （Run duration 30 days・承認のような待ちステップも含み、30日後に待ちステップはタイムアウト）
- https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference （utcNow・convertFromUtc の構文と第3引数 format）
- https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/default-time-zones （Japan＝Tokyo Standard Time・UTC+09:00）
- アクション名：メモリ reference_pa_connector_action_names_ja（項目が作成されたとき／アイテムが作成または変更されたとき／承認を作成／承認を待機／開始して承認を待機／項目の更新、コネクタ表示「Standard approvals」）
- 「担当者」の欄名：4987 の記述（PA45 第8回の画面では「担当者」、Learn ja では「割り当て先」）

## スライドとの食い違い（記事はメモリの正に合わせた）
- スライド vol-136・136b の「承認を待つ」→ デザイナーの正は「承認を**待機**」。vol-136b の「開始して承認を待つ」→「開始して承認を待機」
- スライドは依頼日時に utcNow() をそのまま入れているが、記事は 1行テキスト列＋`convertFromUtc(utcNow(), 'Tokyo Standard Time', 'yyyy/MM/dd HH:mm')` にした（日付と時刻の列に UTC を入れたときの表示を一次情報で確かめられなかったため。本文にもそう書いた）
- スライド側の修正は別担当（x-tips-board 作業中のため触っていない）

## 未確認事項（実機で確かめたい）
- 実機での通し実行はしていない（Learn の仕様に基づく構成）
- 「承認を作成」の出力の日本語名「承認 ID」と、「承認を待機」の欄名「承認 ID」（Learn は出力 dynamic）
- `outputs('承認を待機')?['body/outcome']`・`['body/completionDate']` のパス（Learn は TextSuggestion 出力でのみ completionDate を記載）
- 承認の種類「承認/拒否 - 最初に応答」の表記（5046・4987 でも要確認扱い）
- **30日対策**：アクションの タイムアウト（Action timeout・P25D）＋実行条件「タイムアウトしました」の組み方は**コミュニティ情報のみ**で Learn 未確認。本文にも「要確認」と明記し、PT10M で試す手順を書いた。実行条件の日本語表記も未確認
- 日付と時刻の種類の列に UTC を入れたときの表示（サイトの地域設定に従うというのはコミュニティ情報のみ）
- 承認者が承認アプリで再割り当てしたとき、台帳の承認者が古いままになる点（フローの作りからの推論）

## スクショTODO（10件・はるが撮る）
1. 申請台帳のリスト（タイトル・承認者メール・状態・承認者・依頼日時・完了日時・コメント）
2. 「項目が作成されたとき」の設定パネル
3. 「承認を作成」の設定パネル（承認の種類・タイトル・担当者・詳細）
4. 「承認を作成」の下の「項目の更新」（状態＝承認待ち・承認者・依頼日時の式）
5. 「承認を待機」の設定パネル（承認 ID）
6. 「承認を待機」の下の「項目の更新」（状態に if の式、完了日時に convertFromUtc）
7. 申請台帳の「承認待ち」ビュー（依頼日時の古い順）
8. 承認待ちの間のテスト実行画面（「承認を待機」で実行中、手前の「項目の更新」は緑）
9. 承認後の申請台帳（承認済み・完了日時・コメント）
10. タイムアウト時だけ動く「項目の更新」と実行条件の設定
※ 承認者はテスト用アカウントで撮る。人名は架空、実名・テナント名はマスク

## 公開前にはるが確認すること
- スクショ10件の差し替え
- 未確認事項を実機で1回通す（特に承認 ID の動的コンテンツ名、outcome/completionDate のパス、タイムアウト分岐）

## 2026-10-18 文体見直し（夜間バッチ 3-3）
- 丁寧語（です/ます）の3文連続をなくした（体言止め・2文の連結）。内部リンクの案内文を「→ リンク」型に統一
- build_article.py を直して --push（status=draft のまま）。REST で style 保持・空p 0・本文一致を確認
- 変更前の生成元のコピーは一時領域（scratchpad の bak-<post_id>.py）にのみ保存

## 2026-11-30 実機メモ（発信1・Edge 拡張でデザイナー操作）
- フロー「ブログ 申請台帳への承認の記録 デモ」id e1e97850-420e-126f-4d92-380e0575fefd（PA45 Demo）。リスト「申請台帳」＝PowerAutomate45 サイト
- 承認の種類の表示＝「承認/拒否 - 最初に応答」（記事どおり）
- 担当者の欄は既定がユーザー検索。動的コンテンツを入れるには欄の右の歯車→「動的なコンテンツを使用する」に切り替える
- 保存後に開き直すと、チップは内部名（Title・ApproverEmail）で表示される
- 「承認を作成」の動的コンテンツ＝承認者 承認者名／承認者 承認者の電子メール／応答リンク／Teams のアダプティブ カード／承認 ID（説明文は「承認の名前」）など15件
- 「承認を待機」の動的コンテンツ「回答数 コメント」は配列。選ぶと「項目の更新 1」が For each に自動で入る（shots/06b）。記事は first(...)?['comments'] の式に変更
- 2つ目の「項目の更新」の既定名は「項目の更新 1」
- 式エディターは first(...)?['comments'] や outputs(...)?['body/responses']?[0]?['comments'] に「この式には問題があります」を出す。通ったのは body('承認を待機')?['responses'][0]?['comments']（保存後のチップ表示は outputs(...)）
- 保存直後は詳細パラメーターの欄名が Item/Title・Item/Status のような内部名で表示され、開き直すと日本語に戻る
- テスト 2026-11-30 21:07：申請2件→2件とも「承認待ち」・承認者・依頼日時 2026/11/30 21:07（JST）が書き込まれ、承認を待機で実行中。リストURLは /Lists/List23（REST作成のため）
- 並列分岐は＋を右クリック→「並列分岐を追加する」。3つ目は既定名「項目の更新 2」
- 実行条件は 設定タブ→「この後に実行する」→ 承認を待機 を展開 → 成功しました／タイムアウトした／スキップ済みである／失敗しました。「タイムアウトした」だけにすると線が点線（オレンジ）になる
- タイムアウトは 承認を待機 の 設定→全般→「アクションのタイムアウト」（ISO 8601）
- テスト項目3「会議用モニターの購入（佐藤）」を 21:13 JST に追加（PT10M で期限切れを確かめる用）
- 2026-11-30 21:23:54 PT10M の実機テスト結果：項目3が「期限切れ」に書き換わった。実行画面は 承認を待機＝10分2秒でタイムアウト（ActionTimedOut）／項目の更新 1＝スキップ（0秒）／項目の更新 2＝成功（0.2秒）。ただし実行全体の状況は「失敗」（フロー実行に失敗しました）。shots/12・13
- フローのタイムアウトは PT10M のまま（記事は P25D を推奨。テストで再利用するときは10分で期限切れになる）
