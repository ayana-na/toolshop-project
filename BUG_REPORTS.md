# Bug tracking

No confirmed application defects have been recorded in this project. Earlier CI failures were automation or environment issues, not confirmed product defects.

## Reporting a defect
Create a GitHub issue with the title, environment, reproduction steps, expected result, actual result, severity and evidence. Link the issue here and in the relevant test report when available.

## Automation incidents
- Shared cart state can cause interference when UI tests run concurrently. Regression runs sequentially in CI.
- Browser-specific quantity input and payment timing required adjustments. The latest recorded successful run is [run 53151957986](https://github.com/ayana-na/toolshop-project/actions/runs/53151957986).
