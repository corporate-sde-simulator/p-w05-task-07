# PLATFORM-2927: Investigate dashboard query performance problems

**Status:** In Progress · **Priority:** Critical
**Sprint:** Sprint 27 · **Story Points:** 8
**Reporter:** Vikram Patel (Observability Lead) · **Assignee:** You (Intern)
**Due:** End of sprint (Friday)
**Labels:** `backend`, `python`, `observability`, `performance`
**Task Type:** Code Debugging

---

## Description

The observability dashboard loads slowly. Queries that should return in <100ms are taking 5-10 seconds. The query optimizer and cache layer are suspected.

**This is a DEBUGGING task. There are NO hint comments in the code.** You must investigate the symptoms and find the root cause.

## Symptoms

- Same dashboard query executed twice — first takes 3s, second also takes 3s (cache miss both times)
- Cache stats show 0% hit rate even though same queries repeat frequently
- When 100 queries run concurrently, response time degrades to 30s per query
- Memory usage grows linearly and never decreases even after cache TTL expires

## Acceptance Criteria

- [ ] Root cause identified and fixed
- [ ] Cache hit rate reaches expected levels for repeated queries
- [ ] All unit tests pass
