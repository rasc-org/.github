#!/usr/bin/env python3
"""Add missing canonical GitHub labels without modifying existing labels."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ORG = "rasc-org"
ROOT = Path(__file__).resolve().parents[1]


def gh(*args):
    return json.loads(subprocess.check_output(
        ["gh", *args], text=True, encoding="utf-8"
    ))


def paginated(endpoint):
    return [item for page in gh("api", "--paginate", "--slurp", endpoint)
            for item in page]


def read_labels(path=ROOT / "labels.yml"):
    # JSON is a YAML 1.2 subset; use it to avoid external parser dependencies.
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError("labels.yml must be a nonempty list")
    seen = set()
    for item in data:
        if not isinstance(item, dict) or set(item) != {"name", "color", "description"}:
            raise ValueError("Each label needs name, color and description")
        name, color, description = (item[k] for k in ("name", "color", "description"))
        if (not isinstance(name, str) or not name.strip() or name != name.strip()
                or len(name) > 50 or name.casefold() in seen
                or not isinstance(color, str) or not re.fullmatch(r"[0-9a-fA-F]{6}", color)
                or not isinstance(description, str) or len(description) > 100):
            raise ValueError(f"Invalid or duplicate label: {name!r}")
        seen.add(name.casefold())
    return data


def repo_path(repo):
    if not re.fullmatch(r"rasc-org/[A-Za-z0-9_.-]+", repo, re.IGNORECASE):
        raise ValueError(f"Repository must be in {ORG}: {repo}")
    if repo.rsplit("/", 1)[1] in (".", ".."):
        raise ValueError("Invalid repository name")
    return f"repos/{repo}"


def org_repositories():
    repos = paginated(f"orgs/{ORG}/repos?type=all&per_page=100")
    return sorted(r["full_name"] for r in repos
                  if not r.get("archived") and not r.get("disabled")
                  and r["full_name"].split("/")[0].casefold() == ORG)


def compare(expected, actual):
    return (actual["name"] == expected["name"]
            and actual["color"].lower() == expected["color"].lower()
            and (actual.get("description") or "") == expected["description"])


def sync(repo, labels, apply=False):
    endpoint = repo_path(repo) + "/labels"
    current = {x["name"].casefold(): x for x in
               paginated(endpoint + "?per_page=100")}
    created = 0
    drift = 0
    for label in labels:
        name = label["name"]
        existing = current.get(name.casefold())
        if existing:
            if not compare(label, existing):
                print(f"{repo}: DRIFT (preserved) {name}")
                drift += 1
            continue
        if not apply:
            print(f"{repo}: WOULD CREATE {name}")
            created += 1
            continue
        print(f"{repo}: CREATE {name}")
        response = gh("api", "--method", "POST", endpoint,
                      "-f", f"name={name}", "-f", f"color={label['color']}",
                      "-f", f"description={label['description']}")
        if not compare(label, response):
            raise RuntimeError(f"Unexpected response for {repo}: {name}")
        created += 1
    print(f"{repo}: {'created' if apply else 'would create'} {created}; "
          f"preserved drift {drift}")
    return created, drift


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--repo", action="append", help="rasc-org/name (repeatable)")
    target.add_argument("--all", action="store_true", help="All visible active RASC repos")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Create missing labels")
    mode.add_argument("--dry-run", action="store_true", help="Preview only (default)")
    args = parser.parse_args()
    try:
        labels = read_labels()
        repos = org_repositories() if args.all else list(dict.fromkeys(args.repo))
        if not repos:
            raise ValueError("No visible repositories; verify GitHub authentication")
        for repo in repos:
            repo_path(repo)
        for repo in repos:
            sync(repo, labels, args.apply)
    except (ValueError, KeyError, TypeError, OSError, RuntimeError,
            subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Sync stopped: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
