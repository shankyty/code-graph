
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-06 - Optimize Balanced Bracket Extraction
**Learning:** When extracting balanced brackets from large strings (like parsing Bazel BUILD files), character-by-character iteration in Python is very slow (O(N) with high constant factor).
**Action:** Use `str.find()` to jump directly to the next `[` or `]`, maintaining pointers, which provides a massive performance boost (over 100x faster for large blocks) while remaining O(N).
