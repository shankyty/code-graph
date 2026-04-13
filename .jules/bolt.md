
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Optimize Bazel resolver balanced bracket extraction
**Learning:** Using Python's `str.find()` with index tracking for balanced bracket parsing significantly outperforms character-by-character iteration. `str.find` executes largely in C, reducing the interpreter overhead of executing Python loops character-by-character over long strings (like Bazel dependencies lists).
**Action:** When extracting structures by balanced characters from large strings in Python, use `str.find()` combined with index markers to jump to relevant tokens instead of scanning character-by-character.
