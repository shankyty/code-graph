
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Fast Bracket Parsing
**Learning:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth. This significantly improves parsing performance.
**Action:** Use `str.find()` calls instead of character-by-character iteration for bracket matching to maintain O(N) complexity and prevent O(N²) regressions. Cache `next_open` and `next_close` pointers, only updating them when respective brackets are passed. Include an early break if no closing brackets remain.
