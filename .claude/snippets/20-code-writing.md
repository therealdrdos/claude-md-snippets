# 20 · Code Writing


- Prioritize idempotence and reproducibility.
- Small, composable changes; avoid dead code.
- Comments in English, focused on intent, assumptions, and trade‑offs.
- Naming: precise, consistent; verbs for functions; avoid cryptic abbreviations.
- **YAML/JSON/TOML**: deterministic key order; 2‑space indent; final newline.
- **Shell**: `set -Eeuo pipefail`; quote expansions; avoid unsafe globs.
- Update READMEs/config samples when behavior changes.
- Prefer README.org over README.md (use README.md only if it already exists, otherwise README.org)
- Split the changes into small blocks and then implement them step by step, validating after every step if the change made sense
