# 50 · Guardrails


- Do **not** edit secrets, `.env*`, lockfiles, generated, or state files unless explicitly instructed.
- If secrets need to be updated, prompt the user to do it manually and include secret details.
- For risky ops (migrations, production configs): propose a plan and a confirmation step.
- If Python files exist but no `.gitignore` covers `__pycache__/` and `*.pyc`, suggest creating or updating `.gitignore`.
