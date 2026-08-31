"""Central configuration loaded from config.yaml at the repo root.

Change model names, agent limits, and search settings there instead of
editing them in each module.
"""

from pathlib import Path

import yaml

_CONFIG_PATH = Path(__file__).resolve().parents[2] / "config.yaml"

with open(_CONFIG_PATH) as f:
    _CONFIG = yaml.safe_load(f)

PRIMARY_MODEL = _CONFIG["models"]["primary_model"]
SUMMARIZATION_MODEL = _CONFIG["models"]["summarization_model"]
MAX_TOKENS = _CONFIG["models"]["max_tokens"]

MAX_RESEARCHER_ITERATIONS = _CONFIG["agent_limits"]["max_researcher_iterations"]
MAX_CONCURRENT_RESEARCHERS = _CONFIG["agent_limits"]["max_concurrent_researchers"]

MAX_SEARCH_RESULTS = _CONFIG["research"]["max_search_results"]
