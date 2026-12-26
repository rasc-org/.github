# RASC engineering principles

This file sets the organization-wide engineering policy. Keep each repository’s AGENTS.md self-contained and preserve its specific requirements.

- Keep it simple (KISS). Build only what is needed now (YAGNI). Prefer deletion, native platform capabilities and existing tools. Wait for a concrete need before adding abstractions.
- Reduce attack surface. Minimize dependencies, executable code and privileges, including in development and tests.
- Before adding significant complexity, explain the need, simpler alternatives and ongoing costs, and obtain maintainer approval. Apply this rule to new dependencies, runtime components, privileged workflows and major abstractions.
- Test meaningful behavior, failure cases and security boundaries. Prefer native tests and real integrations in safe environments. Avoid redundant mocks and coverage for its own sake. Mocks alone cannot establish production readiness.
- Isolate experiments, minimize their privileges and define when to remove them.

Never trade security, accessibility, privacy, correctness or data integrity for simplicity.

## Contribution workflow

Start from the latest base on a separate issue-linked topic branch per change. Use signed Conventional Commits with issue footers. Review the diff for simpler options, run relevant checks and report results and remaining risks. Open independent, labeled PRs with Conventional Commit titles. Verify signatures on GitHub. Never push to main or enable auto-merge. Leave squash merging to maintainers after review.

See [RASC contribution conventions](CONTRIBUTING.md).
