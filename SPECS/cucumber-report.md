# Feature Spec: Cucumber HTML Report

## Goal
- Generate a human-readable Cucumber HTML report from Playwright test results.

## Scope
- In: Cucumber JSON output, HTML report generation, browser metadata
- Out: CI/CD integration, Slack notifications, email reports

## Requirements
- Custom Playwright reporter converts test results to Cucumber JSON format
- JSON output saved to `cucumber-report/results.json`
- HTML report generated from JSON using `multiple-cucumber-html-reporter`
- HTML report saved to `cucumber-report/html/index.html`
- Report includes browser name, version, and platform metadata
- `npm run test:cucumber` runs tests and generates the report in one command
- `npm run cucumber:report` regenerates the HTML from existing JSON without re-running tests
- `npm run clean` deletes all report directories

## Acceptance Criteria
- [x] Playwright test results are converted to Cucumber JSON format
- [x] Cucumber HTML report is generated after test run
- [x] Report displays browser name and version (Chrome + version number)
- [x] Report groups tests into feature suites matching spec files
- [x] All test scenarios show pass/fail status
- [x] `npm run test:cucumber` runs tests and generates report in one step
- [x] `npm run clean` removes all generated report directories

