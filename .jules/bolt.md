
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-04-08 - Fast Balanced Bracket Parsing
**Learning:** When extracting nested structures or balanced brackets from large strings, character-by-character iteration in Python is slow. Utilizing built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, significantly improves parsing performance while remaining O(N).
**Action:** Use `str.find()` calls instead of character-by-character iteration for bracket parsing, maintaining `next_open` and `next_close` pointers to prevent O(N²) regressions.
