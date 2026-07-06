# AI-Assisted Technical Candidate Scorer

A small Python tool that helps technical sourcers prioritize outreach by combining public GitHub signal data with AI-based candidate evaluation.

## Why I built this

Manually reviewing GitHub profiles one at a time doesn't scale, and it's easy to miss strong candidates buried in a long list. This tool automates the repetitive research step so a sourcer can spend more time on outreach and conversations, and less time on manual profile review.

## What it does

1. **Pulls GitHub signal data** — for a given list of GitHub usernames, the tool calls the public GitHub API to collect repositories, primary languages, contribution activity, and stars.
2. **Scores candidates with Claude** — that data is passed to the Anthropic API, where Claude evaluates each profile against a target role description and returns a fit score with a short rationale.
3. **Outputs a ranked shortlist** — instead of a flat list of profiles, the script returns candidates ordered from strongest to weakest signal, so outreach starts with the best-fit people first.

## Example use case

Sourcing for an ML Engineer role: point the script at a list of GitHub usernames gathered from a search (e.g., contributors to relevant open-source ML repos), and get back a ranked list with notes like "Strong fit — active contributor to 3 production ML repos, recent PyTorch work" vs. "Weak fit — mostly tutorial/fork activity."

## Tech stack

- Python 3
- GitHub REST API (public data only, no auth required for basic profile/repo data)
- Anthropic API (Claude) for evaluation and scoring

## Setup

```bash
pip install anthropic requests
export ANTHROPIC_API_KEY="your-key-here"
python score_candidates.py --usernames usernames.txt --role "ML Engineer, applied AI startup"
```

## Sample output

```
Rank 1 — jdoe123        | Score: 9/10 | Active contributor to 3 production ML repos, recent PyTorch/transformers work
Rank 2 — asmith-dev     | Score: 7/10 | Solid Python fundamentals, some ML repos but lower recent activity
Rank 3 — codefan22      | Score: 4/10 | Mostly tutorial forks, limited original contribution history
```

## Status

This is a working personal tool built to support my own technical sourcing process — not a production system. It's meant to demonstrate practical scripting ability and an AI-native approach to sourcing research, both of which I bring directly into my day-to-day sourcing work.

## About me

I'm a technical sourcer specializing in finding hard-to-reach technical and research talent through non-obvious channels — GitHub, Stack Overflow, arXiv — combined with AI-assisted research and outreach. LinkedIn: https://www.linkedin.com/in/gangadevikulanthairaj
