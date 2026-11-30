# 記事⑥ Power Automate 承認フローの作り方｜Approvals コネクタの基本

- ステータス：WordPress 下書き（status=draft）。公開・予約ははる本人
- post_id：4987
- 編集URL：https://www.automate136.com/wp-admin/post.php?post=4987&action=edit
- slug：power-automate-approvals-basics ／ カテゴリ：76 ／ CTA：spot（utm_content=p4987）
- 生成元：build_article.py（`python build_article.py --push` で同じ Post を上書き）。article.html は WP 本文と同じ
- アイキャッチ：未設定

## 狙う検索語
- approvals（265）
- power automate 承認フロー（56・現在24位）
- 承認フロー 作り方

## 設計
- 2374（Forms×承認・PA45第8回）は手順の記事。こちらは「承認コネクタそのものの基本」に絞った：4アクションの違い／承認の種類5つ／設定項目／承認者への届き方／結果で分ける形／制限（30日・初回のDataverse・UTC・ゲスト）
- 内部リンク：2374・594・239（本文中とまとめ）

## 出典（2026-10-14 確認）
- https://learn.microsoft.com/ja-jp/power-automate/get-started-approvals （承認の種類5つ・前提条件・初回のDataverse・標準コネクタ・届き方）
- https://learn.microsoft.com/ja-jp/power-automate/modern-approvals （承認センター・30日超の承認は2本のフローに分ける）
- https://learn.microsoft.com/ja-jp/power-automate/approvals-howto （カスタム応答の例・作成日はGMT固定・再割り当て・キャンセル・複数承認者はセミコロン）
- https://learn.microsoft.com/ja-jp/connectors/approvals/ ／ https://learn.microsoft.com/en-us/connectors/approvals/ （アクション一覧・既知の問題：UTC、作成者表示、ゲストはメールで応答不可、Approve/Reject は大文字小文字を区別、担当者に入れられる形式）
- https://learn.microsoft.com/ja-jp/power-automate/limits-and-config （実行の継続時間30日・承認などの保留ステップも30日でタイムアウト）
- アクション名：メモリ reference_pa_connector_action_names_ja（Standard approvals＝承認を作成／承認を待機／開始して承認を待機／開始してテキストの承認を待機、コントロール＝条件／スイッチ）
- 結果の値 Approve と項目名「担当者」：既存記事 2374 の実画面スクショ

## 未確認事項
- 承認の種類のドロップダウンの表記（本文は Learn の日本語表記。デザイナーの表記と一致するか未確認）
- 設定項目「アイテム リンク」のデザイナー上の表記
- 「条件」の演算子のデザイナー上の日本語表記（本文では名前を書かず「等しいかどうかを比べる演算子（is equal to）」とした）
- Learn 日本語版 modern-approvals では条件の右辺が「承認」と訳されているが、英語版・2374 の実機では Approve。本文は Approve で書いた
- 実機での通しテストはこの記事のためには行っていない（2374 の実画面と Learn に基づく）

## スクショTODO（7件）
1. 「アクションを追加する」で Standard approvals を開き、4つのアクションが並んでいる画面
2. 「承認の種類」のドロップダウンを開いた画面（デザイナー上の表記を Learn と照合する）
3. 「開始して承認を待機」の設定パネル（承認の種類・タイトル・担当者・詳細・詳細パラメーター）
4. 承認者に届いた承認依頼メール（承認・拒否のボタンが見える状態）
5. Teams に届いた承認依頼のカード
6. make.powerautomate.com の「承認」画面（受信・送信・履歴のタブ）
7. 「条件」に「結果」と Approve を設定した画面
