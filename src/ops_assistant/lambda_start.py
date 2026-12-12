"""Start the API on AWS Lambda, behind the Lambda Web Adapter (see infra/terraform).

1. Reads the OpenAI key from the SSM Parameter Store parameter named by OPS_OPENAI_KEY_PARAMETER
   (a SecureString the owner creates in the AWS console), so the key is never in the code, the
   package or the Terraform state.
2. Copies the packaged embedding cache to /tmp, the only writable folder on Lambda (new question
   embeddings are added to it).
3. Runs the server on the port the adapter forwards to.

Until the key is set, the service starts and /health explains what is missing.
"""

from __future__ import annotations

import logging
import os
import shutil
from pathlib import Path

logger = logging.getLogger("ops_assistant")


def load_openai_key() -> None:
    name = os.environ.get("OPS_OPENAI_KEY_PARAMETER")
    if not name or os.environ.get("OPENAI_API_KEY"):
        return
    import boto3  # part of the Lambda Python runtime

    try:
        found = boto3.client("ssm").get_parameter(Name=name, WithDecryption=True)
    except Exception as error:  # not created yet, or not readable: /health will say why
        logger.warning("OpenAI key parameter %s not read: %s", name, type(error).__name__)
        return
    os.environ["OPENAI_API_KEY"] = found["Parameter"]["Value"]


def copy_embedding_cache() -> None:
    target = os.environ.get("OPS_EMBEDDING_CACHE_DIR")
    source = Path(os.environ.get("LAMBDA_TASK_ROOT", ".")) / "data" / "index"
    if target and source.is_dir():
        shutil.copytree(source, target, dirs_exist_ok=True)


def main() -> int:
    from ops_assistant.cli import main as cli_main

    load_openai_key()
    copy_embedding_cache()
    port = os.environ.get("AWS_LWA_PORT", "8080")
    return cli_main(["serve", "--host", "127.0.0.1", "--port", port])


if __name__ == "__main__":
    raise SystemExit(main())
