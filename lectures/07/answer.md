# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "i2+E1BjWjPbR/epVBL9zyipYNUwFNI/aiULW4oGIrTw="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }

```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E2GNCEPNHOQQFO"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-04T11:12:48.111000+00:00 2026/12/04/[$LATEST]09a9400a6f99403f8843edca12161be0 Using model: us.amazon.nova-lite-v1:0
2026-12-04T11:12:48.893000+00:00 2026/12/04/[$LATEST]09a9400a6f99403f8843edca12161be0 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! How can I assist you today? If you have any questions or need information on a particular topic, feel free to ask. Whether it's about science, technology, history, orsomething else, I'm here to help."}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 50, "totalTokens": 51, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-04T11:12:48.912000+00:00 2026/12/04/[$LATEST]09a9400a6f99403f8843edca12161be0 REPORT RequestId: 5b648c27-fa40-4e64-8dfa-2b18ccc767b0    Duration: 2685.11ms      Billed Duration: 3055 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 369.07 ms
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎
- やったこと：STEP 5 まで実施。ログイン前の API が HTTP 401 になること、ログイン後の質問に Bedrock から回答が返ること、Lambda のログを確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

  - **動作**：`us.amazon.nova-lite-v1:0` を使用し、`hello` への回答を確認した。Bedrock の `usage` は入力 1 tokens・出力 50 tokens（合計 51 tokens）。Lambda の `REPORT` は実行時間 2,685.11 ms（課金対象 3,055 ms）、初期化 369.07 ms、最大メモリ使用量 90 MB / 128 MB。
  - **公開範囲**：画面の CloudFront URL は URL を知っていれば誰でも開けるが、画面ファイルの S3 バケットは直接公開されず CloudFront 経由のみ。チャット API（`POST /chat`）は Cognito の認証が必要で、ログインせず呼ぶと HTTP 401。サインアップ機能はなく、Terraform の `allowed_emails` に登録され招待された利用者だけがログインして質問できる。
  - **構成**（`AWS_PROFILE=lecture-practical-ai-engineering` を指定して `terraform state list` で確認）。画面配信は `aws_cloudfront_distribution.website` と `aws_cloudfront_origin_access_control.website`、画面ファイルの保存は `aws_s3_bucket.website`・`aws_s3_bucket_public_access_block.website`・`aws_s3_bucket_cors_configuration.website`・`aws_s3_bucket_policy.website`・`aws_s3_object.index_html`・`aws_s3_object.config_js`・`aws_s3_object.frontend[...]`（2 オブジェクト）。認証は `aws_cognito_user_pool.chatbot`・`aws_cognito_user.allowed[0]`・`aws_cognito_user_pool_client.chatbot`。API 入口は `aws_api_gateway_rest_api.chatbot`・`aws_api_gateway_resource.chat`・`aws_api_gateway_authorizer.cognito`・`aws_api_gateway_method.chat_post`・`aws_api_gateway_integration.chat_post`・`aws_api_gateway_deployment.chatbot`・`aws_api_gateway_stage.prod` と、CORS 用 OPTIONS 関連リソース、`aws_lambda_permission.api_gateway`。アプリ処理は `aws_lambda_function.chat`・`aws_iam_role.chat_lambda`・`aws_iam_role_policy.chat_lambda_bedrock`・`aws_iam_role_policy_attachment.chat_lambda_basic`。回答生成は Lambda から呼ぶ Amazon Bedrock（独立した Terraform リソースではない）、ログは `aws_cloudwatch_log_group.chat_lambda`。state 用 S3 バケットは Terraform backend の保存先で、このアプリの state list には含まれない。
  - **月額試算（推論のみ）**：利用者 100 人 × 1 日 10 回 × 20 日 = 20,000 回/月と仮定。STEP 5 の 1 回分のログ（入力 1・出力 50 tokens）を毎回使うと仮定し、`us.amazon.nova-lite-v1:0` の Amazon Bedrock 標準オンデマンド料金（米国東部・バージニア北部、入力 $0.06 / 100 万 tokens、出力 $0.24 / 100 万 tokens）で計算した。`20,000 × ((1 × $0.06 / 1,000,000) + (50 × $0.24 / 1,000,000)) = $0.2412/月`。無料利用枠の適用条件はアカウントの作成時期・対象サービス等で異なるため別途確認が必要。Lambda・API Gateway・CloudFront・S3・CloudWatch Logs の料金もこの試算には含めていない。

- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツールは料金計算と記録の整理に使用。
- 気づき・疑問：ログの入力 1 token・出力 50 tokens は短い質問 1 回の値なので、月額試算の前提としては小さい。会話履歴が長くなる場合や回答が長くなる場合は tokens 数を実測し直す必要がある。上の金額は推論だけの概算で、アプリ全体の月額ではない。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
- plan の差分（最後の行と、変わるリソース）：
- 変更の前後の結果（同じ質問での違い）：
- 戻し方と、戻した結果：

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
