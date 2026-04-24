---
name: bug-fixer
purpose: Finds and fixes bugs when a PR is opened.
image: python
model: gpt-4o-mini
repo: https://github.com/heysouravv/rune-test-app.git
watch:
  - when a pull request is opened
routines:
  - run the test suite
  - find and fix all failing tests
  - commit the fixes
deny:
  - delete test files
  - force push
setup:
  - pip install -q fastapi pytest httpx
---

## Policy
Run tests first. Fix only what's broken. Use conventional commits.
