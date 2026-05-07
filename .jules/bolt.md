
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Optimize Bazel Dependency Block Parsing
**Learning:** The `BazelResolver` implemented balanced bracket parsing using character-by-character iteration in Python, which is O(N) but has high overhead for large files.
**Action:** Utilize built-in string methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, which significantly improves parsing performance.
