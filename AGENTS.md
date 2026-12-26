# Engineering principles

- Prefer the simplest correct, secure and maintainable solution. Follow KISS and YAGNI; avoid premature abstractions.
- Implement only the current requirement. Prefer native platform capabilities and established tooling over custom implementations.
- Minimize dependencies, executable code, privileged workflows and attack surface. Test and development code also carry maintenance and supply-chain costs.
- Test meaningful behavior, security boundaries and failure conditions. Prefer native tests and actual integration behavior; avoid redundant mocks, synthetic implementations and coverage for its own sake.
- Keep experiments and proofs of concept isolated, unprivileged where possible, and give them explicit retirement criteria. Never treat a passing mock as evidence of production readiness.
- Prefer deletion or simplification before addition. Do not remove necessary safeguards merely to reduce line count.
- Justify new dependencies, runtime components, privileged workflows and major abstractions; obtain maintainer approval before introducing them.
- Before opening a PR, review whether the same outcome can be achieved with less code and fewer moving parts.

Simplicity must not compromise correctness, security, privacy, accessibility or data integrity.

Follow [RASC contribution conventions](CONTRIBUTING.md), including signed topic branches, independent PRs and manual squash merges. This file is the canonical organization policy; repository-local copies must remain self-contained for agents without cross-repository access.
