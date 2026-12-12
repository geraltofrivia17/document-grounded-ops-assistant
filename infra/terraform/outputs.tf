output "demo_url" {
  description = "Public address of the demo page"
  value       = aws_lambda_function_url.demo.function_url
}

output "openai_key_parameter" {
  description = "Create this SecureString in Systems Manager > Parameter Store with the OpenAI key"
  value       = local.key_parameter
}

output "limits_table" {
  description = "DynamoDB table holding the demo's daily and monthly counters"
  value       = aws_dynamodb_table.limits.name
}
