# PR Review - Dashboard data query optimizer (by Raj)

## Reviewer: Priya Menon
---

**Overall:** Good foundation but critical bugs need fixing before merge.

### `queryOptimizer.py`

> **Bug #1:** Query deduplication compares object references instead of query content
> This is the higher priority fix. Check the logic carefully and compare against the design doc.

### `queryCache.py`

> **Bug #2:** Cache key generation does not include time range so different time ranges return same cached results
> This is more subtle but will cause issues in production. Make sure to add a test case for this.

---

**Raj**
> Acknowledged. I have documented the issues for whoever picks this up.
