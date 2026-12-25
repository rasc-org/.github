# RASC GitHub standards

Shared development conventions, community templates, and canonical labels for ReCreate Adaptive Sports Collective (RASC).

- [Organization profile](profile/README.md)
- [Contribution and development standards](CONTRIBUTING.md)
- [Security reporting](SECURITY.md)
- [Canonical labels](labels.yml)
- [Label synchronization](scripts/sync-labels.py)

## Synchronize repository labels

Requires Python 3.9+ and a recent GitHub CLI (with `gh api --slurp`). Authenticate with your own GitHub account using `gh auth login` if needed. The account must be able to read target repositories and create labels for apply mode; no shared token is required.

Preview first:

~~~sh
python3 scripts/sync-labels.py --repo rasc-org/trailable --dry-run
python3 scripts/sync-labels.py --all --dry-run
~~~

After reviewing the plan, explicitly apply:

~~~sh
python3 scripts/sync-labels.py --all --apply
~~~

The default is dry-run. Repeat `--repo` to select more than one repository. `--all` enumerates visible active RASC repositories (including this one), skipping archived and disabled repositories. Verify the repository list if access is restricted.

The script only creates missing labels; it reports metadata differences as drift, never changes existing labels, removes assignments, deletes labels, or touches repository settings. A failure stops the run, but earlier successful additions remain; rerun safely after fixing the problem. Re-run the dry-run after applying to check remaining differences.

Edit `labels.yml` through a pull request. The file uses JSON-compatible YAML 1.2 so the script can parse it using Python's standard library. Keep native organization default labels aligned separately if desired: they seed new repositories but do not update existing repositories. There is no automatic organization-wide write workflow.

Tests (no GitHub requests):

~~~sh
python3 -m unittest discover -s tests -v
~~~

## Onboard a repository

1. Create the repository in `rasc-org`, and configure protected branches, required checks and signed commits as appropriate.
2. Preview and apply canonical labels using the commands above with the new repository name.
3. Use the shared templates and [development conventions](CONTRIBUTING.md).
4. Confirm squash merging uses the pull request title and description. GitHub community templates are defaults for eligible repositories; local templates take precedence. Check their availability in the new repository.

Never store credentials in this public repository.
