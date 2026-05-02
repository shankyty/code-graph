
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-02 - String splitting optimization
**Learning:** In Python, `str.rpartition('.')[-1]` is roughly 2x faster than `str.split('.')[-1]` for extracting the last segment of a string with a single-character delimiter.
**Action:** Use `rpartition` instead of `split` for extracting simple suffixes in tight loops.
