# BPV documentation

BetPawa Virtual Predictor (BPV) began as a virtual-football pattern study and grew into a live member service. The guides below explain how the application works, how it reached its current design, and where to verify specific changes.

[GitHub repository](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor) · [Live site](https://bpvirtual.cc.cd/)

## Project guides

| Document | What it covers |
| --- | --- |
| [Start here](START_HERE.md) | Repository, deployment, product decisions, and open issues to verify before taking on work |
| [Project handover](HANDOVER.md) | Research origins, architecture, operating procedures, incidents, and release history |
| [Latest progress report](report.md) | A dated assessment of the project, including test evidence, risks, and outstanding work |

## Git history

| Index | Coverage |
| --- | --- |
| [Main branch commits](history/COMMITS.md) | 278 commits through PR #110, with dates, SHAs, and diffs |
| [Pull requests](history/PULL_REQUESTS.md) | PRs #1–#110 with their recorded status, descriptions, and changed files |
| [Pull request source commits](history/PR_SOURCE_COMMITS.md) | 883 entries across those PRs, representing 821 distinct SHAs, including intermediate and unmerged work |

These indexes describe the snapshot at `18275bb2`. See [GitHub pull requests](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pulls?q=is%3Apr) for later work, including the documentation changes in [PR #111](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/111) and [PR #112](https://github.com/TRomeoPrince/BetPawa_Virtual_Predictor/pull/112).

## Technical references

- [Version history and local setup](../README.md)
- [Pattern research notebook](../NEW_PATTERNS/README.md)
- [Railway deployment](../RAILWAY_DEPLOY.md) and [Windows fallback](../LOCAL_FALLBACK_README.md)
- [Manual purchase verification](../PURCHASE_REQUEST_SETUP.md), [VIP and promotions](../FREE_VIP_PROMOS_REFERRALS.md), and [referral wallet policy](../REFERRAL_WALLET_POLICY.md)
- [Admin analytics and recovery](../ADMIN_ANALYTICS_RECOVERY.md) and [client launch checklist](../CLIENT_LAUNCH_CHECKLIST.md)
- [GitHub Actions test workflow](../.github/workflows/tests.yml)

Use the source and authorized production settings to verify instructions that depend on current configuration.

## Recording changes

For a substantive release, add a dated handover entry with the reason for the change, affected behavior, PR and commit links, and verification results. Record deployment and browser checks separately when relevant. Refresh the Git history indexes against a named baseline. Publish new reports under `reports/YYYY-MM-DD/report.md` and update [the report index](report.md).

Keep credentials, customer records, payment evidence, and private strategy formulas out of the public repository.
