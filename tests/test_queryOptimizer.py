"""Tests for Dashboard data query optimizer."""
import pytest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from queryOptimizer import QueryOptimizer
from queryCache import QueryCache

class TestMain:
    def test_basic(self):
        obj = QueryOptimizer()
        assert obj.process({"key": "val"}) is not None
    def test_empty(self):
        obj = QueryOptimizer()
        assert obj.process(None) is None
    def test_stats(self):
        obj = QueryOptimizer()
        obj.process({"x": 1})
        assert obj.get_stats()["processed"] == 1

class TestSupport:
    def test_basic(self):
        obj = QueryCache()
        assert obj.process({"key": "val"}) is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
