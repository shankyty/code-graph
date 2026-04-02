
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-30 - Optimize bracket parsing
**Learning:** When extracting nested structures or balanced brackets from large strings, character-by-character iteration in Python is a bottleneck. Utilizing built-in methods like `str.find()` to leap directly to relevant characters significantly improves parsing performance.
**Action:** Use `str.find()` with index tracking instead of character-by-character loops when parsing large strings for blocks.
