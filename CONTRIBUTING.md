# Contributing

RASC projects prioritize accessibility, usability, security, and maintainability. Follow the repository's local guidance and existing protections.

## Issues and labels

Describe the problem, context, and acceptance criteria before proposing large changes. Choose a primary type label such as `bug`, `enhancement`, `documentation`, `refactor`, `performance`, `testing`, `chore`, `dependencies`, or `question`. Add relevant area, accessibility, or security labels; assign at most one priority when justified. Preserve other assignments and carry relevant labels onto related PRs. Use [the shared taxonomy](labels.yml); do not duplicate native GitHub statuses.

## Branches and commits

- Start from the latest target branch and use a short-lived topic branch; never commit or push directly to the protected base.
- For linked issues use `<type>/GH-<issue-number>-<short-description>`, for example `fix/GH-42-gpx-import`. Without an issue use `<type>/<short-description>`.
- Use Conventional Commits: `<type>(<scope>): <description>` (scope optional). Choose feat, fix, docs, refactor, perf, test, build, ci, chore, style or revert. Use a lowercase imperative description, preserving proper names and acronyms, and no trailing period.
- Use configured commit signing; do not disable signing or bypass protections. Do not force-push or rewrite shared history as a fallback.
- Mark a breaking change with ! before the colon and a BREAKING CHANGE: footer explaining migration.

## Review and merge

- Open a PR for all changes. Keep PR titles in Conventional Commit format without the PR number; write the description as the future squash commit body, explaining what changed, why, and the validation performed.
- Include `Closes #42` when resolving an issue or `Refs #42` for partial work. Put issue and breaking-change footers after a blank line.
- Perform relevant checks, review the actual diff, and consider accessibility, privacy and security. Report gaps explicitly.
- Merge only after required checks and approvals and explicit authorization. Use squash merge with the pull request title and description and retain GitHub's single PR suffix, such as `fix(gpx): handle invalid elevation data (#48)`.
- Require a GitHub-verified signed result on the base; if that cannot be achieved, leave the PR open. Verify the resulting commit SHA and verification status. Never rewrite shared history to conceal a failure.

Do not publish secrets, personal health details, or sensitive trail/user data in issues, pull requests, or logs.
