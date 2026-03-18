
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-28 - Optimize String Parsing in BazelResolver
**Learning:** Extracting nested structures from large strings using character-by-character iteration in Python can lead to O(N) regressions with significant overhead. Using `str.find()` with cached index pointers (`next_open`, `next_close`) preserves O(N) complexity while allowing the underlying C implementation to efficiently jump through the string, dramatically improving performance.
**Action:** Always prefer `str.find()` over manual character iteration when looking for specific tokens or balanced characters in large strings in Python.
