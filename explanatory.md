# Beginner Explanatory Guide: PLATFORM-2927: Investigate dashboard query performance problems

> **Task Type**: Product Task  
> **Domain/Focus**: Backend Performance Optimization

---

## 1. The Goal (In-Depth Beginner Explanation)

### The Core Problem
The observability dashboard is a critical component of our application, providing users with real-time insights into system performance and metrics. However, users are currently experiencing significant delays when loading the dashboard. Queries that should ideally return results in under 100 milliseconds are taking between 5 to 10 seconds. This sluggish performance is unacceptable, especially in a system where timely data is crucial for decision-making.

The root of the problem appears to lie in the query optimizer and the caching mechanism. When the same query is executed multiple times, it should ideally retrieve results from the cache, significantly speeding up response times. However, the symptoms indicate that the cache hit rate is at 0%, meaning that the cache is not being utilized effectively. This could be due to issues in how queries are being cached or how the cache is being managed. Fixing this problem is essential not only for improving user experience but also for ensuring that the system can handle increased load without degrading performance.

### Jargon Buster (Key Terms Explained)
* **Cache**: A cache is a temporary storage area where frequently accessed data can be stored for quick retrieval. For example, if a user frequently checks the same dashboard metrics, the results should be stored in the cache so that the next time they check, the results can be retrieved instantly rather than recalculating them from scratch.

* **TTL (Time to Live)**: TTL is a mechanism that determines how long a cached item remains valid. For instance, if a cache entry has a TTL of 300 seconds, it will be removed from the cache after 5 minutes, ensuring that stale data is not served to users.

* **LRU (Least Recently Used)**: LRU is a caching algorithm that evicts the least recently accessed items first when the cache reaches its maximum capacity. For example, if a cache can hold 100 items and a new item is added when it is already full, the item that hasn't been accessed for the longest time will be removed to make space for the new item.

* **Query Optimization**: This refers to the process of improving the efficiency of a database query to ensure it runs faster and uses fewer resources. For example, rewriting a complex SQL query to use indexes can significantly reduce the time it takes to retrieve data.

### Expected Outcome
After implementing the necessary fixes, the system should exhibit a marked improvement in performance. Specifically, the dashboard queries should return results in under 100 milliseconds consistently. The cache hit rate should increase significantly, ideally reaching levels above 80% for repeated queries. This means that when users execute the same query multiple times, the results will be retrieved from the cache rather than recalculated, leading to faster response times. 

**Before vs. After Comparison**:
- **Before**: Queries take 5-10 seconds, cache hit rate is 0%, and memory usage grows without decreasing.
- **After**: Queries take <100 milliseconds, cache hit rate exceeds 80%, and memory usage stabilizes.

---

## 2. Related Coding Concepts & Syntax (50% Theory, 50% Practice)

### Concept 1: Caching Mechanisms
#### 📘 Theoretical Overview (50%)
Caching is a fundamental technique used in software development to enhance performance by storing copies of frequently accessed data in a temporary storage area. The primary purpose of caching is to reduce the time it takes to access data, thereby improving the overall speed of applications. Without caching, every request for data would require fetching it from the original source, which can be time-consuming and resource-intensive.

Key mechanisms in caching include cache hits and misses. A cache hit occurs when the requested data is found in the cache, allowing for quick retrieval. Conversely, a cache miss happens when the data is not found in the cache, necessitating a fetch from the original source, which is slower. Effective caching strategies, such as LRU, help manage the cache efficiently by ensuring that the most relevant data remains available while older, less frequently accessed data is removed.

#### 💻 Syntax & Practical Examples (50%)
* **Language Syntax**:
  ```python
  class Cache:
      def __init__(self):
          self.store = {}
      
      def get(self, key):
          return self.store.get(key, None)  # Returns None if key is not found

      def put(self, key, value):
          self.store[key] = value  # Stores the value in the cache
  ```

* **Real-World Application**:
  ```python
  cache = Cache()
  cache.put("user_1", {"name": "Alice", "age": 30})  # Store user data
  user_data = cache.get("user_1")  # Retrieve user data quickly
  print(user_data)  # Output: {'name': 'Alice', 'age': 30}
  ```

---

## 3. Step-by-Step Logic & Walkthrough

1. **Step 1: Locate and Analyze the Target File**
   * Navigate to the `p-w05-task-07` folder and open `queryCache.py` and `queryOptimizer.py`. These files contain the caching and query optimization logic that needs to be examined.
   * Focus on the `get` and `put` methods in `queryCache.py`, as well as the `_get_from_cache` and `_put_in_cache` methods in `queryOptimizer.py`. Pay attention to how cache hits and misses are tracked.

2. **Step 2: Input Verification & Validation**
   * Check for edge cases in the caching logic. For example, ensure that the cache correctly handles null or empty keys and that it does not attempt to store invalid data.

3. **Step 3: Core Implementation / Modification**
   * Modify the caching logic to ensure that the cache hit rate is accurately tracked. This may involve adjusting how cache keys are generated in `queryOptimizer.py` to ensure that identical queries produce the same cache key.
   * Ensure that the TTL mechanism in `queryCache.py` is functioning correctly, allowing expired entries to be removed from the cache.

4. **Step 4: Output Verification & Testing**
   * Run the existing unit tests in `test_queryOptimizer.py` to verify that the changes do not break existing functionality. Additionally, create new tests to specifically check for cache hit rates and TTL behavior.

---

## 4. Detailed Walkthrough of Test Cases

### Test Case 1: Standard / Success Case
* **Description**: This test checks if the cache correctly retrieves a value that has been stored.
* **Inputs**:
  ```json
  {
    "query": "SELECT * FROM metrics WHERE id = 1",
    "params": null
  }
  ```
* **Step-by-Step Execution Trace**:
  1. The `execute_query` method is called with the specified query.
  2. The method constructs a cache key based on the query and parameters.
  3. It checks the cache for the constructed key and finds a valid entry.
  4. The cached result is returned, and the hit count is incremented.
* **Expected Output**: The cached result for the query, e.g., `{"data": [...]}`.

### Test Case 2: Edge Case / Validation Fail
* **Description**: This test checks how the system handles a query with invalid parameters.
* **Inputs**:
  ```json
  {
    "query": "SELECT * FROM metrics WHERE id = ?",
    "params": {"id": null}
  }
  ```
* **Step-by-Step Execution Trace**:
  1. The `execute_query` method is called with the invalid parameters.
  2. The method attempts to construct a cache key but detects that the parameters are invalid.
  3. The execution is halted early, and an error is raised indicating invalid input.
* **Expected Output**: An error message or exception indicating that the parameters are invalid, e.g., `ValueError: Invalid parameters provided`.