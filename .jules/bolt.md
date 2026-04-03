
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-03 - Fast Bazel BUILD parsing
**Learning:** Extracting balanced blocks from large BUILD files using Python's string character-by-character iteration is very slow and can lead to performance bottlenecks. Utilizing `str.find()` with `next_open` and `next_close` pointers avoids Python's character iteration overhead and reduces time to parse large blocks significantly.
**Action:** When parsing large text strings for nested structures or brackets in Python, always utilize built-in optimized methods like `str.find()` instead of iterating manually over each character.
