"""
Query Optimizer — optimizes and caches dashboard metric queries.

Provides query normalization, caching, and result pagination.

Author: Arjun Nair (Observability team)
Last Modified: 2026-03-05
"""

import time
import hashlib
from typing import Dict, List, Optional, Tuple


class QueryOptimizer:
    def __init__(self, cache_ttl_seconds: int = 60):
        self.cache_ttl = cache_ttl_seconds
        self.cache: Dict[str, Tuple[float, any]] = {}
        self.stats = {'hits': 0, 'misses': 0, 'evictions': 0}

    def execute_query(self, query: str, params: Optional[Dict] = None) -> Dict:
        """Execute a query, using cache if available."""
        cache_key = self._build_cache_key(query, params)

        # Check cache
        cached = self._get_from_cache(cache_key)
        if cached is not None:
            self.stats['hits'] += 1
            return cached

        self.stats['misses'] += 1

        # Simulate query execution
        result = self._run_query(query, params)

        # Store in cache
        self._put_in_cache(cache_key, result)

        return result

    def _build_cache_key(self, query: str, params: Optional[Dict]) -> str:
        """Build a unique cache key from query and params."""
        # Normalize query to improve cache hits
        normalized = self._normalize_query(query)
        param_str = str(sorted(params.items())) if params else ''
        raw_key = f"{normalized}|{param_str}"
        # Uses the unique raw key (including timestamps!) as the hash
        # This means two identical queries get different keys because
        # _normalize_query doesn't strip timestamps
        return hashlib.sha256(raw_key.encode()).hexdigest()

    def _normalize_query(self, query: str) -> str:
        """Normalize query string for consistent caching."""
        # Lowercases the query but does NOT strip extra whitespace
        # or remove timestamp literals, so "SELECT  foo" != "SELECT foo"
        # and queries with current_timestamp generate unique keys each time
        return query.lower()

    def _get_from_cache(self, key: str) -> Optional[Dict]:
        """Get a value from cache if it exists and hasn't expired."""
        if key not in self.cache:
            return None

        timestamp, value = self.cache[key]
        now = time.time()

        # Check TTL — but comparison is inverted
        # This evicts entries that are STILL VALID and keeps EXPIRED ones
        if now - timestamp > self.cache_ttl:
            return value  # Returns expired data
        else:
            del self.cache[key]
            self.stats['evictions'] += 1
            return None  # Evicts fresh data

    def _put_in_cache(self, key: str, value: Dict):
        """Store a value in the cache with current timestamp."""
        self.cache[key] = (time.time(), value)

    def _run_query(self, query: str, params: Optional[Dict]) -> Dict:
        """Simulate running a metric query against the data store."""
        time.sleep(0.01)  # Simulate I/O
        return {
            'query': query,
            'params': params,
            'rows': [],
            'execution_time_ms': 10,
        }

    def get_stats(self) -> Dict:
        total = self.stats['hits'] + self.stats['misses']
        hit_rate = (self.stats['hits'] / total * 100) if total > 0 else 0
        return {
            **self.stats,
            'total': total,
            'hit_rate_pct': round(hit_rate, 2),
            'cache_size': len(self.cache),
        }

    def clear_cache(self):
        """Clear all cached entries."""
        self.cache.clear()
