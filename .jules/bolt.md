
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-27 - Fast String Scanning with `str.find`
**Learning:** In Python, doing O(N) operations via single-character iteration over large strings (like `for char in content:`) is incredibly slow due to interpreter overhead on every iteration. Using C-optimized methods like `str.find()` to jump directly to the next relevant characters is orders of magnitude faster (e.g., ~500x speedup in parsing balanced brackets).
**Action:** When scanning large strings for specific delimiters (like matching brackets), avoid character-by-character loops. Instead, maintain pointers to the next interesting tokens using `str.find()` and leap to those positions.
