# Changelog

## Unreleased

- Public benchmark corpus: 15 GOV.UK guidance pages (Open Government Licence), fetched with `scripts/fetch_govuk.py`; `config/public_settings.toml` runs the assistant over them.
- Locked public case set: `eval import` converts the question spreadsheet and checks its section labels against the pages. The 200 GOV.UK questions, reference answers and evidence labels were drafted with a language model from the 15 pages and locked before any run. See [evaluation provenance](evaluation.md#govuk-benchmark).
- Public demo on AWS Lambda (`infra/terraform`, `scripts/build_lambda.py`) with a daily question limit and a monthly spend cap held in DynamoDB; the OpenAI key is read from SSM Parameter Store ([public_demo.md](public_demo.md)).
- Fictional operations handbook: 16 documents, 19 versions, with superseded, future-dated, conflicting and externally supplied content.
- Effective-document rule, section and window chunking with traceable IDs.
- BM25, OpenAI embedding and hybrid (reciprocal rank fusion) retrieval.
- Answering pipeline with structured outputs, citation validation, error categories, timings and cost estimates.
- FastAPI service with request ids, JSON logging and a demo page.
- Development (24) and frozen (60) evaluation sets, retrieval experiment, answer evaluation, human review sheet and README publishing.
- Tests with mocked providers, GitHub Actions CI and a Dockerfile.
- Frozen evaluation results, with the human review, published in the README and `docs/results`.
- API examples recorded from the running service in `docs/examples`.
