
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-03-12 - Optimize Bazel BUILD file bracket parsing
**Learning:** Parsing balanced brackets in Python using character-by-character iteration (`for char in content:`) is extremely slow due to interpreter overhead on every iteration step. Utilizing the built-in `str.find()` method delegates the search logic to optimized C code under the hood, yielding order-of-magnitude performance improvements.
**Action:** When searching for specific characters or substrings in Python strings, avoid manual character loops; always prefer native string methods like `str.find()`, `str.index()`, or `str.count()`.
