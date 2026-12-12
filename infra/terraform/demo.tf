# Public demo of the assistant: one Lambda function with a public function URL, a DynamoDB table
# holding the daily question count and the month's estimated spend (limits in
# config/settings.toml, [demo]). The OpenAI key is an SSM SecureString that the owner creates in
# the AWS console under the name below. Terraform does not manage it, so the key is never in this
# code or in the Terraform state; the function is only allowed to read that one parameter.

locals {
  name          = "ops-assistant-demo"
  key_parameter = "/${local.name}/openai-api-key"
  key_param_arn = "arn:aws:ssm:${var.region}:${data.aws_caller_identity.current.account_id}:parameter${local.key_parameter}"
}

data "aws_caller_identity" "current" {}

resource "aws_dynamodb_table" "limits" {
  name           = "${local.name}-limits"
  billing_mode   = "PROVISIONED"
  read_capacity  = 1
  write_capacity = 1
  hash_key       = "pk"

  attribute {
    name = "pk"
    type = "S"
  }
}

resource "aws_cloudwatch_log_group" "demo" {
  name              = "/aws/lambda/${local.name}"
  retention_in_days = var.log_retention_days
}

resource "aws_iam_role" "demo" {
  name = local.name
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
      Action    = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy" "demo" {
  name = "${local.name}-access"
  role = aws_iam_role.demo.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect   = "Allow"
        Action   = ["dynamodb:UpdateItem", "dynamodb:GetItem"]
        Resource = aws_dynamodb_table.limits.arn
      },
      {
        Effect   = "Allow"
        Action   = "ssm:GetParameter"
        Resource = local.key_param_arn
      },
      {
        Effect   = "Allow"
        Action   = ["logs:CreateLogStream", "logs:PutLogEvents"]
        Resource = "${aws_cloudwatch_log_group.demo.arn}:*"
      },
    ]
  })
}

resource "aws_lambda_function" "demo" {
  function_name    = local.name
  role             = aws_iam_role.demo.arn
  runtime          = "python3.13"
  architectures    = ["x86_64"]
  handler          = "run.sh"
  filename         = var.package
  source_code_hash = filebase64sha256(var.package)
  memory_size      = var.memory_mb
  timeout          = 60
  layers = [
    "arn:aws:lambda:${var.region}:753240598075:layer:LambdaAdapterLayerX86:${var.web_adapter_layer_version}",
  ]

  environment {
    variables = {
      AWS_LAMBDA_EXEC_WRAPPER      = "/opt/bootstrap"
      AWS_LWA_PORT                 = "8080"
      AWS_LWA_READINESS_CHECK_PATH = "/"
      AWS_LWA_ASYNC_INIT           = "true"
      OPS_SETTINGS                 = "/var/task/config/settings.toml"
      OPS_EMBEDDING_CACHE_DIR      = "/tmp/index"
      OPS_BUDGET_TABLE             = aws_dynamodb_table.limits.name
      OPS_OPENAI_KEY_PARAMETER     = local.key_parameter
    }
  }

  depends_on = [aws_cloudwatch_log_group.demo, aws_iam_role_policy.demo]
}

resource "aws_lambda_function_url" "demo" {
  function_name      = aws_lambda_function.demo.function_name
  authorization_type = "NONE"
}

resource "aws_lambda_permission" "url_invoke" {
  statement_id           = "PublicFunctionUrl"
  action                 = "lambda:InvokeFunctionUrl"
  function_name          = aws_lambda_function.demo.function_name
  principal              = "*"
  function_url_auth_type = "NONE"
}

resource "aws_lambda_permission" "url_invoke_function" {
  statement_id             = "PublicFunctionUrlInvokeFunction"
  action                   = "lambda:InvokeFunction"
  function_name            = aws_lambda_function.demo.function_name
  principal                = "*"
  invoked_via_function_url = true
}
