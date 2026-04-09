
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-09 - Fast Balanced Bracket Parsing in Python
**Learning:** Using character-by-character iteration in Python for balanced bracket extraction in large strings is surprisingly slow due to Python's loop overhead.
**Action:** Use `str.find()` to leap directly to relevant characters, but critically, cache the `next_open` and `next_close` pointers and only update them when passed. This prevents O(N^2) regressions while maintaining O(N) complexity and significantly boosting performance.
