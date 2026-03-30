
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-11-20 - Optimize Bazel BUILD file bracket parsing using str.find()
**Learning:** Parsing balanced brackets character-by-character in large strings (like Bazel BUILD files) can become a significant performance bottleneck due to the sheer number of single-character string accesses and loop overhead in Python.
**Action:** Use Python's built-in `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance.
