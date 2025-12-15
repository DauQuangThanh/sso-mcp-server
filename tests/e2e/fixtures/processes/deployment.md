---
name: Deployment Process
description: Production deployment procedure
---
# Deployment Process

## Pre-Deployment Checklist
- [ ] All tests passing in CI
- [ ] Code review approved
- [ ] Version number updated
- [ ] Changelog updated

## Deployment Steps
1. Create release branch
2. Run final test suite
3. Build production artifacts
4. Deploy to staging environment
5. Run smoke tests on staging
6. Deploy to production
7. Monitor for issues

## Post-Deployment
- [ ] Verify production health
- [ ] Monitor error rates
- [ ] Update deployment log
