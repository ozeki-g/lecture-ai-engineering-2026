# 第8回 解答

## 演習

<!-- 終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1〜3 の判定（合格／不合格）：
1. STEP1：合格
2. STEP2：不合格
3. STEP3：合格
- STEP 2 で不合格になった原因（run の比較とトレースから分かったこと）：
search_materialsの出力の時点ではpageも返っている。しかしLLMの出力ではpage表記が省略されている。指示の変更に伴って出力が退行してしまった。
- 気づき・疑問：
このような変更は頻繁に行い得ると考える。このようなゲートを用意して予期せぬ改悪を検知・修正できるようにする仕組みは必要不可欠。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：取り出したページがすべて retrieved に含まれていれば合格、とするルールを、返す辞書に足した。
- 結果：検索していないページを出典にした回答は不合格になることを確認した。ゲートは通過した。\
{'citation': True, 'searched': True, 'no_search_error': True, 'expected_lecture': True, 'cited_pages_retrieved': True}\
{'citation': True, 'searched': True, 'no_search_error': True, 'expected_lecture': True, 'cited_pages_retrieved': False}\
[判定] 合格：退行ケースはすべて合格しました
