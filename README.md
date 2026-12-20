# DiffSage commit check: demo

This repository shows [DiffSage](https://github.com/GunithaR/DiffSage)'s GitHub Action,
[DiffSage commit check](https://github.com/marketplace/actions/diffsage-commit-check) on
the GitHub Marketplace, checking every commit of a pull request against a team's commit
rules. It needs no AI and no API key.

- **The rules:** [`.diffsage.toml`](.diffsage.toml): Conventional Commits types, the
  scopes `cart`, `checkout`, `docs` and `ci`, and at most 72 characters in the first line.
- **The workflow:** [`.github/workflows/commit-check.yml`](.github/workflows/commit-check.yml):
  `uses: GunithaR/DiffSage@v1.7.1` after the checkout.

## The two pull requests

| Pull request | Commits | Result |
|--------------|---------|--------|
| Passing | follow the rules | a green check, no comment |
| Failing | one without a type, one with a scope the rules do not allow | a red check, and one comment listing each commit and what to fix |

The comment is kept up to date: push a fixed history and the same comment says all
commits pass.
