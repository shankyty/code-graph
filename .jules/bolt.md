
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-27 - Fast Balanced Bracket Extraction
**Learning:** When extracting nested structures or balanced brackets from large strings, avoiding character-by-character iteration in Python is critical. Utilizing built-in string methods like `str.find()` to leap directly to relevant characters, while maintaining pointers to track depth, provides a significant performance boost (over 2x faster).
**Action:** Replace character-by-character loops with `str.find()` calls and appropriate index tracking when extracting balanced blocks or strings.
