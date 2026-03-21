## 2024-05-18 - Read file into memory once for both checksum and parsing
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Optimize bracket matching in large strings with `str.find`
**Learning:** Character-by-character iteration in Python using loops is incredibly slow compared to built-in string methods implemented in C. When doing operations like finding balanced brackets over large texts, using `str.find()` with `start` offsets, maintaining `next_open` and `next_close` pointers, provides massive speedups (orders of magnitude faster on large strings) while maintaining O(N) complexity.
**Action:** Always favor `str.find()` and pointer tracking over iterating through string characters in python for parsing and token extraction.