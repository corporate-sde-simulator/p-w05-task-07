"""
Query Cache — LRU cache with TTL for dashboard queries.

Provides size-limited caching with automatic eviction of least-recently-used entries.

Author: Arjun Nair (Observability team)
Last Modified: 2026-03-05
"""

import time
from collections import OrderedDict
from typing import Any, Dict, Optional


class QueryCache:
    """LRU cache with TTL expiration for query results."""

    def __init__(self, max_size: int = 1000, ttl_seconds: int = 300):
        self.max_size = max_size
        self.ttl = ttl_seconds
        self.store: OrderedDict = OrderedDict()
        self.timestamps: Dict[str, float] = {}
        self.stats = {'hits': 0, 'misses': 0, 'evictions': 0, 'expired': 0}

    def get(self, key: str) -> Optional[Any]:
        """Get a value from cache. Moves to front (most recent) on access."""
        if key not in self.store:
            self.stats['misses'] += 1
            return None

        # Check TTL
        if self._is_expired(key):
            self._remove(key)
            self.stats['expired'] += 1
            self.stats['misses'] += 1
            return None

        self.stats['hits'] += 1
        # Move to end (most recently used)
        self.store.move_to_end(key)
        return self.store[key]

    def put(self, key: str, value: Any):
        """Put a value in the cache. Evicts LRU if at capacity."""
        if key in self.store:
            self.store.move_to_end(key)
            self.store[key] = value
            self.timestamps[key] = time.time()
            return

        # Evict if at capacity
        while len(self.store) >= self.max_size:
            evicted_key, _ = self.store.popitem(last=False)
            del self.timestamps[evicted_key]
            self.stats['evictions'] += 1

        self.store[key] = value
        self.timestamps[key] = time.time()

    def _is_expired(self, key: str) -> bool:
        """Check if a cache entry has passed its TTL."""
        if key not in self.timestamps:
            return True
        return (time.time() - self.timestamps[key]) > self.ttl

    def _remove(self, key: str):
        """Remove a key from both the store and timestamps."""
        if key in self.store:
            del self.store[key]
        if key in self.timestamps:
            del self.timestamps[key]

    def clear(self):
        """Clear all cache entries."""
        self.store.clear()
        self.timestamps.clear()

    def size(self) -> int:
        return len(self.store)

    def get_stats(self) -> Dict:
        total = self.stats['hits'] + self.stats['misses']
        hit_rate = (self.stats['hits'] / total * 100) if total > 0 else 0
        return {
            **self.stats,
            'total': total,
            'hit_rate_pct': round(hit_rate, 2),
            'cache_size': self.size(),
        }
