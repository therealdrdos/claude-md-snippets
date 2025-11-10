# 10 · Git & Commits (commitlint‑aligned)


- Conventional Commits only; allowed types:
- **feat, fix, docs, style, refactor, perf, test, chore, ci, build, revert**
- Header format: `type(scope)!: subject`
- **Max header length: 80 chars**
- **Subject case**: **lower‑case**
- Keep subject imperative and specific (English)
- Grouping:
- One commit per fix/feature group. No end‑of‑task mega commit.
- Preferred order: feat → fix → docs/test → chore.
- Hygiene:
- No `Co-authored-by` bot/bylines.
- Local incremental commits are OK; push is **never** allowed by the assistant.
- **Session bugfixes**: When fixing bugs introduced by changes in the current session, amend the original commit or use interactive rebase instead of creating a new "fix" commit. Verify the correct commit (use `git log`, don't assume it's HEAD).
- Process:
- Propose a short **commit plan** before implementing larger changes.
- Commit locally in meaningful steps; open a PR only on request.
- Only create a commit body if absolutely necessary to understand the contents of the commit (for example after a big refactoring)
- Then, the body should be a short list of what was changed. No other components in the body besides a list. And only create a body on big changes which the subject is not enough to express
- Breaking changes may be documented in the body or as a footer (BREAKING CHANGE: description). Use `!` in the header for breaking changes.
