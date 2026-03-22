
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-03-22 - Optimize String Parsing Performance
**Learning:** Manual character-by-character iteration in Python (like O(N) while loops processing string indices) is significantly slower than built-in C-optimized functions.
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance without changing O(N) complexity.
