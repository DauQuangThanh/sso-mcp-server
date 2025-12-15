---
name: architecture
description: Architecture review checklist for system design decisions
---
# Architecture Review Checklist

Use this checklist when reviewing architecture decisions and system designs.

## Design Principles

- [ ] Single responsibility principle followed
- [ ] Dependencies point inward (clean architecture)
- [ ] Interfaces defined for external dependencies
- [ ] No circular dependencies between modules

## Scalability

- [ ] Stateless components where possible
- [ ] Database queries optimized with indexes
- [ ] Caching strategy defined
- [ ] Async operations for I/O-bound tasks

## Security

- [ ] Authentication mechanism defined
- [ ] Authorization rules documented
- [ ] Sensitive data encrypted at rest
- [ ] Secure communication (TLS/HTTPS)
- [ ] Input validation at boundaries

## Reliability

- [ ] Error handling strategy defined
- [ ] Retry logic with exponential backoff
- [ ] Circuit breaker for external services
- [ ] Graceful degradation planned

## Maintainability

- [ ] Clear module boundaries
- [ ] Configuration externalized
- [ ] Logging strategy defined
- [ ] Monitoring and alerting considered

## Documentation

- [ ] Architecture Decision Records (ADRs) for major decisions
- [ ] Component diagrams up to date
- [ ] API contracts documented
- [ ] Deployment architecture documented
