
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - Optimize nested bracket extraction using str.find()
**Learning:** Character-by-character string iteration is slow in Python, making `_extract_balanced_block` a bottleneck when parsing large dependencies strings.
**Action:** Use Python's built-in C-implemented `str.find()` with cached pointer bounds for `next_open` and `next_close`. This reduces bracket matching from O(N) characters processed iteratively in Python to O(M) bracket jumps executed at C speed.
