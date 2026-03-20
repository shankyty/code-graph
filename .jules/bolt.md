
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-20 - Fast bracket parsing in large strings
**Learning:** Parsing balanced brackets character-by-character using Python loops is O(N) but carries significant interpreter overhead, creating bottlenecks when parsing large strings like Bazel BUILD files.
**Action:** Use `str.find()` to leap directly to the next relevant characters `[` and `]`, caching the lookup indices to maintain O(N) complexity while leveraging highly optimized C implementations for string search.
