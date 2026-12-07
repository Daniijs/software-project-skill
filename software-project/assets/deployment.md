# Deployment plan

Practice: <continuous delivery (a person approves each deployment) | continuous deployment>.

| Environment | Container | Platform | Trigger | Variables (names only) |
| --- | --- | --- | --- | --- |
| staging | <web> | <platform, free tier limits> | <merge to develop> | `API_URL` |

## Hardening

| Item | Container | State | Verified with |
| --- | --- | --- | --- |
| Security headers | | | |
| Allow list of origins | | | |
| Secure cookies and cross-site request forgery defence | | | |
| Database not reachable from the internet | | | |
| Least-privilege accounts | | | |

## Seeds and credentials

Test seed: <cannot run against production because …>. Production accounts: credentials entered by a person at deployment time.

## Smoke test

<One representative operation end to end and its expected result.>

## Rollback

<Steps and their limit: from which point a data restore is needed.>

## Pipeline evidence

| Run | Commit | Date | Tests | Result |
| --- | --- | --- | --- | --- |
| <link> | | | | configured — execution pending |
