# Benchmarks

Every skill in this library is tested before it is published. This page shows the latest result for each skill and is updated whenever a new version is published.

## How a skill is tested

1. **Private test cases.** Each skill has about six realistic requests, with the data they need pasted in, and a checklist of four to seven pass or fail items for each. The cases are written from the skill's purpose, never from its instructions. Each one is built around mistakes a capable assistant without specialist guidance is likely to make, planted in the data so every item has one right answer, and kept fair: a careful expert could pass every item from what the case gives. They cover at least two markets and two languages, a request that leaves out something only the user knows, and a trap such as instructions hidden in pasted data. They stay private, so they keep testing later versions fairly.
2. **Runs.** Every case runs three times with the new version and three times with the baseline: plain Claude for a new skill, the published version for a change.
3. **Blind grading.** A grader sees all replies to a case, shuffled and unlabelled, and checks each one against the checklist. A reply's score is the weighted share of items it passes, from 0 to 1.
4. **Triggering.** About 16 requests check that Claude picks the skill when it should, and not for near misses, next to other common skills.
5. **Gates.** A version is published only when it beats the baseline by at least 0.10 on average, no case drops by more than 0.15, Claude picks it correctly at least 85% of the time, and it scores at least 0.70 in two markets or two languages.
6. **Uncertainty.** About six cases is a small sample, so every result also shows a 95% range for the margin: how far it could move with another set of cases written the same way. When the range includes 0, the difference could be chance, even if the version passed. We show the range rather than only the average because a single number hides how sure it is.

A version that fails is revised from general lessons and tested again on new cases, at most twice. If it still fails, it is not published.

## Results

| Skill | Version | Compared with | This version | Baseline | Margin | 95% range | Worst case | Picked correctly | Cases | Tested |
|---|---|---|---|---|---|---|---|---|---|---|

Not benchmarked yet:

- erp-crm-lead-finder 1.1.0: published before benchmarks existed. Its next version will be the first one tested.
