"""
score_candidates.py

Pulls public GitHub signal data for a list of candidate usernames,
sends that data to Claude for role-fit scoring, and outputs a
ranked shortlist ordered from strongest to weakest candidate signal.

Usage:
    python score_candidates.py --usernames usernames.txt --role "ML Engineer, applied AI startup"

Requirements:
    pip install anthropic requests
    export ANTHROPIC_API_KEY="your-key-here"
"""

import argparse
import json
import os
import requests
from anthropic import Anthropic

GITHUB_API_BASE = "https://api.github.com"


def get_github_signal(username: str) -> dict:
    """Pull basic public profile and repo signal data for a GitHub user."""
    profile = requests.get(f"{GITHUB_API_BASE}/users/{username}").json()
    repos = requests.get(
        f"{GITHUB_API_BASE}/users/{username}/repos",
        params={"sort": "updated", "per_page": 10},
    ).json()

    languages = {}
    total_stars = 0
    for repo in repos if isinstance(repos, list) else []:
        lang = repo.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
        total_stars += repo.get("stargazers_count", 0)

    return {
        "username": username,
        "public_repos": profile.get("public_repos", 0),
        "followers": profile.get("followers", 0),
        "top_languages": sorted(languages, key=languages.get, reverse=True)[:5],
        "total_stars": total_stars,
        "recent_repo_names": [r.get("name") for r in repos[:5]] if isinstance(repos, list) else [],
        "bio": profile.get("bio", ""),
    }


def score_candidate(client: Anthropic, signal: dict, role: str) -> dict:
    """Ask Claude to score a candidate's GitHub signal against a target role."""
    prompt = f"""You are helping a technical sourcer evaluate a candidate for this role: {role}

Candidate GitHub signal data:
{json.dumps(signal, indent=2)}

Score this candidate's fit for the role from 1-10 based on their public GitHub activity,
languages used, and repo signal. Respond ONLY with valid JSON in this exact format:
{{"username": "{signal['username']}", "score": <int 1-10>, "rationale": "<one sentence>"}}
"""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}],
    )
    text = response.content[0].text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"username": signal["username"], "score": 0, "rationale": "Could not parse model response"}


def main():
    parser = argparse.ArgumentParser(description="Score technical candidates using GitHub signal + Claude.")
    parser.add_argument("--usernames", required=True, help="Path to a text file, one GitHub username per line.")
    parser.add_argument("--role", required=True, help="Target role description, e.g. 'ML Engineer, applied AI startup'")
    args = parser.parse_args()

    client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    with open(args.usernames) as f:
        usernames = [line.strip() for line in f if line.strip()]

    results = []
    for username in usernames:
        signal = get_github_signal(username)
        scored = score_candidate(client, signal, args.role)
        results.append(scored)

    results.sort(key=lambda r: r["score"], reverse=True)

    print(f"\nRanked candidates for: {args.role}\n" + "-" * 50)
    for rank, r in enumerate(results, start=1):
        print(f"Rank {rank} — {r['username']:<20} | Score: {r['score']}/10 | {r['rationale']}")


if __name__ == "__main__":
    main()
