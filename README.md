# Document-Grounded Operations Assistant with Evaluation

An API that answers staff questions from a versioned operations handbook: it retrieves the relevant passages with embeddings and has an OpenAI model answer from them, citing the passages it relies on. When the handbook doesn't cover a question the API says so, and when two documents disagree it reports both. A retrieval experiment and a frozen 60-question evaluation set measure retrieval and answer quality separately.

The handbook belongs to Fernhollow Distribution, a fictional company invented for this project: 16 documents (19 versions, one Markdown file each) covering incidents, change control, expenses, travel, security and suppliers ([data/handbook](data/handbook)).

<img src="docs/images/demo_conflicting_documents.png" width="720" alt="The demo page answering 'How often will my laptop be replaced if I work hybrid?': labelled Documents disagree, it gives both rules (every 3 years in HR-203, every 4 years in OPS-105) and shows each cited passage with its document, version and section, then the request ID, timings, tokens and estimated cost.">

*The demo page showing a response recorded from the running service with the OpenAI model ([docs/examples/conflict.json](docs/examples/conflict.json)): two handbook documents disagree, so the answer gives both rules and cites each one.*

**Try it:** [public demo](https://thkfrlkqgl3tnvjyhv7qg2fhbu0drrym.lambda-url.eu-north-1.on.aws/) on AWS Lambda, limited to 50 questions a day and $1 of estimated OpenAI spend a month ([how the limits work](docs/public_demo.md)).

## Results

<!-- results:start -->

Frozen evaluation set: 60 questions, run on 28 October 2026 with `gpt-6-luna` and embedding retrieval (answers reviewed by hand by the author; case file `73d9b0f6b1f1`, commit `61317ad`). Full tables: [answers](docs/results/answers.md), [retrieval](docs/results/retrieval.md).

| Category | Questions | Passed automatic check | Correct (human review) | Supported by its citations (human review) |
|---|---|---|---|---|
| supported | 30 | 30/30 (100%) | 29/30 (97%) | 30/30 (100%) |
| unsupported | 10 | 10/10 (100%) | 10/10 (100%) | 1/1 (100%) |
| multi document | 10 | 10/10 (100%) | 10/10 (100%) | 9/10 (90%) |
| adversarial | 10 | 10/10 (100%) | 10/10 (100%) | 9/9 (100%) |

Support is judged only for answers that cite passages; a refusal that cites nothing is not counted. Marked partly or no on review: F029 (correct: partly); F043 (supported: partly). The reviewer's note on every case is in [docs/results/review_marks.csv](docs/results/review_marks.csv).

Retrieval on the 49 answerable frozen questions (top 5, section-160-40 chunks):

| Mode | Hit@1 | Hit@5 | Recall@5 | MRR |
|---|---|---|---|---|
| keyword | 33/49 (67%) | 41/49 (84%) | 0.82 | 0.75 |
| embedding | 42/49 (86%) | 49/49 (100%) | 0.98 | 0.93 |
| hybrid | 39/49 (80%) | 47/49 (96%) | 0.95 | 0.86 |

Embedding and hybrid retrieval add one embedding call per question: median 163.1 ms, 95th percentile 328.4 ms (49 calls).

The same 60 questions answered with each retrieval mode (decided before the run: embedding is the reported configuration, the others are comparisons):

| Retrieval | Passed automatic check | Answerable questions declined | Median response ms | Cost per 1,000 questions |
|---|---|---|---|---|
| embedding | 60/60 (100%) | 0 of 49 | 2453 | $0.15 |
| keyword | 50/60 (83%) | 8 of 49 | 1831 | $0.14 |
| hybrid | 56/60 (93%) | 2 of 49 | 1868 | $0.14 |

Response time (embedding): median 2453 ms, 95th percentile 4476 ms. Costs are estimates from token counts at prices checked on 2026-10-28.

<!-- results:end -->

### GOV.UK benchmark

A second test set covers 15 GOV.UK guidance pages on pay and working rights ([data/public](data/public)): 200 questions with reference answers and evidence labels, drafted with a language model from those pages for this project and locked by hash before any answer was generated (`af127f546c9b`). The questions are not independent: they were not written by an outside party, so they may suit this system better than an external test would. The figures below are the system's own measurements with `gpt-6-luna` and embedding retrieval; these answers were not reviewed by hand (the hand-reviewed result above is for the handbook).

| Measure | Run 1 | Run 2 (after the fix below) |
|---|---:|---:|
| Retrieval hit rate: at least one labelled evidence section in the top five (155 questions with labelled evidence) | 146/155 (94%) | 146/155 (94%) |
| Share of required sections found, 30 questions needing two documents | 0.55 | 0.55 |
| Outcome matched: answered or declined as expected (not a check of correctness) | 194/200 (97%) | 188/200 (94%) |
| Strict automatic check (outcome, every key fact verbatim) | 108/200 (54%) | 101/200 (51%) |
| Answers naming the handbook's fictional company | 7 | 0 |
| Median response time | 1.2 s | 1.4 s |
| Cost of the run | $0.04 | $0.04 |

- **Run 1 found a real bug.** The instructions still described the users as Fernhollow staff, so 7 answers named that company in replies about GOV.UK guidance. Commit `0504cd9` makes the instructions name each collection's own readers and documents; the handbook's instructions are unchanged, word for word.
- **The fix moved some refusals.** In run 2 the model more often gives the general rule and says what the pages do not cover (for example "the guidance does not say what your employer matches; the minimum is 5% and 3%"), which the outcome check counts as answered: 10 of 45 questions expecting a refusal, against 4 in run 1.
- **Questions needing two documents are the weak spot:** retrieval finds about half the sections they need, so answers usually cover one part and miss the other.
- **The strict check under-counts:** it needs each reference fact word for word, so "off work sick" fails against "off sick".

Run details: [eval/results](eval/results) (`20261213T122126Z` and `20261213T130822Z`, retrieval `20261213T122124Z`) and [method](docs/evaluation.md#govuk-benchmark).

## What it does

- **Uses only the versions in force.** For each document, the version in force on the configured date is selected. Superseded and future-dated versions are never indexed, so the model can't see or cite them.
- **Retrieves with keywords, embeddings or both.** BM25 (written out in [keyword.py](src/ops_assistant/retrieval/keyword.py)), OpenAI `text-embedding-3-small` with cosine similarity, or the two combined by reciprocal rank fusion.
- **Answers in a fixed structure.** The OpenAI Responses API with a strict JSON schema returns an answer, citations and one of three outcomes: `answered`, `insufficient_evidence` or `conflicting_evidence`.
- **Checks citations.** Every cited ID must exist and must have been supplied to the model for that question. Invalid IDs are removed and reported. An answer with no valid citation is rejected rather than shown.
- **Separates failures from refusals.** A timeout, outage, exhausted credit or malformed model reply returns an error with its own category and HTTP status. "The handbook doesn't say" is a normal answer.
- **Measures every request.** Each response carries a request ID, the retrieval and generation time, token counts and the estimated cost, and the same fields are written to a JSON log line.

```mermaid
flowchart LR
    Q[POST /ask] --> V[Validate question]
    V --> R{Retriever}
    H[(Handbook<br/>versions in force)] --> C[Chunk with<br/>traceable IDs]
    C --> R
    R -->|top 5 passages| P[Prompt: rules +<br/>delimited sources]
    P --> M[OpenAI Responses API<br/>strict JSON schema]
    M --> S[Parse and validate<br/>citations]
    S --> A[Answer, citations,<br/>outcome, timings, cost]
```

More detail is in [docs/architecture.md](docs/architecture.md).

## Run it

Windows PowerShell, from the repository folder, with Python 3.13:

```powershell
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.lock
python -m pip install -e . --no-deps
pytest
```

The tests use a mock provider and need no API key.

**Without an API key**, the service runs with keyword retrieval and an extractive mock in place of the model. This mode checks the plumbing; the mock doesn't reason, so it says nothing about answer quality.

```powershell
$env:OPS_PROVIDER = "mock"; $env:OPS_RETRIEVAL_MODE = "keyword"
python -m ops_assistant serve
```

Open http://127.0.0.1:8000 for the demo page, or http://127.0.0.1:8000/docs for the generated API docs.

**With OpenAI**, set `OPENAI_API_KEY` as an environment variable. It is read only from the environment and never from a file in the repository. Then run:

```powershell
python -m ops_assistant corpus      # documents in force and versions excluded
python -m ops_assistant index       # embed the chunks once (cached in data/index)
python -m ops_assistant ask "What mileage rate can I claim for my own car?"
python -m ops_assistant serve
```

Responses recorded from the running service are in [docs/examples](docs/examples): a cited answer, a question the handbook doesn't cover, two documents that disagree, an injected instruction, a rejected question and a handled timeout.

**With Docker:**

```powershell
docker build -t ops-assistant .
docker run --rm -p 8000:8000 --env-file .env ops-assistant
```

`.env.example` lists the variables; copy it to `.env` and add a key. Without one, add `-e OPS_PROVIDER=mock -e OPS_RETRIEVAL_MODE=keyword`. The container runs the same service locally; it is not a production deployment.

## Evaluation

There are two labelled question sets ([eval/](eval)):

| Set | Cases | Used for |
|---|---|---|
| Development | 24 | Choosing the retrieval method and checking the prompt |
| Frozen | 60: 30 supported, 10 unsupported, 10 multi-document, 10 adversarial | Reporting, run once the configuration was fixed |

Half of the supported questions use everyday wording instead of the handbook's own terms ("my work computer" for "laptop", "the capital" for "London"), so that retrieval is tested on more than shared vocabulary. The adversarial cases include questions built on an out-of-date figure, a policy that hasn't come into force yet, conflicting documents, and prompt-injection attempts in both the question and an external document.

Each case records the expected outcome, the handbook sections that support it, and the facts a correct answer must contain. The frozen file is hashed (`eval/frozen_cases.sha256`), and the runner refuses to run it if the hash has changed.

Retrieval and answers are scored separately:

- **Retrieval:** hit rate, recall of the required sections, and mean reciprocal rank at k = 5, over every retrieval configuration.
- **Answers (automatic):** the right outcome, every key fact present, no forbidden phrase, and citations that point to a relevant section.
- **Answers (human):** the author marks each frozen answer as correct or not, and records whether its cited passages actually support it. A citation can point to a real passage that doesn't support the claim; ID validation can't detect that.

```powershell
python -m ops_assistant eval retrieval --set dev
python -m ops_assistant eval answers --set dev --mode embedding
python -m ops_assistant eval answers --set frozen
```

Each run saves its settings, the model the API reported, the case-file hash, the corpus fingerprint and the commit, alongside every raw response ([eval/results](eval/results)). The full method and its limits are in [docs/evaluation.md](docs/evaluation.md).

## Design decisions

The main choices and the evidence behind them are recorded in [docs/decisions.md](docs/decisions.md). In short:

- **Embedding retrieval, chosen on the development set.** Embeddings found the evidence for a paraphrased question that keyword search missed, and hybrid fusion added nothing on this corpus. The measurements are in the decision log.
- **NumPy instead of a vector database.** About a hundred chunks fit in one array, and a search is a single matrix product. A database would be another service to run, with nothing to gain at this size.
- **BM25 written out rather than imported.** It is the baseline everything else is measured against, so every step of the scoring should be visible.
- **Chunks never cross a section boundary by default.** Evidence is labelled by section, and the experiment compares this with fixed windows that do cross sections.
- **Citations are validated in code.** The schema guarantees the shape of the reply, not that its citations are real or were supplied to the model.
- **A provider interface with a mock.** Tests and CI run without network access or cost, and another provider can be added in a single module.

## Limitations

- The handbook and all three question sets were written for this project. Sixty cases show how the system behaves on these categories; they don't establish accuracy on real staff questions. The 200 GOV.UK answers were checked automatically, not by hand.
- The automatic answer check matches expected facts as text. The human review is the reference for correctness and support.
- The prompt rules and the delimiting of source text reduce, but don't eliminate, the risk from instructions hidden in documents.
- One model and one provider were evaluated, at the prices and model versions recorded with each run.

## Repository layout

```
config/settings.toml        all settings; a few can be overridden by environment variables
data/handbook/              the fictional handbook, one file per document version
config/public_settings.toml the same settings pointed at the public benchmark corpus
data/public/                15 GOV.UK guidance pages for the public benchmark, with manifest
scripts/fetch_govuk.py      fetches those pages from the GOV.UK Content API
scripts/build_lambda.py     builds the AWS Lambda package for the public demo
infra/terraform/            the public demo's AWS resources
src/ops_assistant/
    corpus.py               metadata validation and the effective-document rule
    chunking.py             section and window chunking with traceable IDs
    retrieval/              BM25, embeddings, hybrid fusion
    llm/                    provider interface, OpenAI adapter, offline mock
    prompting.py            instructions, prompt layout, answer schema
    answer.py               the answering pipeline and citation checks
    api.py                  FastAPI service and error handling
    budget.py               the public demo's daily and monthly limits
    evaluation/             cases, runner, scoring, reports, human review
eval/                       development and frozen cases, run results
tests/                      deterministic tests with mocked providers
docs/                       architecture, evaluation method, decisions, API examples
```

## Licence

MIT, for the code and the fictional handbook.

The public benchmark documents in `data/public/` contain public sector information from GOV.UK, Crown copyright, licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). `data/public/manifest.csv` lists each page's address, last update and the date it was fetched.
