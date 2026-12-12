# Public demo

The demo page runs on AWS Lambda at
https://thkfrlkqgl3tnvjyhv7qg2fhbu0drrym.lambda-url.eu-north-1.on.aws/

It is the same service as `python -m ops_assistant serve`, over the fictional Fernhollow handbook, with embedding retrieval and `gpt-6-luna`.

## Limits

Each question costs money with OpenAI, so the public demo has two limits (`[demo]` in `config/settings.toml`):

- **50 questions a day** (UTC). The 51st gets an HTTP 429 with the category `demo_limit`, and the page says when it resets.
- **$1.00 a month** of estimated OpenAI spend. Before each question, the worst case for one answer ($0.002: 6,000 input and 2,800 output tokens at the listed prices, against an output limit of 800 tokens) is reserved against the month's total. Afterwards the reservation is replaced by the answer's estimated cost. A question is refused if the reservation would take the total past $1.00, so the estimated total never passes it.

The counters are in a DynamoDB table and are changed only by conditional updates. Every Lambda instance sees the same totals, and two requests at once cannot both take the last place ([budget.py](../src/ops_assistant/budget.py)). The page shows how many questions are left today; `/health` reports the counters.

The estimate comes from the token counts OpenAI returns and the prices in `config/settings.toml` (checked 28 October 2026). For a second limit that does not depend on the estimate, the demo's OpenAI key can also be given a monthly hard limit in the OpenAI dashboard.

Locally, in tests and in the evaluation there is no table, so no limit applies.

## How it runs

| Part | What it is |
|---|---|
| Package | `python scripts/build_lambda.py` builds `build/lambda.zip` (24.5 MB; 81.1 MB unzipped): Linux wheels of the runtime dependencies, the package, `config/`, the handbook and the cached handbook embeddings |
| Function | Lambda, Python 3.13, 1,024 MB, behind AWS's Lambda Web Adapter layer, with a public function URL |
| Start-up | [lambda_start.py](../src/ops_assistant/lambda_start.py) reads the OpenAI key from SSM Parameter Store, copies the embedding cache to `/tmp` and starts the server |
| Key | An SSM SecureString (`/ops-assistant-demo/openai-api-key`) created by the owner in the AWS console. Terraform does not manage it, so the key is not in the code, the package or the Terraform state. The function can read that one parameter and nothing else |
| Counters | DynamoDB table `ops-assistant-demo-limits`, 1 read and 1 write unit |
| Logs | CloudWatch, kept 14 days. As locally, the question text is not logged |
| Infrastructure | [infra/terraform](../infra/terraform) |

To deploy a change: build the package, then `terraform plan -out=tfplan` and `terraform apply tfplan` in `infra/terraform`, with AWS credentials in the environment.

## Measured on 12 December 2026

After the first deploy:

- `/health` on a new instance: HTTP 200 in 3.46 s.
- The **Supported** example: answered with the 45p and 25p mileage rates, citing HR-201 v4.0 section 4. Retrieval took 2,325 ms (embedding the question), generation 3,423 ms and the whole request 5,748 ms. It used 891 input and 86 output tokens, at an estimated cost of $0.000132.
- The page then showed 49 of 50 questions left for the day.
