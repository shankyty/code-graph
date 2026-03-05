
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - [Bazel BUILD Parsing Speed]
**Learning:** Python's character-by-character iteration (`for char in str` or `while idx < len(str)`) is extremely slow for parsing large files like Bazel `BUILD` due to interpreter overhead on every iteration.
**Action:** Use native C implementations of string searching like `str.find()` when implementing bracket balancing or simple parsing logic, which dramatically reduces overhead.
