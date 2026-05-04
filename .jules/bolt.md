
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2026-05-04 - [Optimize string splitting in tight loops]
**Learning:** In Python, using `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for extracting the last segment of a string with a single-character delimiter. This difference becomes significant in tight loops, such as parsing methods and checking thousands of imports.
**Action:** When extracting the last part of a string using a single-character separator in a performance-critical loop, prefer `rpartition` over `split`.
