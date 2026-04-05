
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-05 - Optimize Bazel BUILD file bracket parsing
**Learning:** Parsing balanced brackets character-by-character in Python is slow for large strings. Using `str.find()` with carefully managed pointers significantly reduces overhead by leveraging C-optimized substring search.
**Action:** When extracting nested structures from large strings, use built-in string methods like `str.find()` to jump to relevant characters instead of manual iteration.
