# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary\
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})\
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})\
- STEP 4 の [tool call]： aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 バージョニング 概要'})
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎 
- やったこと：
get_lecture_summaryの公開\
mcp_sever.pyを編集し、mcpサーバーにget_lecture_summaryを公開。MCPサーバー経由で同ツールが使えることを確認。
- 結果：エージェント側の変更なしに、新たに公開したツールを呼び出し使うことができた。\
--- trace ---
[tool call]   glossary_get_lecture_summary({'lecture': 2})
[tool return] glossary_get_lecture_summary -> # 第2回 ファインチューニングとLoRA

- 取り組んだレベル：実装 
- やったこと：make_quizの公開\
上記同様make_quizツールを追加で公開。サーバー経由でツールの使用を確認。また、引数が範囲外の場合に分かりやすいメッセージが返るようツールを改良した。
1. ツール編集前\
uv run python -m app.mcp_agent --trace "第99回の内容から1つ確認クイズを出題して"\
[tool call]   glossary_make_quiz({'lecture': 99})\
[tool return] glossary_make_quiz -> 第99回の用語は見つかりませんでした。…\
[usage] 入力 5,568 tokens / 出力 80 tokens / モデル応答 2 回
2. ツールを編集\
--- trace ---
[tool call]   glossary_make_quiz({'lecture': 99})\
[tool return] glossary_make_quiz -> 講義番号 99 は範囲外です。1〜6 の整数を指定してください。…\
[usage] 入力 5,577 tokens / 出力 101 tokens / モデル応答 2 回
- 気づき・疑問：今回のツールの編集では最終的な出力にあまり差はなくコストなども大差なし。