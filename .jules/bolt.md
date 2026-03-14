
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-03-14 - Optimize bracket parsing in Bazel BUILD files
**Learning:** Iterating character-by-character over potentially large text blocks in Python is significantly slower than utilizing built-in C-optimized functions like `str.find()`, especially for structured formats like Bazel BUILD files with nested blocks.
**Action:** Use bounded `str.find()` calls (e.g., `content.find('[', current_idx, next_close)`) to quickly skip to relevant delimiters instead of O(N) Python loops when parsing balanced brackets.
